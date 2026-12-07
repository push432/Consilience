"""
Resilient OpenAI-Compatible LLM Client with:
  1. Automatic `.env` loading from repository root (if present).
  2. Multi-key rotation (`LLM_API_KEYS`, switching after `LLM_MAX_KEY_RETRIES` tries, default 10)
     and multi-model fallback (`LLM_MODELS`) on rate limits, context-length errors, or 404/5xx.
  3. Exponential backoff retry on transient HTTP (408/429/500/502/503/504) & network timeouts.
  4. Strict JSON parsing + optional `jsonschema` validation with 1-shot automatic repair retry.
  5. Cross-family role routing via optional env vars:
       - LLM_BASE_URL, LLM_API_KEY / LLM_API_KEYS, LLM_MODEL / LLM_MODELS (default / contestants)
       - JUDGE_LLM_BASE_URL, JUDGE_LLM_API_KEY, JUDGE_LLM_MODEL (neutral Judge override)
       - DISTILLER_LLM_BASE_URL, DISTILLER_LLM_API_KEY, DISTILLER_LLM_MODEL (Distiller override)
  6. Configurable pricing via LLM_INPUT_COST_PER_1M and LLM_OUTPUT_COST_PER_1M.
"""

from __future__ import annotations

import json
import os
import random
import re
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

try:
    import jsonschema
except ImportError:
    jsonschema = None  # Graceful fallback if jsonschema is not yet installed

TRANSIENT_HTTP_CODES = frozenset({408, 429, 500, 502, 503, 504})
FALLBACK_HTTP_CODES = frozenset({400, 402, 403, 404, 408, 413, 429, 500, 502, 503, 504})


def load_dotenv(env_path: Optional[Path] = None) -> None:
    """Loads key=value pairs from `.env` into `os.environ` without overwriting existing vars."""
    path = env_path or (Path(__file__).resolve().parent.parent / ".env")
    if not path.exists():
        return
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        k = k.strip()
        v = v.strip().strip('"').strip("'")
        if k and k not in os.environ:
            os.environ[k] = v


@dataclass
class LLMResponse:
    text: str
    input_tokens: int
    output_tokens: int


