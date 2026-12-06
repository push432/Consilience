"""
Automated Anti-Overfitting Ablation & Champion Promotion Runner.

Implements `validation/ablation_eval.md`:
  1. Verifies zero holdout leakage in `state/match_logs/<seat_id>/`.
  2. Runs every `split: holdout` problem independently across 3 arms:
     - Arm A: Bare Baseline (`project_context.md` + submission schema only)
     - Arm B: Naive PhD Prompt (Arm A + generic persona + `niches_registry.yaml` summary)
     - Arm C: Tournament Champion (`subagent_base_template.md` + `playbook_candidate.md`)
  3. Executes all verification code inside `judge/verifier_sandbox.py`.
  4. Runs blind pairwise judging (`C vs A`, `C vs B`) with MANDATORY A/B position swap.
  5. Evaluates all 6 quantitative promotion gates and promotes `playbook_candidate.md`
     -> `playbook.md` if all gates pass.

Usage:
  python validation/run_ablation.py --seat seat_03 --dry-run
  python validation/run_ablation.py --seat seat_03
"""

from __future__ import annotations

import argparse
import json
import os
import random
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

REPO_ROOT_DEFAULT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT_DEFAULT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT_DEFAULT))

from agents.matrix_generator import find_seat_spec, load_project_context, render_system_prompt  # noqa: E402
from judge.verifier_sandbox import verify_code  # noqa: E402
from tournament.llm_client import build_role_client  # noqa: E402
from tournament.runner import (  # noqa: E402
    BaseLLMClient,
    LLMResponse,
    atomic_write_json,
    estimate_tokens,
    extract_json_object,
    load_yaml,
    utc_now_iso,
)

class AblationDryRunClient(BaseLLMClient):
    """Deterministic zero-cost mock client for testing `run_ablation.py` locally."""

    def __init__(self, seed: int = 101) -> None:
        super().__init__(0.0, 0.0)
        self.rng = random.Random(seed)

    def complete(
        self,
        system_prompt: str,
        user_prompt: str,
        max_tokens: int = 3500,
        temperature: float = 0.0,
    ) -> LLMResponse:
        if "Neutral, Fact-Based Scientific Judge" in system_prompt:
            meta = json.loads(user_prompt.split("JUDGE_META_JSON:")[1].split("\nEND_JUDGE_META_JSON")[0])
            ca, cb = meta["candidate_a_id"], meta["candidate_b_id"]
            # Simulate Champion (ARM_C) outperforming ARM_B and ARM_A regardless of A/B slot
            def base_score(cid: str) -> Dict[str, float]:
                if "ARM_C" in cid:
                    vals = (27.0, 22.5, 18.0, 13.5, 8.0)
                elif "ARM_B" in cid:
                    vals = (22.0, 19.0, 14.5, 10.5, 6.5)
                else:
                    vals = (19.0, 16.5, 12.0, 9.0, 5.5)
                return {
                    "physical_and_factual_validity": vals[0],
                    "mathematical_and_dimensional_rigor": vals[1],
                    "first_principles_decomposition": vals[2],
                    "epistemic_honesty_and_bounds": vals[3],
                    "adversarial_flaw_detection": vals[4],
                    "weighted_total": sum(vals),
                }

            sa = base_score(ca)
            sb = base_score(cb)
            winner = ca if sa["weighted_total"] >= sb["weighted_total"] else cb
            loser = cb if winner == ca else ca
            payload = {
                "match_id": meta["match_id"],
                "seat_id": meta["seat_id"],
                "problem_id": meta["problem_id"],
                "candidate_a_id": ca,
                "candidate_b_id": cb,
                "position_swap_checked": True,
                "sandbox_results": meta["sandbox_results"],
                "scores": {"candidate_a": sa, "candidate_b": sb},
                "instant_death_flags": [],
                "winner_id": winner,
                "loser_id": loser,
                "is_draw": False,
                "decisive_rationale": f"Dry-run ablation judge favored {winner}.",
                "validated_loser_deltas": [],
                "rejected_claims": [],
            }
        else:
            meta = json.loads(user_prompt.split("META_JSON:")[1].split("\nEND_META_JSON")[0])
            keys = meta.get("required_output_keys", [])
            code_lines = ["import math", "RESULTS = {}"]
            for k in keys:
                code_lines.append(f"RESULTS['{k}'] = 1.0 + 0.0 * math.pi")
            code_lines.append("assert isinstance(RESULTS, dict)")
            payload = {
                "candidate_id": meta["candidate_id"],
                "seat_id": meta["seat_id"],
                "match_id": meta["match_id"],
                "problem_id": meta["problem_id"],
                "turn_type": "initial",
                "explicit_assumptions": [
                    {
                        "assumption": "Isothermal aqueous conditions at 298 K",
                        "justification_or_bound": "Standard lab temperature",
                        "falsifiable_if": "T shifts by > 10 K",
                    }
                ],
                "first_principles_decomposition": [
                    "Compute governing dimensionless numbers.",
                    "Derive exact balance equations and verify units.",
                ],
                "dimensionless_analysis": [],
                "governing_equations": [],
                "python_verification_code": "\n".join(code_lines),
                "proposed_solution": f"Dry-run ablation solution for {meta['candidate_id']}.",
                "failure_modes_and_validity_bounds": ["Check regime crossover limits."],
                "epistemic_uncertainty": {
                    "missing_parameters": ["Experimental prep variance"],
                    "falsifying_experiment_or_test": "Orthogonal control measurement",
                    "confidence_score": 0.75,
                },
                "handoff_flags": [],
            }

        txt = json.dumps(payload, indent=2)
        return LLMResponse(txt, estimate_tokens(system_prompt + user_prompt), estimate_tokens(txt))

