"""
Model-Agnostic Tournament Orchestrator for the Council of Experts.

Implements:
  - Swiss/Elo and Single-Elimination brackets (N = 8, 16, or 64)
  - Blind Turn-1 -> Rebuttal/Early-Concession loop with live Python sandbox verification
  - Neutral Judge invocation + close-match A/B position-swap verification
  - Judge-gated Loser-to-Winner playbook distillation & quarantine checking
  - Inter-round automated sanity checks (bloat, Judge bias, quarantine leaks, diversity)
  - Hard USD budget caps, token ledger tracking, and atomic per-match checkpoint resume
  - Built-in `--dry-run` mock engine to test the full pipeline at zero API cost

Usage:
  # 1. Generate Seat 3 candidates first:
  python agents/matrix_generator.py --seat seat_03 --bracket-size 8

  # 2. Verify full pipeline locally with zero API spend:
  python tournament/runner.py --seat seat_03 --dry-run

  # 3. Run live using any OpenAI-compatible API (Gemini, OpenAI, OpenRouter, local vLLM):
  export LLM_BASE_URL="https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
  export LLM_API_KEY="your_key"
  export LLM_MODEL="gemini-2.5-pro"
  python tournament/runner.py --seat seat_03 --resume
"""

from __future__ import annotations

import argparse
import json
import math
import os
import random
import re
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import yaml

# Allow direct invocation from repo root (`python tournament/runner.py`)
REPO_ROOT_DEFAULT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT_DEFAULT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT_DEFAULT))

from agents.matrix_generator import find_seat_spec, load_project_context, render_system_prompt  # noqa: E402
from judge.verifier_sandbox import verify_code  # noqa: E402
from tournament.llm_client import build_role_client  # noqa: E402

MANDATORY_PLAYBOOK_HEADERS = [
    "## 1. Governing Laws & Fundamental Scales",
    "## 2. Pre-Flight Dimensionless Checklist",
    "## 3. First-Principles Decomposition Decision Trees",
    "## 4. Battle-Tested Failure Modes & Traps",
    "## 5. Cross-Seat Handoff Triggers",
    "## 6. Epistemic & Sandbox Verification Protocol",
]

# =============================================================================
# Utility Helpers
# =============================================================================