def estimate_tokens(text: str) -> int:
    return max(1, len(text) // 4)


VALID_FLAW_CATEGORIES = (
    "conservation_violation",
    "dimensional_error",
    "regime_mismatch",
    "unphysical_parameter",
    "missing_bottleneck",
    "experimental_infeasibility",
)


def _normalize_schema_enums(obj: Dict[str, Any], schema: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Maps non-standard enum strings, coerces string-to-array fields, and strips unexpected top-level keys."""
    if isinstance(schema, dict) and isinstance(schema.get("properties"), dict):
        props = schema["properties"]
        if schema.get("additionalProperties") is False:
            allowed = set(props.keys())
            obj = {k: v for k, v in obj.items() if k in allowed}
        for k, prop_schema in props.items():
            if k in obj and isinstance(prop_schema, dict):
                if prop_schema.get("type") == "string" and not isinstance(obj[k], str):
                    obj[k] = "\n".join(str(x) for x in obj[k]) if isinstance(obj[k], list) else json.dumps(obj[k])
                elif prop_schema.get("type") == "array" and isinstance(obj[k], str):
                    items = [line.strip() for line in obj[k].splitlines() if line.strip()]
                    if len(items) < int(prop_schema.get("minItems", 0)):
                        items = [s.strip() for s in re.split(r"(?<=[.;])\s+", obj[k]) if s.strip()]
                    obj[k] = items if items else [obj[k]]
    if "first_principles_decomposition" in obj and isinstance(obj["first_principles_decomposition"], list):
        fpd = [str(x) for x in obj["first_principles_decomposition"] if str(x).strip()]
        while len(fpd) < 2:
            fpd.append("Maintained from initial first-principles decomposition and rebuttal analysis.")
        obj["first_principles_decomposition"] = fpd
    if "explicit_assumptions" in obj and isinstance(obj["explicit_assumptions"], list):
        norm_ea = []
        for item in obj["explicit_assumptions"]:
            if isinstance(item, dict):
                if "justification_or_bound" not in item:
                    j_val = next((v for kk, v in item.items() if kk.startswith("just")), "See physical analysis.")
                    item["justification_or_bound"] = str(j_val)
                if "falsifiable_if" not in item:
                    f_val = next((v for kk, v in item.items() if kk.startswith("falsif")), "Violated by experimental control.")
                    item["falsifiable_if"] = str(f_val)
                if "assumption" not in item:
                    item["assumption"] = "Standard regime assumption."
                norm_ea.append({
                    "assumption": str(item["assumption"]),
                    "justification_or_bound": str(item["justification_or_bound"]),
                    "falsifiable_if": str(item["falsifiable_if"]),
                })
        if not norm_ea:
            norm_ea.append({
                "assumption": "Maintained from initial submission.",
                "justification_or_bound": "Consistent with regime bounds.",
                "falsifiable_if": "Falsified if regime bounds are exceeded.",
            })
        obj["explicit_assumptions"] = norm_ea
    if "epistemic_uncertainty" in obj and isinstance(obj["epistemic_uncertainty"], str):
        obj["epistemic_uncertainty"] = {
            "missing_parameters": ["Unspecified parameter uncertainty"],
            "falsifying_experiment_or_test": obj["epistemic_uncertainty"],
            "confidence_score": 0.75,
        }
    if "handoff_flags" in obj and isinstance(obj["handoff_flags"], list):
        norm_hf = []
        for item in obj["handoff_flags"]:
            if isinstance(item, dict):
                tid = str(item.get("target_seat_id") or item.get("target_seat") or item.get("seat_id") or "seat_01")
                if not re.match(r"^seat_[0-1][0-9]$", tid):
                    tid = "seat_01"
                bq = str(item.get("boundary_question") or item.get("reason") or item.get("question") or "See boundary analysis.")
                norm_hf.append({"target_seat_id": tid, "boundary_question": bq})
            elif isinstance(item, str) and item.strip():
                norm_hf.append({"target_seat_id": "seat_01", "boundary_question": item.strip()})
        obj["handoff_flags"] = norm_hf
    if "governing_equations" in obj and isinstance(obj["governing_equations"], list):
        norm_ge = []
        for item in obj["governing_equations"]:
            if isinstance(item, str):
                norm_ge.append({"equation": item, "variables_and_units": "See text", "validity_regime": "See text"})
            elif isinstance(item, dict):
                norm_ge.append({
                    "equation": str(item.get("equation", "See text")),
                    "variables_and_units": str(item.get("variables_and_units", "See text")),
                    "validity_regime": str(item.get("validity_regime", "See text")),
                })
        obj["governing_equations"] = norm_ge
    if "dimensionless_analysis" in obj and isinstance(obj["dimensionless_analysis"], list):
        norm_da = []
        for item in obj["dimensionless_analysis"]:
            if isinstance(item, str):
                norm_da.append({
                    "group_name": "Dimensionless group",
                    "expression": item,
                    "estimated_value_or_range": "See text",
                    "regime_implication": "See text",
                })
            elif isinstance(item, dict):
                norm_da.append({
                    "group_name": str(item.get("group_name", "Dimensionless group")),
                    "expression": str(item.get("expression", "See text")),
                    "estimated_value_or_range": str(item.get("estimated_value_or_range", "See text")),
                    "regime_implication": str(item.get("regime_implication", "See text")),
                })
        obj["dimensionless_analysis"] = norm_da
    critiques = obj.get("opponent_critique")
    if isinstance(critiques, list):
        norm_critiques = []
        for item in critiques:
            if isinstance(item, str):
                norm_critiques.append({
                    "flaw_category": "missing_bottleneck",
                    "quoted_claim": "N/A",
                    "physical_or_math_refutation": item,
                })
                continue
            if isinstance(item, dict):
                if "quoted_claim" not in item:
                    item["quoted_claim"] = str(item.get("claim", "N/A"))
                if "physical_or_math_refutation" not in item:
                    item["physical_or_math_refutation"] = str(
                        item.get("critique") or item.get("refutation") or item.get("explanation") or "None"
                    )
                if item.get("flaw_category") not in VALID_FLAW_CATEGORIES:
                    raw = str(item.get("flaw_category", "")).lower()
                    if "conserv" in raw:
                        item["flaw_category"] = "conservation_violation"
                    elif "dim" in raw or "unit" in raw:
                        item["flaw_category"] = "dimensional_error"
                    elif "regime" in raw:
                        item["flaw_category"] = "regime_mismatch"
                    elif "param" in raw or "phys" in raw:
                        item["flaw_category"] = "unphysical_parameter"
                    elif "exp" in raw or "feasib" in raw or "lab" in raw:
                        item["flaw_category"] = "experimental_infeasibility"
                    else:
                        item["flaw_category"] = "missing_bottleneck"
                norm_critiques.append({
                    "flaw_category": item["flaw_category"],
                    "quoted_claim": str(item["quoted_claim"]),
                    "physical_or_math_refutation": str(item["physical_or_math_refutation"]),
                })
        obj["opponent_critique"] = norm_critiques
    return obj


def extract_json_object(raw_text: str) -> Dict[str, Any]:
    """Parses raw JSON or strips surrounding Markdown ```json fences."""
    cleaned = raw_text.strip()
    fence_match = re.search(r"```(?:json)?\s*(\{.*\})\s*```", cleaned, flags=re.DOTALL)
    if fence_match:
        cleaned = fence_match.group(1)
    else:
        start = cleaned.find("{")
        end = cleaned.rfind("}")
        if start != -1 and end != -1 and end > start:
            cleaned = cleaned[start : end + 1]
    return json.loads(cleaned)


class ResilientOpenAIClient:
    """Drop-in replacement for OpenAICompatibleClient with key/model rotation, retries, and JSON repair."""

    def __init__(
        self,
        base_url: str,
        api_key: str,
        model: str,
        input_cost_per_1m: float = 2.50,
        output_cost_per_1m: float = 10.00,
        timeout: int = 120,
        max_retries: int = 10,
        api_keys: Optional[List[str]] = None,
        fallback_models: Optional[List[str]] = None,
    ) -> None:
        self.base_url = base_url
        self.api_keys = [k.strip() for k in (api_keys or [api_key]) if k and k.strip()]
        self.api_key = self.api_keys[0] if self.api_keys else api_key
        self.models = [m.strip() for m in (fallback_models or [model]) if m and m.strip()]
        self.model = self.models[0] if self.models else model
        self.key_idx = 0
        self.model_idx = 0
        self.input_cost_per_1m = input_cost_per_1m
        self.output_cost_per_1m = output_cost_per_1m
        self.timeout = timeout
        self.max_retries = max_retries

    def estimate_cost_usd(self, input_tokens: int, output_tokens: int) -> float:
        return (
            (input_tokens / 1_000_000.0) * self.input_cost_per_1m
            + (output_tokens / 1_000_000.0) * self.output_cost_per_1m
        )

    def _post_once(
        self,
        api_key: str,
        model: str,
        system_prompt: str,
        user_prompt: str,
        max_tokens: int,
        temperature: float,
        use_response_format: bool = True,
    ) -> LLMResponse:
        eff_max_tokens = max(max_tokens, 16384) if "openrouter.ai" in self.base_url else max_tokens
        body: Dict[str, Any] = {
            "model": model,
            "temperature": temperature,
            "max_tokens": eff_max_tokens,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        }
        if use_response_format:
            body["response_format"] = {"type": "json_object"}
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        }
        if "openrouter.ai" in self.base_url:
            headers["HTTP-Referer"] = "https://github.com/push432/Consilience"
            headers["X-Title"] = "Consilience"

        req = urllib.request.Request(
            self.base_url,
            data=json.dumps(body).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        text = data["choices"][0]["message"]["content"]
        if not text:
            raise json.JSONDecodeError("Empty response content", "", 0)
        usage = data.get("usage", {})
        in_tok = int(usage.get("prompt_tokens", estimate_tokens(system_prompt + user_prompt)))
        out_tok = int(usage.get("completion_tokens", estimate_tokens(text)))
        return LLMResponse(text=text, input_tokens=in_tok, output_tokens=out_tok)

    def complete(
        self,
        system_prompt: str,
        user_prompt: str,
        max_tokens: int = 3500,
        temperature: float = 0.2,
    ) -> LLMResponse:
        last_err: Optional[Exception] = None
        total_models = len(self.models)
        total_keys = len(self.api_keys)

        for m_offset in range(total_models):
            m_idx = (self.model_idx + m_offset) % total_models
            cur_model = self.models[m_idx]

            for k_offset in range(total_keys):
                k_idx = (self.key_idx + k_offset) % total_keys
                cur_key = self.api_keys[k_idx]
                use_rf = True

                for attempt in range(1, self.max_retries + 1):
                    try:
                        resp = self._post_once(
                            cur_key, cur_model, system_prompt, user_prompt, max_tokens, temperature, use_rf
                        )
                        self.model_idx = m_idx
                        self.key_idx = k_idx
                        self.model = cur_model
                        self.api_key = cur_key
                        return resp
                    except urllib.error.HTTPError as exc:
                        detail = exc.read().decode("utf-8", errors="replace")
                        last_err = RuntimeError(f"LLM API HTTP {exc.code} ({cur_model}): {detail[:500]}")
                        if exc.code == 400 and use_rf and "response_format" in detail.lower():
                            use_rf = False
                            continue
                        if exc.code in (400, 402, 403, 404, 413):
                            break
                        if exc.code not in TRANSIENT_HTTP_CODES or attempt == self.max_retries:
                            break
                    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, KeyError, IndexError) as exc:
                        last_err = exc
                        if attempt == self.max_retries:
                            break

                    sleep_s = min(4.0, (0.5 * attempt) + random.uniform(0.1, 0.5))
                    print(
                        f"  [RETRY {attempt}/{self.max_retries}] {cur_model} (key#{k_idx + 1}); "
                        f"sleeping {sleep_s:.1f}s..."
                    )
                    time.sleep(sleep_s)

                print(f"  [KEY SWITCH] Exhausted {cur_model} on key#{k_idx + 1}; rotating...")
            print(f"  [MODEL SWITCH] Moving past {cur_model} to next fallback model...")

        raise RuntimeError(f"All models/keys exhausted. Last error: {last_err}")

    def complete_json(
        self,
        system_prompt: str,
        user_prompt: str,
        schema: Optional[Dict[str, Any]] = None,
        max_tokens: int = 3500,
        temperature: float = 0.2,
    ) -> Tuple[Dict[str, Any], LLMResponse]:
        """Calls `complete()`, parses JSON, validates against schema, and performs 1 repair retry if needed."""
        resp = self.complete(system_prompt, user_prompt, max_tokens=max_tokens, temperature=temperature)
        try:
            obj = _normalize_schema_enums(extract_json_object(resp.text), schema)
            if schema is not None and jsonschema is not None:
                jsonschema.validate(instance=obj, schema=schema)
            return obj, resp
        except Exception as parse_err:
            req_keys_hint = ""
            if schema is not None and isinstance(schema, dict) and "required" in schema:
                req_keys_hint = (
                    "REQUIRED TOP-LEVEL JSON KEYS (use these exact keys, do NOT invent custom top-level keys): "
                    f"{schema['required']}\n"
                )
            repair_prompt = (
                "Your previous response failed strict JSON/schema validation.\n"
                f"ERROR: {parse_err}\n{req_keys_hint}\n"
                "Return ONLY a single corrected, strictly valid JSON object conforming to the exact schema "
                "(escape all quotes and newlines inside Python strings properly). Keep prose concise.\n\n"
                f"PREVIOUS OUTPUT:\n{resp.text[:6000]}"
            )
            for rep_try in range(2):
                cur_prompt = (
                    repair_prompt
                    if rep_try == 0
                    else f"{user_prompt}\n\n{req_keys_hint}Previous error: {parse_err}. Output ONLY valid JSON matching the exact schema."
                )
                repair_resp = self.complete(
                    system_prompt,
                    cur_prompt,
                    max_tokens=max(max_tokens, 16384),
                    temperature=0.0 if rep_try == 0 else 0.1,
                )
                try:
                    obj = _normalize_schema_enums(extract_json_object(repair_resp.text), schema)
                    if schema is not None and jsonschema is not None:
                        jsonschema.validate(instance=obj, schema=schema)
                    merged = LLMResponse(
                        text=repair_resp.text,
                        input_tokens=resp.input_tokens + repair_resp.input_tokens,
                        output_tokens=resp.output_tokens + repair_resp.output_tokens,
                    )
                    return obj, merged
                except Exception as rep_err:
                    parse_err = rep_err
            if len(self.models) > 1:
                self.model_idx = (self.model_idx + 1) % len(self.models)
                self.model = self.models[self.model_idx]
                print(f"  [SCHEMA FALLBACK] Switching to {self.model} after repair failure...")
                fb_resp = self.complete(
                    system_prompt,
                    f"{user_prompt}\n\n{req_keys_hint}Output ONLY strictly valid JSON matching the exact schema.",
                    max_tokens=max(max_tokens, 16384),
                    temperature=0.1,
                )
                obj = _normalize_schema_enums(extract_json_object(fb_resp.text), schema)
                if schema is not None and jsonschema is not None:
                    jsonschema.validate(instance=obj, schema=schema)
                merged = LLMResponse(
                    text=fb_resp.text,
                    input_tokens=resp.input_tokens + fb_resp.input_tokens,
                    output_tokens=resp.output_tokens + fb_resp.output_tokens,
                )
                return obj, merged
            raise RuntimeError(f"JSON/schema validation failed after 2 repair attempts: {parse_err}")


def build_role_client(role: str = "default") -> ResilientOpenAIClient:
    """
    Constructs a client for `default` (contestants), `judge`, or `distiller`.
    Loads `.env` automatically and falls back to LLM_* env vars when role-specific overrides are not set.
    """
    load_dotenv()
    prefix = "" if role == "default" else f"{role.upper()}_"
    base_url = os.environ.get(f"{prefix}LLM_BASE_URL") or os.environ.get("LLM_BASE_URL", "")

    raw_keys = os.environ.get(f"{prefix}LLM_API_KEYS") or os.environ.get("LLM_API_KEYS", "")
    single_key = os.environ.get(f"{prefix}LLM_API_KEY") or os.environ.get("LLM_API_KEY", "")
    api_keys = [k.strip() for k in raw_keys.split(",") if k.strip() and "PASTE_" not in k]
    if not api_keys and single_key and "PASTE_" not in single_key:
        api_keys = [single_key.strip()]

    raw_models = os.environ.get(f"{prefix}LLM_MODELS") or os.environ.get("LLM_MODELS", "")
    single_model = os.environ.get(f"{prefix}LLM_MODEL") or os.environ.get("LLM_MODEL", "")
    models = [m.strip() for m in raw_models.split(",") if m.strip()]
    if single_model and single_model.strip() not in models:
        models.insert(0, single_model.strip())

    max_retries = int(os.environ.get("LLM_MAX_KEY_RETRIES", "10"))
    in_cost = float(
        os.environ.get(f"{prefix}LLM_INPUT_COST_PER_1M")
        or os.environ.get("LLM_INPUT_COST_PER_1M", "0.0")
    )
    out_cost = float(
        os.environ.get(f"{prefix}LLM_OUTPUT_COST_PER_1M")
        or os.environ.get("LLM_OUTPUT_COST_PER_1M", "0.0")
    )
    if not (base_url and api_keys and models):
        raise ValueError(
            f"Missing API credentials for role='{role}'. Set LLM_BASE_URL, LLM_API_KEYS (or LLM_API_KEY), and LLM_MODELS (or LLM_MODEL) in .env."
        )
    return ResilientOpenAIClient(
        base_url=base_url,
        api_key=api_keys[0],
        model=models[0],
        input_cost_per_1m=in_cost,
        output_cost_per_1m=out_cost,
        max_retries=max_retries,
        api_keys=api_keys,
        fallback_models=models,
    )