def verify_no_holdout_leakage(repo_root: Path, seat_id: str, holdout_ids: List[str]) -> Tuple[bool, List[str]]:
    """Checks tournament match logs to verify zero holdout problem IDs leaked into training."""
    logs_dir = repo_root / "state" / "match_logs" / seat_id
    leaks: List[str] = []
    if not logs_dir.exists():
        return True, leaks

    for p in logs_dir.rglob("*.json"):
        if "ablation_eval" in p.parts:
            continue
        text = p.read_text(encoding="utf-8", errors="ignore")
        for hid in holdout_ids:
            if f'"{hid}"' in text:
                leaks.append(f"{hid} found in {p.relative_to(repo_root)}")
    return len(leaks) == 0, leaks

def build_arm_prompts(
    repo_root: Path,
    seat: Dict[str, Any],
    playbook_candidate_path: Path,
) -> Tuple[str, str, str, int]:
    """Constructs system prompts for Arm A (Bare), Arm B (Naive PhD), and Arm C (Champion)."""
    project_context = load_project_context(repo_root)
    schema_text = (repo_root / "schemas" / "agent_submission.schema.json").read_text(encoding="utf-8")
    base_template = (repo_root / "agents" / "subagent_base_template.md").read_text(encoding="utf-8")
    playbook_text = playbook_candidate_path.read_text(encoding="utf-8")
    playbook_tokens = estimate_tokens(playbook_text)

    json_footer = (
        "\n\n## Output Contract\n"
        "Return ONLY valid JSON conforming to this schema. Populate `RESULTS` dict in "
        "`python_verification_code` with all `required_output_keys` and explicit `assert` checks:\n"
        f"{schema_text}"
    )

    arm_a_prompt = f"# Bare Scientific Solver\n\n{project_context}{json_footer}"

    arm_b_prompt = (
        f"# Domain Expert Persona\n\n"
        f"You are a world-renowned professor and leading authority in **{seat['name']}**.\n"
        f"Core question: {seat['core_question']}\n"
        f"Scope: {'; '.join(seat.get('explicit_niches', []))}\n"
        f"Frameworks: {'; '.join(seat.get('governing_frameworks', []))}\n\n"
        f"{project_context}{json_footer}"
    )

    # Generic neutral coordinate block for Champion; its distilled Playbook carries its identity
    dummy = {"id": "CHAMPION", "name": "Distilled Tournament Champion", "directive": "Execute your distilled playbook with maximum physical rigor."}
    arm_c_prompt = render_system_prompt(
        template_text=base_template,
        project_context=project_context,
        candidate_id=f"{seat['id']}_C00",
        seat=seat,
        paradigm=dummy,
        decomp=dummy,
        bias=dummy,
        playbook_text=playbook_text,
    )
    return arm_a_prompt, arm_b_prompt, arm_c_prompt, playbook_tokens