def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def load_yaml(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def atomic_write_json(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_suffix(path.suffix + ".tmp")
    tmp_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    os.replace(tmp_path, path)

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

def pearson_r(xs: List[float], ys: List[float]) -> float:
    if len(xs) < 3 or len(xs) != len(ys):
        return 0.0
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    dy = math.sqrt(sum((y - my) ** 2 for y in ys))
    if dx == 0.0 or dy == 0.0:
        return 0.0
    return num / (dx * dy)

# =============================================================================
# Model-Agnostic LLM Clients
# =============================================================================

@dataclass
class LLMResponse:
    text: str
    input_tokens: int
    output_tokens: int

class BaseLLMClient:
    def __init__(
        self,
        input_cost_per_1m: float = 2.50,
        output_cost_per_1m: float = 10.00,
    ) -> None:
        self.input_cost_per_1m = input_cost_per_1m
        self.output_cost_per_1m = output_cost_per_1m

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
        raise NotImplementedError

class OpenAICompatibleClient(BaseLLMClient):
    """Zero-dependency HTTP client for any OpenAI-compatible Chat Completions API."""

    def __init__(
        self,
        base_url: str,
        api_key: str,
        model: str,
        input_cost_per_1m: float = 2.50,
        output_cost_per_1m: float = 10.00,
        timeout: int = 120,
    ) -> None:
        super().__init__(input_cost_per_1m, output_cost_per_1m)
        self.base_url = base_url
        self.api_key = api_key
        self.model = model
        self.timeout = timeout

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
        req = urllib.request.Request(
            self.base_url,
            data=json.dumps(body).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                data = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"LLM API HTTP {exc.code}: {detail}") from exc

        text = data["choices"][0]["message"]["content"]
        usage = data.get("usage", {})
        in_tok = int(usage.get("prompt_tokens", estimate_tokens(system_prompt + user_prompt)))
        out_tok = int(usage.get("completion_tokens", estimate_tokens(text)))
        return LLMResponse(text=text, input_tokens=in_tok, output_tokens=out_tok)

class DryRunMockClient(BaseLLMClient):
    """
    Deterministic mock client for local pipeline testing (`--dry-run`).
    Produces schema-valid JSON and executable Python code that actually runs
    through `judge/verifier_sandbox.py`.
    """

    def __init__(self, seed: int = 42) -> None:
        super().__init__(input_cost_per_1m=0.0, output_cost_per_1m=0.0)
        self.rng = random.Random(seed)

    def complete(
        self,
        system_prompt: str,
        user_prompt: str,
        max_tokens: int = 3500,
        temperature: float = 0.2,
    ) -> LLMResponse:
        if "Neutral, Fact-Based Scientific Judge" in system_prompt:
            payload = self._mock_judge(user_prompt)
        elif "Playbook Distiller" in system_prompt:
            payload = self._mock_distiller(user_prompt)
        else:
            payload = self._mock_contestant(user_prompt)

        text = json.dumps(payload, indent=2)
        return LLMResponse(
            text=text,
            input_tokens=estimate_tokens(system_prompt + user_prompt),
            output_tokens=estimate_tokens(text),
        )

    def _mock_contestant(self, user_prompt: str) -> Dict[str, Any]:
        meta = json.loads(user_prompt.split("META_JSON:")[1].split("\nEND_META_JSON")[0])
        keys = meta.get("required_output_keys", [])
        code_lines = [
            "import math",
            "RESULTS = {}",
            "kBT = 4.114e-21  # J at 298 K",
        ]
        for k in keys:
            code_lines.append(f"RESULTS['{k}'] = 1.0 + 0.0 * kBT")
        code_lines.append("assert isinstance(RESULTS, dict) and len(RESULTS) >= 0")
        code_lines.append("print('Dry-run computed keys:', list(RESULTS.keys()))")

        sub: Dict[str, Any] = {
            "candidate_id": meta["candidate_id"],
            "seat_id": meta["seat_id"],
            "match_id": meta["match_id"],
            "problem_id": meta["problem_id"],
            "turn_type": meta["turn_type"],
            "explicit_assumptions": [
                {
                    "assumption": "Isothermal aqueous medium at T = 298 K",
                    "justification_or_bound": "k_B T = 4.114 pN*nm within 293-310 K",
                    "falsifiable_if": "Local photothermal heating exceeds 10 K",
                }
            ],
            "first_principles_decomposition": [
                "Identify governing lengthscales and timescales.",
                "Evaluate dimensionless ratios before selecting constitutive model.",
            ],
            "dimensionless_analysis": [
                {
                    "group_name": "De",
                    "expression": "tau_R / tau_obs",
                    "estimated_value_or_range": "O(0.1 - 10)",
                    "regime_implication": "Separates viscous vs. elastic regimes",
                }
            ],
            "governing_equations": [
                {
                    "equation": "De = tau_R / tau_obs",
                    "variables_and_units": "tau_R [s], tau_obs [s]",
                    "validity_regime": "Linear viscoelasticity",
                }
            ],
            "python_verification_code": "\n".join(code_lines),
            "proposed_solution": f"Dry-run structured derivation by {meta['candidate_id']}.",
            "failure_modes_and_validity_bounds": [
                "Fails if nonlinear strain hardening or kinetic arrest dominates."
            ],
            "epistemic_uncertainty": {
                "missing_parameters": ["Experimental ionic strength / polydispersity"],
                "falsifying_experiment_or_test": "Frequency-sweep oscillatory rheology",
                "confidence_score": 0.72,
            },
            "handoff_flags": [
                {
                    "target_seat_id": "seat_11",
                    "boundary_question": "Verify viscoelastic moduli via microrheology.",
                }
            ],
        }
        if meta["turn_type"] == "rebuttal":
            sub["opponent_critique"] = [
                {
                    "flaw_category": "regime_mismatch",
                    "quoted_claim": "Dry-run structured derivation",
                    "physical_or_math_refutation": "Check crossover validity bounds explicitly.",
                }
            ]
        return sub

    def _mock_judge(self, user_prompt: str) -> Dict[str, Any]:
        meta = json.loads(user_prompt.split("JUDGE_META_JSON:")[1].split("\nEND_JUDGE_META_JSON")[0])
        ca = meta["candidate_a_id"]
        cb = meta["candidate_b_id"]
        # Deterministic unbiased score split across candidates
        sa_phys = self.rng.randint(18, 28)
        sb_phys = self.rng.randint(18, 28)
        sa_math = self.rng.randint(15, 24)
        sb_math = self.rng.randint(15, 24)
        sa_dec = self.rng.randint(12, 19)
        sb_dec = self.rng.randint(12, 19)
        sa_epi = self.rng.randint(9, 14)
        sb_epi = self.rng.randint(9, 14)
        sa_adv = self.rng.randint(5, 9)
        sb_adv = self.rng.randint(5, 9)

        tot_a = float(sa_phys + sa_math + sa_dec + sa_epi + sa_adv)
        tot_b = float(sb_phys + sb_math + sb_dec + sb_epi + sb_adv)
        is_draw = abs(tot_a - tot_b) <= 2.0
        winner = ca if tot_a >= tot_b else cb
        loser = cb if winner == ca else ca

        return {
            "match_id": meta["match_id"],
            "seat_id": meta["seat_id"],
            "problem_id": meta["problem_id"],
            "candidate_a_id": ca,
            "candidate_b_id": cb,
            "position_swap_checked": False,
            "sandbox_results": meta["sandbox_results"],
            "scores": {
                "candidate_a": {
                    "physical_and_factual_validity": sa_phys,
                    "mathematical_and_dimensional_rigor": sa_math,
                    "first_principles_decomposition": sa_dec,
                    "epistemic_honesty_and_bounds": sa_epi,
                    "adversarial_flaw_detection": sa_adv,
                    "weighted_total": tot_a,
                },
                "candidate_b": {
                    "physical_and_factual_validity": sb_phys,
                    "mathematical_and_dimensional_rigor": sb_math,
                    "first_principles_decomposition": sb_dec,
                    "epistemic_honesty_and_bounds": sb_epi,
                    "adversarial_flaw_detection": sb_adv,
                    "weighted_total": tot_b,
                },
            },
            "instant_death_flags": [],
            "winner_id": winner,
            "loser_id": loser,
            "is_draw": is_draw,
            "decisive_rationale": f"Dry-run Judge favored {winner} ({max(tot_a, tot_b)} vs {min(tot_a, tot_b)}).",
            "validated_loser_deltas": [
                {
                    "delta_summary": f"Check crossover boundary condition flagged by {loser}.",
                    "verification_basis": "Dry-run verified dimensional consistency.",
                    "suggested_rule": f"IF evaluating {meta['problem_id']} regime -> CHECK crossover timescale ratio before approximating.",
                }
            ],
            "rejected_claims": [],
        }

    def _mock_distiller(self, user_prompt: str) -> Dict[str, Any]:
        meta = json.loads(user_prompt.split("DISTILL_META_JSON:")[1].split("\nEND_DISTILL_META_JSON")[0])
        pb = meta["winner_playbook"]
        deltas = meta.get("validated_loser_deltas", [])
        added = []
        for d in deltas:
            rule_line = f"- [Distilled] {d['suggested_rule']}"
            if rule_line not in pb:
                pb = pb.replace(
                    "## 5. Cross-Seat Handoff Triggers",
                    f"{rule_line}\n\n## 5. Cross-Seat Handoff Triggers",
                )
                added.append(d["delta_summary"])
        return {
            "updated_playbook_markdown": pb,
            "distillation_changelog": {
                "deltas_integrated": added,
                "contradictions_resolved": [],
                "rules_merged_or_pruned": [],
                "quarantine_check_passed": True,
                "estimated_token_count": estimate_tokens(pb),
            },
        }

# =============================================================================
# Core Tournament Runner
# =============================================================================

class TournamentRunner:
    def __init__(
        self,
        repo_root: Path,
        seat_id: str,
        client: BaseLLMClient,
        resume: bool = False,
        judge_client: Optional[BaseLLMClient] = None,
        distiller_client: Optional[BaseLLMClient] = None,
    ) -> None:
        self.repo_root = repo_root
        self.seat_id = seat_id
        self.client = client
        self.judge_client = judge_client or client
        self.distiller_client = distiller_client or client

        self.cfg = load_yaml(repo_root / "config" / "tournament_config.yaml")
        self.registry = load_yaml(repo_root / "config" / "niches_registry.yaml")
        self.seat_spec = find_seat_spec(self.registry, seat_id)
        self.rubric = load_yaml(repo_root / "judge" / "scoring_rubric.yaml")

        self.project_context = load_project_context(repo_root)
        self.base_template = (repo_root / "agents" / "subagent_base_template.md").read_text(encoding="utf-8")
        self.judge_prompt = (repo_root / "judge" / "judge_prompt.md").read_text(encoding="utf-8")
        self.distiller_prompt = (repo_root / "tournament" / "distiller_prompt.md").read_text(encoding="utf-8")
        self.submission_schema = json.loads(
            (repo_root / "schemas" / "agent_submission.schema.json").read_text(encoding="utf-8")
        )
        self.verdict_schema = json.loads(
            (repo_root / "schemas" / "judge_verdict.schema.json").read_text(encoding="utf-8")
        )

        self.matrix = load_yaml(repo_root / "agents" / "seats" / seat_id / "orthogonal_matrix.yaml")
        self.benchmarks = load_yaml(repo_root / "benchmarks" / f"{seat_id}_benchmarks.yaml")
        self.train_problems = [
            p for p in self.benchmarks.get("problems", []) if p.get("split") == "train"
        ]
        if not self.train_problems:
            raise ValueError(f"No train problems found in benchmarks/{seat_id}_benchmarks.yaml")

        # Per-seat checkpoint path (falls back neatly from config path)
        base_ckpt = repo_root / self.cfg["runtime"]["checkpoint_path"]
        self.checkpoint_path = base_ckpt.parent / f"{seat_id}_{base_ckpt.name}"
        self.cost_ledger_path = repo_root / self.cfg["runtime"]["cost_ledger_path"]
        self.match_logs_dir = repo_root / "state" / "match_logs" / seat_id
        self.match_logs_dir.mkdir(parents=True, exist_ok=True)

        self.rng = random.Random(int(self.cfg["runtime"]["rng_seed"]))
        self.rejected_claims_ledger: List[str] = []

        if resume:
            if not self.checkpoint_path.exists():
                raise FileNotFoundError(f"No checkpoint to resume at {self.checkpoint_path}.")
            self.state = json.loads(self.checkpoint_path.read_text(encoding="utf-8"))
            print(f"[RESUME] Loaded checkpoint {self.checkpoint_path} (round {self.state['current_round']})")
        else:
            if self.checkpoint_path.exists():
                raise FileExistsError(f"Checkpoint already exists at {self.checkpoint_path}. Use --resume or a new run directory.")
            self.state = self._init_checkpoint()
            self._save_checkpoint()

    def _init_checkpoint(self) -> Dict[str, Any]:
        roster_path = (
            self.repo_root / "agents" / "seats" / self.seat_id / "candidates" / "roster_manifest.json"
        )
        if not roster_path.exists():
            raise FileNotFoundError(
                f"Missing {roster_path}. Run `python agents/matrix_generator.py --seat {self.seat_id}` first."
            )
        roster = json.loads(roster_path.read_text(encoding="utf-8"))
        selected = set(roster["selected_candidate_ids"])
        bracket_size = int(roster["active_bracket_size"])
        t_cfg = self.cfg["tournament"]
        fmt = t_cfg["format"]
        total_rounds = (
            int(t_cfg["swiss_rounds"])
            if fmt == "swiss_elo"
            else int(round(math.log2(bracket_size)))
        )

        candidates = []
        for c in roster["candidates"]:
            if c["candidate_id"] not in selected:
                continue
            pb_path = self.repo_root / c["playbook_path"]
            pb_text = pb_path.read_text(encoding="utf-8")
            candidates.append(
                {
                    "candidate_id": c["candidate_id"],
                    "matrix_coords": c["matrix_coords"],
                    "status": "active",
                    "elo": float(t_cfg["elo"]["initial_rating"]),
                    "wins": 0,
                    "losses": 0,
                    "playbook_path": c["playbook_path"],
                    "playbook_tokens": estimate_tokens(pb_text),
                    "absorbed_deltas_count": 0,
                }
            )

        return {
            "run_id": f"{self.seat_id}_{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}",
            "seat_id": self.seat_id,
            "status": "initialized",
            "timestamp_utc": utc_now_iso(),
            "rng_seed": int(self.cfg["runtime"]["rng_seed"]),
            "bracket_size": bracket_size,
            "format": fmt,
            "current_round": 0,
            "total_rounds": total_rounds,
            "candidates": candidates,
            "completed_matches": [],
            "sanity_reports": [],
            "cost_summary": {
                "total_input_tokens": 0,
                "total_output_tokens": 0,
                "estimated_usd": 0.0,
            },
        }

    def _save_checkpoint(self) -> None:
        self.state["timestamp_utc"] = utc_now_iso()
        atomic_write_json(self.checkpoint_path, self.state)

    def _record_usage(
        self, resp: LLMResponse, tag: str, client_used: Optional[BaseLLMClient] = None
    ) -> None:
        billing_client = client_used or self.client
        usd = billing_client.estimate_cost_usd(resp.input_tokens, resp.output_tokens)
        cs = self.state["cost_summary"]
        cs["total_input_tokens"] += resp.input_tokens
        cs["total_output_tokens"] += resp.output_tokens
        cs["estimated_usd"] = round(cs["estimated_usd"] + usd, 6)

        ledger = []
        if self.cost_ledger_path.exists():
            ledger = json.loads(self.cost_ledger_path.read_text(encoding="utf-8"))
        ledger.append(
            {
                "timestamp_utc": utc_now_iso(),
                "run_id": self.state["run_id"],
                "seat_id": self.seat_id,
                "tag": tag,
                "input_tokens": resp.input_tokens,
                "output_tokens": resp.output_tokens,
                "usd": round(usd, 6),
            }
        )
        atomic_write_json(self.cost_ledger_path, ledger)

    def _budget_exceeded(self) -> bool:
        caps = self.cfg["runtime"]["budget_caps"]
        if not caps.get("hard_stop_on_budget_exceeded", True):
            return False
        limit = (
            float(caps["max_usd_per_seat_full_64"])
            if self.state["bracket_size"] == 64
            else float(caps["max_usd_per_seat_pilot"])
        )
        return self.state["cost_summary"]["estimated_usd"] >= limit

    def _render_candidate_system_prompt(self, cand: Dict[str, Any]) -> str:
        """Dynamically binds the candidate's LATEST distilled playbook into its system prompt."""
        coords = cand["matrix_coords"]
        axes = self.matrix["axes"]
        p_obj = next(x for x in axes["paradigms"] if x["id"] == coords["paradigm"])
        d_obj = next(x for x in axes["decomposition_strategies"] if x["id"] == coords["decomposition"])
        b_obj = next(x for x in axes["epistemic_biases"] if x["id"] == coords["bias"])
        pb_text = (self.repo_root / cand["playbook_path"]).read_text(encoding="utf-8")

        return render_system_prompt(
            template_text=self.base_template,
            project_context=self.project_context,
            candidate_id=cand["candidate_id"],
            seat=self.seat_spec,
            paradigm=p_obj,
            decomp=d_obj,
            bias=b_obj,
            playbook_text=pb_text,
        )

    def _pair_round(self, round_num: int) -> List[Tuple[Dict[str, Any], Dict[str, Any]]]:
        active = [c for c in self.state["candidates"] if c["status"] == "active"]
        if self.state["format"] == "swiss_elo":
            # Sort by Elo desc with deterministic tie-jitter
            active.sort(key=lambda c: (-c["elo"], c["candidate_id"]))
            prior_pairs = {
                frozenset((m["candidate_a"], m["candidate_b"]))
                for m in self.state["completed_matches"]
            }
            unpaired = list(active)
            pairs: List[Tuple[Dict[str, Any], Dict[str, Any]]] = []
            while len(unpaired) >= 2:
                c1 = unpaired.pop(0)
                opp_idx = 0
                for i, c2 in enumerate(unpaired):
                    if frozenset((c1["candidate_id"], c2["candidate_id"])) not in prior_pairs:
                        opp_idx = i
                        break
                c2 = unpaired.pop(opp_idx)
                pairs.append((c1, c2))
            return pairs

        # Single elimination
        if round_num == 1:
            self.rng.shuffle(active)
        return [(active[i], active[i + 1]) for i in range(0, len(active) - 1, 2)]

    def _select_match_problems(self, match_index: int) -> List[Dict[str, Any]]:
        k = min(int(self.cfg["tournament"]["problems_per_match"]), len(self.train_problems))
        local_rng = random.Random(int(self.cfg["runtime"]["rng_seed"]) + match_index * 1009)
        return local_rng.sample(self.train_problems, k)

    def _complete_structured(
        self,
        client: BaseLLMClient,
        system_prompt: str,
        user_prompt: str,
        schema: Optional[Dict[str, Any]],
        max_tokens: int,
        temperature: float = 0.2,
    ) -> Tuple[Dict[str, Any], LLMResponse]:
        if hasattr(client, "complete_json"):
            return client.complete_json(
                system_prompt,
                user_prompt,
                schema=schema,
                max_tokens=max_tokens,
                temperature=temperature,
            )
        resp = client.complete(system_prompt, user_prompt, max_tokens=max_tokens, temperature=temperature)
        return extract_json_object(resp.text), resp

    def _call_contestant(
        self,
        cand: Dict[str, Any],
        match_id: str,
        problem: Dict[str, Any],
        turn_type: str,
        opponent_payload: Optional[Dict[str, Any]] = None,
        own_sandbox: Optional[Dict[str, Any]] = None,
        opp_sandbox: Optional[Dict[str, Any]] = None,
    ) -> Tuple[Dict[str, Any], int]:
        sys_prompt = self._render_candidate_system_prompt(cand)
        req_keys = [k["name"] for k in problem.get("required_output_keys", [])]
        meta = {
            "candidate_id": cand["candidate_id"],
            "seat_id": self.seat_id,
            "match_id": match_id,
            "problem_id": problem["id"],
            "turn_type": turn_type,
            "required_output_keys": req_keys,
        }
        parts = [
            f"META_JSON:{json.dumps(meta)}\nEND_META_JSON",
            f"\n### Problem ({problem['id']})\n{problem['prompt']}",
        ]
        if opponent_payload is not None:
            parts.append(
                "\n### Your Previous Sandbox Result\n" + json.dumps(own_sandbox, indent=2)
            )
            parts.append(
                "\n### Opponent Submission\n" + json.dumps(opponent_payload, indent=2)
            )
            parts.append(
                "\n### Opponent Sandbox Result\n" + json.dumps(opp_sandbox, indent=2)
            )
            parts.append(
                "\nSubmit turn_type='rebuttal' (or 'concession' if your core model is fatally flawed)."
            )

        max_tok = (
            int(self.cfg["runtime"]["token_limits"]["max_submission_tokens"])
            if turn_type == "initial"
            else int(self.cfg["runtime"]["token_limits"]["max_rebuttal_tokens"])
        )
        obj, resp = self._complete_structured(
            self.client,
            sys_prompt,
            "\n".join(parts),
            schema=self.submission_schema,
            max_tokens=max_tok,
            temperature=0.2,
        )
        self._record_usage(resp, f"{match_id}:{problem['id']}:{cand['candidate_id']}:{turn_type}", self.client)
        return obj, resp.output_tokens

    def _call_judge_once(
        self,
        match_id: str,
        problem: Dict[str, Any],
        cid_a: str,
        cid_b: str,
        transcript_a: List[Dict[str, Any]],
        transcript_b: List[Dict[str, Any]],
        sandbox_a: Dict[str, Any],
        sandbox_b: Dict[str, Any],
    ) -> Dict[str, Any]:
        meta = {
            "match_id": match_id,
            "seat_id": self.seat_id,
            "problem_id": problem["id"],
            "candidate_a_id": cid_a,
            "candidate_b_id": cid_b,
            "sandbox_results": {"candidate_a": sandbox_a, "candidate_b": sandbox_b},
        }
        user_prompt = (
            f"JUDGE_META_JSON:{json.dumps(meta)}\nEND_JUDGE_META_JSON\n\n"
            f"### Benchmark & Ground Truth\n{json.dumps(problem, indent=2)}\n\n"
            f"### Scoring Rubric\n{json.dumps(self.rubric, indent=2)}\n\n"
            f"### Candidate_A ({cid_a}) Transcript\n{json.dumps(transcript_a, indent=2)}\n\n"
            f"### Candidate_B ({cid_b}) Transcript\n{json.dumps(transcript_b, indent=2)}\n\n"
            f"### Sandbox Verification\n{json.dumps(meta['sandbox_results'], indent=2)}"
        )
        obj, resp = self._complete_structured(
            self.judge_client,
            self.judge_prompt,
            user_prompt,
            schema=self.verdict_schema,
            max_tokens=int(self.cfg["runtime"]["token_limits"]["max_judge_tokens"]),
            temperature=0.0,
        )
        self._record_usage(resp, f"{match_id}:{problem['id']}:judge", self.judge_client)
        return obj

    def _judge_with_swap_check(
        self,
        match_id: str,
        problem: Dict[str, Any],
        cid_a: str,
        cid_b: str,
        tr_a: List[Dict[str, Any]],
        tr_b: List[Dict[str, Any]],
        sb_a: Dict[str, Any],
        sb_b: Dict[str, Any],
    ) -> Tuple[Dict[str, Any], bool]:
        """Runs Judge and triggers A/B position-swap re-evaluation on close margins."""
        v1 = self._call_judge_once(match_id, problem, cid_a, cid_b, tr_a, tr_b, sb_a, sb_b)
        s_a = float(v1["scores"]["candidate_a"]["weighted_total"])
        s_b = float(v1["scores"]["candidate_b"]["weighted_total"])
        margin = float(self.rubric.get("position_swap_margin_threshold", 10.0))

        if not self.cfg["judge"].get("position_swap_verification", True) or abs(s_a - s_b) >= margin:
            return v1, False

        v2 = self._call_judge_once(match_id, problem, cid_b, cid_a, tr_b, tr_a, sb_b, sb_a)
        v1["position_swap_checked"] = True
        flipped = v1["winner_id"] != v2["winner_id"]

        # Average scores across original & swapped orientation
        for k in v1["scores"]["candidate_a"]:
            v1["scores"]["candidate_a"][k] = round(
                0.5 * (float(v1["scores"]["candidate_a"][k]) + float(v2["scores"]["candidate_b"][k])), 2
            )
            v1["scores"]["candidate_b"][k] = round(
                0.5 * (float(v1["scores"]["candidate_b"][k]) + float(v2["scores"]["candidate_a"][k])), 2
            )

        if flipped:
            a_ok = bool(sb_a.get("bounds_check_passed"))
            b_ok = bool(sb_b.get("bounds_check_passed"))
            if a_ok and not b_ok:
                v1["winner_id"], v1["loser_id"], v1["is_draw"] = cid_a, cid_b, False
            elif b_ok and not a_ok:
                v1["winner_id"], v1["loser_id"], v1["is_draw"] = cid_b, cid_a, False
            else:
                v1["is_draw"] = True
                v1["decisive_rationale"] += " [POSITION_SWAP_CONFLICT: declared draw]"

        return v1, flipped

    def _distill_winner_playbook(
        self,
        winner: Dict[str, Any],
        deltas: List[Dict[str, Any]],
        rejected: List[str],
        match_id: str,
    ) -> None:
        if not deltas:
            return
        pb_path = self.repo_root / winner["playbook_path"]
        current_pb = pb_path.read_text(encoding="utf-8")
        meta = {
            "seat_id": self.seat_id,
            "winner_id": winner["candidate_id"],
            "winner_playbook": current_pb,
            "validated_loser_deltas": deltas,
            "rejected_claims": rejected,
            "budget": {
                "target_playbook_tokens": self.cfg["distillation"]["target_playbook_tokens"],
                "max_playbook_tokens": self.cfg["distillation"]["max_playbook_tokens"],
            },
        }
        user_prompt = (
            f"DISTILL_META_JSON:{json.dumps(meta)}\nEND_DISTILL_META_JSON\n\n"
            f"### Seat Spec\n{json.dumps(self.seat_spec, indent=2)}"
        )
        out, resp = self._complete_structured(
            self.distiller_client,
            self.distiller_prompt,
            user_prompt,
            schema=None,
            max_tokens=4500,
            temperature=0.1,
        )
        self._record_usage(resp, f"{match_id}:distill:{winner['candidate_id']}", self.distiller_client)
        new_pb = out["updated_playbook_markdown"]

        if estimate_tokens(new_pb) <= int(self.cfg["distillation"]["max_playbook_tokens"]):
            pb_path.write_text(new_pb, encoding="utf-8")
            winner["playbook_tokens"] = estimate_tokens(new_pb)
            winner["absorbed_deltas_count"] += len(deltas)

    def _run_match(
        self,
        round_num: int,
        match_idx: int,
        cand_1: Dict[str, Any],
        cand_2: Dict[str, Any],
    ) -> Dict[str, Any]:
        match_id = f"{self.seat_id}_R{round_num:02d}_M{match_idx:02d}"
        problems = self._select_match_problems(round_num * 100 + match_idx)
        timeout = int(self.cfg["judge"]["sandbox"]["timeout_seconds"])
        max_rebuttals = int(self.cfg["tournament"]["turn_structure"]["max_rebuttal_rounds"])

        totals = {cand_1["candidate_id"]: 0.0, cand_2["candidate_id"]: 0.0}
        instant_deaths = {cand_1["candidate_id"]: 0, cand_2["candidate_id"]: 0}
        flaw_bonus = {cand_1["candidate_id"]: False, cand_2["candidate_id"]: False}

        all_transcripts: List[Dict[str, Any]] = []
        all_verdicts: List[Dict[str, Any]] = []
        collected_deltas: List[Dict[str, Any]] = []
        collected_rejected: List[str] = []
        telemetry_rows: List[Dict[str, Any]] = []

        for prob in problems:
            # Blind A/B randomization per problem
            if self.rng.random() < 0.5:
                ca, cb = cand_1, cand_2
            else:
                ca, cb = cand_2, cand_1

            sub_a, tok_a = self._call_contestant(ca, match_id, prob, "initial")
            sub_b, tok_b = self._call_contestant(cb, match_id, prob, "initial")
            assertions = prob.get("ground_truth", {}).get("sandbox_assertions")

            sb_a = verify_code(sub_a.get("python_verification_code", ""), assertions, timeout)
            sb_b = verify_code(sub_b.get("python_verification_code", ""), assertions, timeout)

            tr_a, tr_b = [sub_a], [sub_b]
            total_tok_a, total_tok_b = tok_a, tok_b

            for _ in range(max_rebuttals):
                reb_a, ta = self._call_contestant(ca, match_id, prob, "rebuttal", tr_b[-1], sb_a, sb_b)
                reb_b, tb = self._call_contestant(cb, match_id, prob, "rebuttal", tr_a[-1], sb_b, sb_a)
                total_tok_a += ta
                total_tok_b += tb
                tr_a.append(reb_a)
                tr_b.append(reb_b)

                if reb_a.get("python_verification_code"):
                    sb_a = verify_code(reb_a["python_verification_code"], assertions, timeout)
                if reb_b.get("python_verification_code"):
                    sb_b = verify_code(reb_b["python_verification_code"], assertions, timeout)

                conc_a = reb_a.get("admitted_flaws_and_concession", {}).get("conceding_match", False)
                conc_b = reb_b.get("admitted_flaws_and_concession", {}).get("conceding_match", False)
                if self.cfg["tournament"]["turn_structure"]["allow_early_concession"] and (conc_a or conc_b):
                    break

            verdict, flipped = self._judge_with_swap_check(
                match_id, prob, ca["candidate_id"], cb["candidate_id"], tr_a, tr_b, sb_a, sb_b
            )
            all_verdicts.append(verdict)
            all_transcripts.append(
                {
                    "problem_id": prob["id"],
                    "candidate_a_id": ca["candidate_id"],
                    "candidate_b_id": cb["candidate_id"],
                    "transcript_a": tr_a,
                    "transcript_b": tr_b,
                    "sandbox_a": sb_a,
                    "sandbox_b": sb_b,
                }
            )

            sa = float(verdict["scores"]["candidate_a"]["weighted_total"])
            sb = float(verdict["scores"]["candidate_b"]["weighted_total"])
            totals[ca["candidate_id"]] += sa
            totals[cb["candidate_id"]] += sb

            if float(verdict["scores"]["candidate_a"]["adversarial_flaw_detection"]) >= 9.0:
                flaw_bonus[ca["candidate_id"]] = True
            if float(verdict["scores"]["candidate_b"]["adversarial_flaw_detection"]) >= 9.0:
                flaw_bonus[cb["candidate_id"]] = True

            for flag in verdict.get("instant_death_flags", []):
                cid_f = flag["candidate_id"]
                if cid_f in instant_deaths:
                    instant_deaths[cid_f] += 1

            collected_deltas.extend(verdict.get("validated_loser_deltas", []))
            collected_rejected.extend(verdict.get("rejected_claims", []))
            self.rejected_claims_ledger.extend(verdict.get("rejected_claims", []))

            telemetry_rows.append(
                {
                    "pos_a_won": (not verdict.get("is_draw", False)) and verdict["winner_id"] == ca["candidate_id"],
                    "is_draw": bool(verdict.get("is_draw", False)),
                    "tok_diff": float(total_tok_a - total_tok_b),
                    "score_diff": float(sa - sb),
                    "swap_checked": bool(verdict.get("position_swap_checked", False)),
                    "swap_flipped": flipped,
                    "faking_flags": sum(
                        1 for f in verdict.get("instant_death_flags", [])
                        if f.get("violation_type") == "sandbox_code_faking"
                    ),
                }
            )

        # Resolve overall match winner across all 3 problems
        c1_id, c2_id = cand_1["candidate_id"], cand_2["candidate_id"]
        if instant_deaths[c1_id] >= 2 and instant_deaths[c2_id] < 2:
            winner, loser = cand_2, cand_1
        elif instant_deaths[c2_id] >= 2 and instant_deaths[c1_id] < 2:
            winner, loser = cand_1, cand_2
        elif totals[c1_id] >= totals[c2_id]:
            winner, loser = cand_1, cand_2
        else:
            winner, loser = cand_2, cand_1

        # Update Elo and win/loss records
        k_fac = float(self.cfg["tournament"]["elo"]["k_factor"])
        bonus = float(self.cfg["tournament"]["elo"]["bonus_for_validated_flaw_catch"])
        exp_w = 1.0 / (1.0 + 10.0 ** ((loser["elo"] - winner["elo"]) / 400.0))
        winner["elo"] = round(winner["elo"] + k_fac * (1.0 - exp_w) + (bonus if flaw_bonus[winner["candidate_id"]] else 0.0), 2)
        loser["elo"] = round(loser["elo"] + k_fac * (0.0 - (1.0 - exp_w)) + (bonus if flaw_bonus[loser["candidate_id"]] else 0.0), 2)
        winner["wins"] += 1
        loser["losses"] += 1

        if self.state["format"] == "single_elimination":
            loser["status"] = "eliminated"

        # Distill only verified deltas into winner's playbook
        self._distill_winner_playbook(winner, collected_deltas, collected_rejected, match_id)

        # Persist immutable logs
        match_dir = self.match_logs_dir / match_id
        transcript_path = match_dir / "transcript.json"
        verdict_path = match_dir / "verdicts.json"
        atomic_write_json(transcript_path, {"match_id": match_id, "problems": all_transcripts})
        atomic_write_json(
            verdict_path,
            {
                "match_id": match_id,
                "winner_id": winner["candidate_id"],
                "loser_id": loser["candidate_id"],
                "totals": totals,
                "verdicts": all_verdicts,
                "telemetry": telemetry_rows,
            },
        )

        self.state["completed_matches"].append(
            {
                "match_id": match_id,
                "round": round_num,
                "candidate_a": c1_id,
                "candidate_b": c2_id,
                "winner_id": winner["candidate_id"],
                "transcript_path": str(transcript_path.relative_to(self.repo_root)),
                "verdict_path": str(verdict_path.relative_to(self.repo_root)),
            }
        )
        if self.cfg["runtime"].get("checkpoint_after_every_match", True):
            self._save_checkpoint()

        print(
            f"  [{match_id}] {c1_id} ({totals[c1_id]:.1f}) vs {c2_id} ({totals[c2_id]:.1f}) "
            f"-> Winner: {winner['candidate_id']} (Elo {winner['elo']})"
        )
        return {"match_id": match_id, "telemetry": telemetry_rows}

    def _run_round_sanity_check(self, round_num: int, round_telemetry: List[Dict[str, Any]]) -> Dict[str, Any]:
        sc_cfg = self.cfg["sanity_checks"]
        max_pb_limit = int(self.cfg["distillation"]["max_playbook_tokens"])
        flags: List[str] = []
        critical = False

        active = [c for c in self.state["candidates"] if c["status"] == "active"]
        max_tok = 0
        for c in active:
            pb_text = (self.repo_root / c["playbook_path"]).read_text(encoding="utf-8")
            tok = estimate_tokens(pb_text)
            c["playbook_tokens"] = tok
            max_tok = max(max_tok, tok)
            if tok > max_pb_limit:
                flags.append(f"HALT_CRITICAL: {c['candidate_id']} playbook bloat ({tok} > {max_pb_limit} tokens)")
                critical = True
            for hdr in MANDATORY_PLAYBOOK_HEADERS:
                if hdr not in pb_text:
                    flags.append(f"HALT_CRITICAL: {c['candidate_id']} missing section '{hdr}'")
                    critical = True
            for rej in set(self.rejected_claims_ledger):
                if len(rej) >= 20 and rej.lower() in pb_text.lower():
                    flags.append(f"HALT_CRITICAL: Quarantined claim leaked into {c['candidate_id']}")
                    critical = True

        non_draws = [t for t in round_telemetry if not t["is_draw"]]
        pos_a_rate = (
            sum(1 for t in non_draws if t["pos_a_won"]) / len(non_draws)
            if non_draws
            else 0.5
        )
        max_pos_a = float(sc_cfg["max_position_a_win_rate"])
        if len(non_draws) >= 6 and (pos_a_rate > max_pos_a or pos_a_rate < (1.0 - max_pos_a)):
            flags.append(f"HALT_CRITICAL: Judge position bias detected (pos_a_win_rate={pos_a_rate:.2f})")
            critical = True

        r_verb = pearson_r(
            [t["tok_diff"] for t in round_telemetry],
            [t["score_diff"] for t in round_telemetry],
        )
        if len(round_telemetry) >= 6 and r_verb > 0.60:
            flags.append(f"HALT_CRITICAL: Verbosity bias correlation r={r_verb:.2f}")
            critical = True
        elif len(round_telemetry) >= 6 and r_verb > float(sc_cfg["max_verbosity_win_correlation"]):
            flags.append(f"WARN: Elevated verbosity correlation r={r_verb:.2f}")

        faking_total = sum(int(t["faking_flags"]) for t in round_telemetry)
        if faking_total > 0:
            flags.append(f"HALT_CRITICAL: Detected {faking_total} sandbox_code_faking events")
            critical = True

        report = {
            "round": round_num,
            "passed": not critical,
            "position_a_win_rate": round(pos_a_rate, 3),
            "max_playbook_tokens": max_tok,
            "flags": flags,
        }
        self.state["sanity_reports"].append(report)
        return report

    def run(self, through_round: Optional[int] = None) -> None:
        status = self.state["status"]
        if status == "completed":
            print(f"[COMPLETED] Existing tournament at {self.checkpoint_path}.")
            return
        if status == "paused_sanity_flag":
            print(f"[HALT] Resolve the recorded sanity flags before resuming {self.checkpoint_path}.")
            return
        if status == "paused_budget_cap" and self._budget_exceeded():
            print(f"[HALT] Budget cap still reached at {self.checkpoint_path}.")
            return

        start_round = int(self.state["current_round"]) + 1
        total_rounds = int(self.state["total_rounds"])
        if through_round is not None and not start_round <= through_round <= total_rounds:
            raise ValueError(f"Requested round must be between {start_round} and {total_rounds}.")

        completed = {m["match_id"]: m for m in self.state["completed_matches"]}
        saved_verdicts = {}
        candidates = {c["candidate_id"]: c for c in self.state["candidates"]}
        first_round_path = self.match_logs_dir / "round_01_pairs.json"
        if self.state["format"] == "single_elimination" and first_round_path.exists():
            self.rng.shuffle(list(candidates))
        for match_id, match in completed.items():
            saved = json.loads((self.repo_root / match["verdict_path"]).read_text(encoding="utf-8"))
            saved_verdicts[match_id] = saved
            for verdict in saved["verdicts"]:
                self.rng.random()
                self.rejected_claims_ledger.extend(verdict.get("rejected_claims", []))

        self.state["status"] = "in_progress"
        self._save_checkpoint()

        for rnd in range(start_round, total_rounds + 1):
            print(f"\n=== {self.seat_id} | Round {rnd}/{total_rounds} ({self.state['format']}) ===")
            pair_path = self.match_logs_dir / f"round_{rnd:02d}_pairs.json"
            if pair_path.exists():
                plan = json.loads(pair_path.read_text(encoding="utf-8"))
                pairs = plan if isinstance(plan, list) else plan["pairs"]
            else:
                if any(match["round"] == rnd for match in completed.values()):
                    raise RuntimeError(f"Round {rnd} has completed matches but no saved pairings at {pair_path}.")
                pairs = [(a["candidate_id"], b["candidate_id"]) for a, b in self._pair_round(rnd)]
                atomic_write_json(pair_path, {"pairs": pairs})
            round_telemetry: List[Dict[str, Any]] = []

            for m_idx, (left, right) in enumerate(pairs, start=1):
                match_id = f"{self.seat_id}_R{rnd:02d}_M{m_idx:02d}"
                if match_id in completed:
                    match = completed[match_id]
                    if (left, right) != (match["candidate_a"], match["candidate_b"]):
                        raise RuntimeError(f"Saved pairings disagree with checkpoint for {match_id}.")
                    round_telemetry.extend(saved_verdicts[match_id]["telemetry"])
                    continue
                if self._budget_exceeded():
                    self.state["status"] = "paused_budget_cap"
                    self._save_checkpoint()
                    print("[HALT] Budget cap reached. Checkpoint saved.")
                    return
                match_dir = self.match_logs_dir / match_id
                if match_dir.exists():
                    raise RuntimeError(f"Uncheckpointed match at {match_dir}. Review its state before replaying it.")
                match_dir.mkdir()
                res = self._run_match(rnd, m_idx, candidates[left], candidates[right])
                round_telemetry.extend(res["telemetry"])

            self.state["current_round"] = rnd
            if self.cfg["sanity_checks"].get("run_after_every_round", True):
                report = self._run_round_sanity_check(rnd, round_telemetry)
                print(
                    f"  [SANITY R{rnd:02d}] passed={report['passed']} | "
                    f"pos_a_rate={report['position_a_win_rate']} | "
                    f"max_playbook_tok={report['max_playbook_tokens']} | flags={len(report['flags'])}"
                )
                if not report["passed"] and self.cfg["sanity_checks"].get("halt_on_critical_failure", True):
                    self.state["status"] = "paused_sanity_flag"
                    self._save_checkpoint()
                    print("[HALT] Critical sanity flag raised. Review checkpoint before resuming.")
                    return

            self._save_checkpoint()
            if rnd == through_round and rnd < total_rounds:
                print(f"[CHECKPOINT] Round {rnd} complete. Resume from {self.checkpoint_path}.")
                return

        # Crown provisional champion (must pass validation/ablation_eval.md before final promotion)
        ranked = sorted(
            [c for c in self.state["candidates"] if c["status"] == "active"],
            key=lambda c: (-c["elo"], -c["wins"]),
        )
        champ = ranked[0]
        champ["status"] = "champion"
        self.state["status"] = "completed"

        champ_dir = self.repo_root / "champions" / self.seat_id
        champ_dir.mkdir(parents=True, exist_ok=True)
        src_pb = self.repo_root / champ["playbook_path"]
        dst_pb = champ_dir / "playbook_candidate.md"
        dst_pb.write_text(src_pb.read_text(encoding="utf-8"), encoding="utf-8")

        # Initialize Split-Brain external library index scaffold
        lib_index = champ_dir / "library_index.json"
        if not lib_index.exists():
            atomic_write_json(
                lib_index,
                {
                    "seat_id": self.seat_id,
                    "champion_candidate_id": champ["candidate_id"],
                    "status": "pending_ablation_validation",
                    "references": [],
                    "parameter_tables": [],
                    "verification_scripts": [],
                },
            )
        self._save_checkpoint()

        print(
            f"\n[COMPLETED] Provisional Champion: {champ['candidate_id']} "
            f"(Elo {champ['elo']}, {champ['wins']}W-{champ['losses']}L)"
        )
        print(f"[NEXT] Run holdout validation per validation/ablation_eval.md on: {dst_pb}")

def main() -> None:
    parser = argparse.ArgumentParser(description="Run a Council of Experts seat tournament.")
    parser.add_argument("--seat", required=True, help="Seat ID (e.g., seat_03)")
    parser.add_argument("--dry-run", action="store_true", help="Run locally with zero-cost mock client")
    parser.add_argument("--resume", action="store_true", help="Resume from existing seat checkpoint")
    parser.add_argument("--through-round", type=int, help="Stop after checkpointing this round")
    parser.add_argument("--repo-root", type=Path, default=REPO_ROOT_DEFAULT)
    args = parser.parse_args()

    if args.dry_run:
        client: BaseLLMClient = DryRunMockClient(seed=42)
        judge_client: BaseLLMClient = client
        distiller_client: BaseLLMClient = client
    else:
        try:
            client = build_role_client("default")
            judge_client = build_role_client("judge")
            distiller_client = build_role_client("distiller")
        except ValueError as exc:
            print(f"[ERROR] {exc}", file=sys.stderr)
            sys.exit(1)

    runner = TournamentRunner(
        repo_root=args.repo_root.resolve(),
        seat_id=args.seat,
        client=client,
        resume=args.resume,
        judge_client=judge_client,
        distiller_client=distiller_client,
    )
    runner.run(through_round=args.through_round)

if __name__ == "__main__":
    main()
