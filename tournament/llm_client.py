"""
Resilient OpenAI-Compatible LLM Client with:
  1. Exponential backoff retry on transient HTTP (429/500/502/503/504) & network timeouts.
  2. Strict JSON parsing + optional `jsonschema` validation with 1-shot automatic repair retry.
  3. Cross-family role routing via optional env vars:
       - LLM_BASE_URL, LLM_API_KEY, LLM_MODEL (default / contestants)
       - JUDGE_LLM_BASE_URL, JUDGE_LLM_API_KEY, JUDGE_LLM_MODEL (neutral Judge override)
       - DISTILLER_LLM_BASE_URL, DISTILLER_LLM_API_KEY, DISTILLER_LLM_MODEL (Distiller override)
  4. Configurable pricing via LLM_INPUT_COST_PER_1M and LLM_OUTPUT_COST_PER_1M.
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
from typing import Any, Dict, Optional, Tuple

try:
    import jsonschema
except ImportError:
    jsonschema = None  # Graceful fallback if jsonschema is not yet installed

TRANSIENT_HTTP_CODES = frozenset({408, 429, 500, 502, 503, 504})

@dataclass
class LLMResponse:
    text: str
    input_tokens: int
    output_tokens: int

def estimate_tokens(text: str) -> int:
    return max(1, len(text) // 4)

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
    """Drop-in replacement for OpenAICompatibleClient with retries and JSON repair."""

    def __init__(
        self,
        base_url: str,
        api_key: str,
        model: str,
        input_cost_per_1m: float = 2.50,
        output_cost_per_1m: float = 10.00,
        timeout: int = 120,
        max_retries: int = 5,
    ) -> None:
        self.base_url = base_url
        self.api_key = api_key
        self.model = model
        self.input_cost_per_1m = input_cost_per_1m
        self.output_cost_per_1m = output_cost_per_1m
        self.timeout = timeout
        self.max_retries = max_retries

    def estimate_cost_usd(self, input_tokens: int, output_tokens: int) -> float:
        return (
            (input_tokens / 1_000_000.0) * self.input_cost_per_1m
            + (output_tokens / 1_000_000.0) * self.output_cost_per_1m
        )

    def complete(
        self,
        system_prompt: str,
        user_prompt: str,
        max_tokens: int = 3500,
        temperature: float = 0.2,
    ) -> LLMResponse:
        body = {
            "model": self.model,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "response_format": {"type": "json_object"},
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        }
        encoded = json.dumps(body).encode("utf-8")

        last_err: Optional[Exception] = None
        for attempt in range(1, self.max_retries + 1):
            req = urllib.request.Request(
                self.base_url,
                data=encoded,
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {self.api_key}",
                },
                method="POST",
            )
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                text = data["choices"][0]["message"]["content"]
                usage = data.get("usage", {})
                in_tok = int(
                    usage.get("prompt_tokens", estimate_tokens(system_prompt + user_prompt))
                )
                out_tok = int(usage.get("completion_tokens", estimate_tokens(text)))
                return LLMResponse(text=text, input_tokens=in_tok, output_tokens=out_tok)

            except urllib.error.HTTPError as exc:
                detail = exc.read().decode("utf-8", errors="replace")
                last_err = RuntimeError(f"LLM API HTTP {exc.code}: {detail[:500]}")
                if exc.code not in TRANSIENT_HTTP_CODES or attempt == self.max_retries:
                    raise last_err from exc
            except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
                last_err = exc
                if attempt == self.max_retries:
                    raise RuntimeError(f"LLM API failed after {attempt} attempts: {exc}") from exc

            sleep_s = min(60.0, (2.0 ** attempt) + random.uniform(0.2, 1.2))
            print(f"  [RETRY {attempt}/{self.max_retries}] Transient API error; sleeping {sleep_s:.1f}s...")
            time.sleep(sleep_s)

        raise RuntimeError(f"Unreachable retry exit: {last_err}")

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
            obj = extract_json_object(resp.text)
            if schema is not None and jsonschema is not None:
                jsonschema.validate(instance=obj, schema=schema)
            return obj, resp
        except Exception as parse_err:
            repair_prompt = (
                "Your previous response failed strict JSON/schema validation.\n"
                f"ERROR: {parse_err}\n\n"
                "Return ONLY a single corrected, strictly valid JSON object (escape all quotes and newlines "
                "inside Python strings properly). Do not add commentary outside the JSON.\n\n"
                f"PREVIOUS OUTPUT:\n{resp.text[:6000]}"
            )
            repair_resp = self.complete(
                system_prompt, repair_prompt, max_tokens=max_tokens, temperature=0.0
            )
            obj = extract_json_object(repair_resp.text)
            if schema is not None and jsonschema is not None:
                jsonschema.validate(instance=obj, schema=schema)
            merged = LLMResponse(
                text=repair_resp.text,
                input_tokens=resp.input_tokens + repair_resp.input_tokens,
                output_tokens=resp.output_tokens + repair_resp.output_tokens,
            )
            return obj, merged

def build_role_client(role: str = "default") -> ResilientOpenAIClient:
    """
    Constructs a client for `default` (contestants), `judge`, or `distiller`.
    Falls back to LLM_* env vars when role-specific overrides are not set.
    """
    prefix = "" if role == "default" else f"{role.upper()}_"
    base_url = os.environ.get(f"{prefix}LLM_BASE_URL") or os.environ.get("LLM_BASE_URL", "")
    api_key = os.environ.get(f"{prefix}LLM_API_KEY") or os.environ.get("LLM_API_KEY", "")
    model = os.environ.get(f"{prefix}LLM_MODEL") or os.environ.get("LLM_MODEL", "")
    in_cost = float(
        os.environ.get(f"{prefix}LLM_INPUT_COST_PER_1M")
        or os.environ.get("LLM_INPUT_COST_PER_1M", "2.50")
    )
    out_cost = float(
        os.environ.get(f"{prefix}LLM_OUTPUT_COST_PER_1M")
        or os.environ.get("LLM_OUTPUT_COST_PER_1M", "10.00")
    )
    if not (base_url and api_key and model):
        raise ValueError(
            f"Missing API credentials for role='{role}'. Set LLM_BASE_URL, LLM_API_KEY, and LLM_MODEL."
        )
    return ResilientOpenAIClient(
        base_url=base_url,
        api_key=api_key,
        model=model,
        input_cost_per_1m=in_cost,
        output_cost_per_1m=out_cost,
    )