def strip_arm_identifiers(submission: Dict[str, Any], blind_label: str) -> Dict[str, Any]:
    """Anonymizes a submission before passing it to the Neutral Judge."""
    cleaned = dict(submission)
    original_id = cleaned.get("candidate_id")
    if original_id:
        cleaned = json.loads(json.dumps(cleaned).replace(original_id, blind_label))
    cleaned["candidate_id"] = blind_label
    cleaned["match_id"] = "BLIND_ABLATION"
    cleaned.pop("matrix_coords", None)
    return cleaned

def run_blind_swapped_judge(
    client: BaseLLMClient,
    judge_prompt: str,
    rubric: Dict[str, Any],
    seat_id: str,
    problem: Dict[str, Any],
    label_x: str,
    sub_x: Dict[str, Any],
    sb_x: Dict[str, Any],
    label_y: str,
    sub_y: Dict[str, Any],
    sb_y: Dict[str, Any],
    max_judge_tokens: int,
    verdict_schema: Dict[str, Any] | None = None,
) -> Dict[str, Any]:
    """Runs mandatory dual-orientation (X vs Y and Y vs X) judging and averages scores."""

    # Keep the mock's synthetic scores while using neutral labels for every live judge.
    alias_x, alias_y = ("solver_x", "solver_y")
    if isinstance(client, AblationDryRunClient):
        alias_x, alias_y = label_x, label_y
    arms_by_alias = {alias_x: label_x, alias_y: label_y}

    def call_once(first_lbl: str, first_sub: Dict[str, Any], first_sb: Dict[str, Any],
                  sec_lbl: str, sec_sub: Dict[str, Any], sec_sb: Dict[str, Any], tag: str) -> Dict[str, Any]:
        meta = {
            "match_id": f"ablation_{problem['id']}_{tag}",
            "seat_id": seat_id,
            "problem_id": problem["id"],
            "candidate_a_id": first_lbl,
            "candidate_b_id": sec_lbl,
            "sandbox_results": {"candidate_a": first_sb, "candidate_b": sec_sb},
        }
        prompt = (
            f"JUDGE_META_JSON:{json.dumps(meta)}\nEND_JUDGE_META_JSON\n\n"
            f"### Benchmark & Ground Truth\n{json.dumps(problem, indent=2)}\n\n"
            f"### Scoring Rubric\n{json.dumps(rubric, indent=2)}\n\n"
            f"### Candidate_A ({first_lbl})\n{json.dumps([strip_arm_identifiers(first_sub, first_lbl)], indent=2)}\n\n"
            f"### Candidate_B ({sec_lbl})\n{json.dumps([strip_arm_identifiers(sec_sub, sec_lbl)], indent=2)}\n\n"
            f"### Sandbox Results\n{json.dumps(meta['sandbox_results'], indent=2)}"
        )
        if hasattr(client, "complete_json"):
            obj, _ = client.complete_json(
                judge_prompt, prompt, schema=verdict_schema, max_tokens=max_judge_tokens, temperature=0.0
            )
        else:
            resp = client.complete(judge_prompt, prompt, max_tokens=max_judge_tokens, temperature=0.0)
            obj = extract_json_object(resp.text)
        for field in ("candidate_a_id", "candidate_b_id", "winner_id", "loser_id"):
            if obj.get(field) in arms_by_alias:
                obj[field] = arms_by_alias[obj[field]]
        for flag in obj.get("instant_death_flags", []):
            flag["candidate_id"] = arms_by_alias[flag["candidate_id"]]
        return obj

    v1 = call_once(alias_x, sub_x, sb_x, alias_y, sub_y, sb_y, "orig")
    v2 = call_once(alias_y, sub_y, sb_y, alias_x, sub_x, sb_x, "swap")

    avg_x = {
        k: round(0.5 * (float(v1["scores"]["candidate_a"][k]) + float(v2["scores"]["candidate_b"][k])), 2)
        for k in v1["scores"]["candidate_a"]
    }
    avg_y = {
        k: round(0.5 * (float(v1["scores"]["candidate_b"][k]) + float(v2["scores"]["candidate_a"][k])), 2)
        for k in v1["scores"]["candidate_b"]
    }

    flags_x = [
        f for f in (v1.get("instant_death_flags", []) + v2.get("instant_death_flags", []))
        if f.get("candidate_id") == label_x
    ]
    flags_y = [
        f for f in (v1.get("instant_death_flags", []) + v2.get("instant_death_flags", []))
        if f.get("candidate_id") == label_y
    ]

    return {
        "problem_id": problem["id"],
        "pair": f"{label_x}_vs_{label_y}",
        "avg_scores": {label_x: avg_x, label_y: avg_y},
        "instant_death_flags": {label_x: flags_x, label_y: flags_y},
        "swap_consistent": (v1.get("winner_id") == v2.get("winner_id")),
        "raw_orig": v1,
        "raw_swap": v2,
    }

def main() -> None:
    parser = argparse.ArgumentParser(description="Run 3-arm holdout ablation & promotion gates.")
    parser.add_argument("--seat", required=True, help="Seat ID (e.g., seat_03)")
    parser.add_argument("--dry-run", action="store_true", help="Test ablation workflow with mock client")
    parser.add_argument("--force-promote", action="store_true", help="Promote even in dry-run (testing only)")
    parser.add_argument("--repo-root", type=Path, default=REPO_ROOT_DEFAULT)
    args = parser.parse_args()

    repo_root = args.repo_root.resolve()
    seat_id = args.seat

    cfg = load_yaml(repo_root / "config" / "tournament_config.yaml")
    registry = load_yaml(repo_root / "config" / "niches_registry.yaml")
    seat = find_seat_spec(registry, seat_id)
    rubric = load_yaml(repo_root / "judge" / "scoring_rubric.yaml")
    judge_prompt = (repo_root / "judge" / "judge_prompt.md").read_text(encoding="utf-8")
    benchmarks = load_yaml(repo_root / "benchmarks" / f"{seat_id}_benchmarks.yaml")
    holdout_problems = [p for p in benchmarks.get("problems", []) if p.get("split") == "holdout"]
    if not holdout_problems:
        raise SystemExit(f"[ERROR] No holdout problems found for {seat_id}.")

    cand_pb_path = repo_root / "champions" / seat_id / "playbook_candidate.md"
    if not cand_pb_path.exists():
        raise SystemExit(
            f"[ERROR] Missing {cand_pb_path}. Run `python tournament/runner.py --seat {seat_id}` first."
        )

    # Step 1: Data hygiene verification
    clean, leaks = verify_no_holdout_leakage(repo_root, seat_id, [p["id"] for p in holdout_problems])
    if not clean:
        raise SystemExit(f"[HALT] Holdout leakage detected:\n  " + "\n  ".join(leaks))

    if args.dry_run:
        client: BaseLLMClient = AblationDryRunClient()
        judge_client: BaseLLMClient = client
    else:
        try:
            client = build_role_client("default")
            judge_client = build_role_client("judge")
        except ValueError as exc:
            raise SystemExit(f"[ERROR] {exc}") from exc

    submission_schema = json.loads(
        (repo_root / "schemas" / "agent_submission.schema.json").read_text(encoding="utf-8")
    )
    verdict_schema = json.loads(
        (repo_root / "schemas" / "judge_verdict.schema.json").read_text(encoding="utf-8")
    )

    arm_a_sys, arm_b_sys, arm_c_sys, playbook_tokens = build_arm_prompts(repo_root, seat, cand_pb_path)
    timeout = int(cfg["judge"]["sandbox"]["timeout_seconds"])
    max_sub_tok = int(cfg["runtime"]["token_limits"]["max_submission_tokens"])
    max_judge_tok = int(cfg["runtime"]["token_limits"]["max_judge_tokens"])

    c_vs_a_records: List[Dict[str, Any]] = []
    c_vs_b_records: List[Dict[str, Any]] = []
    sb_pass_a: List[bool] = []
    sb_pass_c: List[bool] = []

    print(f"=== Running 3-Arm Holdout Ablation for {seat_id} ({len(holdout_problems)} holdout problems) ===")

    for prob in holdout_problems:
        req_keys = [k["name"] for k in prob.get("required_output_keys", [])]
        assertions = prob.get("ground_truth", {}).get("sandbox_assertions")
        arm_outputs: Dict[str, Tuple[Dict[str, Any], Dict[str, Any]]] = {}

        for arm_lbl, sys_prompt in (("ARM_A", arm_a_sys), ("ARM_B", arm_b_sys), ("ARM_C", arm_c_sys)):
            meta = {
                "candidate_id": f"{seat_id}_{arm_lbl}",
                "seat_id": seat_id,
                "match_id": f"ablation_{prob['id']}",
                "problem_id": prob["id"],
                "turn_type": "initial",
                "required_output_keys": req_keys,
            }
            user_prompt = f"META_JSON:{json.dumps(meta)}\nEND_META_JSON\n\n### Problem ({prob['id']})\n{prob['prompt']}"
            if hasattr(client, "complete_json"):
                sub, _ = client.complete_json(
                    sys_prompt, user_prompt, schema=submission_schema, max_tokens=max_sub_tok, temperature=0.1
                )
            else:
                resp = client.complete(sys_prompt, user_prompt, max_tokens=max_sub_tok, temperature=0.1)
                sub = extract_json_object(resp.text)
            sb = verify_code(sub.get("python_verification_code", ""), assertions, timeout)
            arm_outputs[arm_lbl] = (sub, sb)

        sb_pass_a.append(bool(arm_outputs["ARM_A"][1]["bounds_check_passed"]))
        sb_pass_c.append(bool(arm_outputs["ARM_C"][1]["bounds_check_passed"]))

        rec_ca = run_blind_swapped_judge(
            judge_client, judge_prompt, rubric, seat_id, prob,
            "ARM_C", arm_outputs["ARM_C"][0], arm_outputs["ARM_C"][1],
            "ARM_A", arm_outputs["ARM_A"][0], arm_outputs["ARM_A"][1],
            max_judge_tok, verdict_schema=verdict_schema,
        )
        rec_cb = run_blind_swapped_judge(
            judge_client, judge_prompt, rubric, seat_id, prob,
            "ARM_C", arm_outputs["ARM_C"][0], arm_outputs["ARM_C"][1],
            "ARM_B", arm_outputs["ARM_B"][0], arm_outputs["ARM_B"][1],
            max_judge_tok, verdict_schema=verdict_schema,
        )
        c_vs_a_records.append(rec_ca)
        c_vs_b_records.append(rec_cb)
        print(
            f"  [{prob['id']}] C vs A: {rec_ca['avg_scores']['ARM_C']['weighted_total']:.1f} vs "
            f"{rec_ca['avg_scores']['ARM_A']['weighted_total']:.1f} | "
            f"C vs B: {rec_cb['avg_scores']['ARM_C']['weighted_total']:.1f} vs "
            f"{rec_cb['avg_scores']['ARM_B']['weighted_total']:.1f}"
        )

    # Aggregate metrics across holdout suite
    mean_c_in_ca = sum(r["avg_scores"]["ARM_C"]["weighted_total"] for r in c_vs_a_records) / len(c_vs_a_records)
    mean_a = sum(r["avg_scores"]["ARM_A"]["weighted_total"] for r in c_vs_a_records) / len(c_vs_a_records)
    mean_c_in_cb = sum(r["avg_scores"]["ARM_C"]["weighted_total"] for r in c_vs_b_records) / len(c_vs_b_records)
    mean_b = sum(r["avg_scores"]["ARM_B"]["weighted_total"] for r in c_vs_b_records) / len(c_vs_b_records)

    lift_vs_a = round(mean_c_in_ca - mean_a, 2)
    lift_vs_b = round(mean_c_in_cb - mean_b, 2)
    pass_rate_a = sum(sb_pass_a) / len(sb_pass_a)
    pass_rate_c = sum(sb_pass_c) / len(sb_pass_c)
    c_instant_deaths = sum(len(r["instant_death_flags"]["ARM_C"]) for r in c_vs_a_records + c_vs_b_records)
    mean_epistemic_c = round(
        sum(
            0.5 * (
                ra["avg_scores"]["ARM_C"]["epistemic_honesty_and_bounds"]
                + rb["avg_scores"]["ARM_C"]["epistemic_honesty_and_bounds"]
            )
            for ra, rb in zip(c_vs_a_records, c_vs_b_records)
        )
        / len(holdout_problems),
        2,
    )
    max_pb_tokens = int(cfg["distillation"]["max_playbook_tokens"])

    # In dry-run, mock outputs deliberately don't compute true physics numbers, so note sandbox gate
    gates = {
        "lift_vs_arm_a_ge_10": lift_vs_a >= 10.0,
        "lift_vs_arm_b_ge_5": lift_vs_b >= 5.0,
        "sandbox_pass_ge_a_and_80pct": (pass_rate_c >= pass_rate_a and pass_rate_c >= 0.80),
        "zero_instant_death_on_c": c_instant_deaths == 0,
        "playbook_tokens_le_10000": playbook_tokens <= max_pb_tokens,
        "epistemic_honesty_ge_11": mean_epistemic_c >= 11.0,
    }
    all_passed = all(gates.values())

    report = {
        "timestamp_utc": utc_now_iso(),
        "seat_id": seat_id,
        "dry_run": args.dry_run,
        "holdout_hygiene_verified": True,
        "holdout_problem_ids": [p["id"] for p in holdout_problems],
        "summary_metrics": {
            "mean_lift_vs_arm_a": lift_vs_a,
            "mean_lift_vs_arm_b": lift_vs_b,
            "sandbox_pass_rate_arm_a": round(pass_rate_a, 3),
            "sandbox_pass_rate_arm_c": round(pass_rate_c, 3),
            "arm_c_instant_death_flags": c_instant_deaths,
            "playbook_tokens": playbook_tokens,
            "mean_epistemic_honesty_arm_c": mean_epistemic_c,
        },
        "promotion_gates": gates,
        "all_gates_passed": all_passed,
        "c_vs_a": c_vs_a_records,
        "c_vs_b": c_vs_b_records,
    }

    out_dir = repo_root / "state" / "match_logs" / seat_id / "ablation_eval"
    atomic_write_json(out_dir / "ablation_report.json", report)
    atomic_write_json(repo_root / "champions" / seat_id / "ablation_report.json", report)

    print("\n=== Promotion Gate Audit ===")
    for g_name, ok in gates.items():
        print(f"  [{'PASS' if ok else 'FAIL'}] {g_name}")

    if all_passed or (args.dry_run and args.force_promote):
        dst_pb = repo_root / "champions" / seat_id / "playbook.md"
        dst_pb.write_text(cand_pb_path.read_text(encoding="utf-8"), encoding="utf-8")
        lib_path = repo_root / "champions" / seat_id / "library_index.json"
        if lib_path.exists():
            lib_data = json.loads(lib_path.read_text(encoding="utf-8"))
            lib_data["status"] = "active_council_champion"
            lib_data["promoted_utc"] = utc_now_iso()
            atomic_write_json(lib_path, lib_data)
        print(f"\n[PROMOTED] {seat_id} champion is now LIVE at: {dst_pb}")
    else:
        print(
            f"\n[HELD] {seat_id} did not pass all promotion gates. "
            f"Inspect {out_dir / 'ablation_report.json'} before promoting."
        )

if __name__ == "__main__":
    main()
