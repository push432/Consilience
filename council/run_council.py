"""
3-Phase Expert Council Execution Engine.

Convenes all 11 promoted domain champions (defined in `council/expert_council.yaml`)
to analyze, stress-test, and solve real scientific research projects:
  - Phase 1: Blind Independent Lens Translation (each expert submits regime map,
    hard constraints, dominant bottleneck, actionable solutions, and sandbox-checked Python)
  - Phase 2: Structured Constraint Collision (canonical cross-seat adversarial audits
    tagging proposals as [SURVIVES], [CONSTRAINED], or [VETOED])
  - Phase 3: Lead Orchestrator Synthesis (compiles the final 7-section PI Research
    Dossier obeying the strict Constraint Priority Hierarchy)

Usage:
  # Dry-run test across all 11 seats at $0 API cost:
  python council/run_council.py --squad full_council --allow-candidate --dry-run \
    --problem "Design a fuel-driven, micron-scale synthetic compartment that maintains stable sub-compartmentalized condensates for 12 hours in physiological buffer."

  # Live run with a project brief Markdown file:
  export LLM_BASE_URL="https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
  export LLM_API_KEY="your_key"
  export LLM_MODEL="gemini-4-hydrogen"
  python council/run_council.py --squad full_council --brief my_project_brief.md
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

REPO_ROOT_DEFAULT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT_DEFAULT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT_DEFAULT))

from agents.matrix_generator import find_seat_spec, load_project_context  # noqa: E402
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

class CouncilDryRunClient(BaseLLMClient):
    """Zero-cost mock client for verifying the full 11-seat Council pipeline locally."""

    def __init__(self) -> None:
        super().__init__(0.0, 0.0)

    def complete(
        self,
        system_prompt: str,
        user_prompt: str,
        max_tokens: int = 3500,
        temperature: float = 0.2,
    ) -> LLMResponse:
        if "PHASE_TAG:PHASE_1" in user_prompt:
            meta = json.loads(user_prompt.split("COUNCIL_META:")[1].split("\nEND_COUNCIL_META")[0])
            sid = meta["seat_id"]
            payload = {
                "seat_id": sid,
                "seat_title": meta["seat_title"],
                "dimensionless_regime_map": [
                    {
                        "group": f"Pi_{sid}",
                        "value_or_range": "O(1)",
                        "implication": f"Active crossover regime analyzed by {sid}.",
                    }
                ],
                "hard_physical_constraints": [
                    f"[{sid}] Conservation, thermal energy (k_B T = 4.114 pN*nm), and regime bounds enforced."
                ],
                "dominant_bottleneck": f"Primary domain bottleneck identified by {sid}.",
                "proposed_mechanism_and_solutions": [
                    f"Actionable design/experimental recommendation from {sid} with explicit operating window."
                ],
                "python_verification_code": (
                    "import math\n"
                    "kBT_J = 4.114e-21\n"
                    "scale_ratio = 2.0 * math.pi / 6.283185\n"
                    "assert 0.99 <= scale_ratio <= 1.01\n"
                    "print('Verified kBT_J =', kBT_J)"
                ),
                "cross_seat_dependency_requests": [
                    {"target_seat_id": "seat_11", "request": "Confirm experimental observability and control assay."}
                ],
            }
        elif "PHASE_TAG:PHASE_2" in user_prompt:
            meta = json.loads(user_prompt.split("COUNCIL_META:")[1].split("\nEND_COUNCIL_META")[0])
            payload = {
                "collision_id": meta["collision_id"],
                "auditor_seat_id": meta["auditor_seat_id"],
                "target_seat_ids": meta["target_seat_ids"],
                "verdicts": [
                    {
                        "target_seat_id": t,
                        "claim_audited": f"Primary proposal from {t}",
                        "tag": "CONSTRAINED",
                        "quantitative_justification": f"{meta['auditor_seat_id']} narrowed feasible operating window for {t}.",
                        "required_design_adjustment": f"Add orthogonal guard/control specified by {meta['auditor_seat_id']}.",
                    }
                    for t in meta["target_seat_ids"]
                ],
            }
        else:
            meta = json.loads(user_prompt.split("COUNCIL_META:")[1].split("\nEND_COUNCIL_META")[0])
            seats_str = ", ".join(meta["active_seats"])
            dossier = f"""# Council of Experts — PI Research Dossier (Dry-Run)
**Session:** {meta['session_id']} | **Active Seats:** {seats_str}

## 1. Executive Verdict & Feasibility Status
**CONDITIONALLY FEASIBLE (Dry-Run Verification).** All {len(meta['active_seats'])} seats completed blind Lens Translation, sandbox verification, and structured Constraint Collision cleanly.

## 2. Unified Dimensionless Regime Table
| Group | Seat | Value/Range | Physical Meaning | Status |
| :--- | :--- | :--- | :--- | :--- |
| `Pi_example` | `seat_03` | `O(1)` | Representative crossover check | Boundary |

## 3. Surviving System Architecture (Constraint-Checked)
Integrated recommendations from {seats_str} passed Phase 2 audits with narrowed buffer, scaling, and metrology operating windows.

## 4. Resolved vs. Unresolved Constraint Collisions (Pareto Trade-Offs)
- **Resolved Vetoes:** None in dry-run; all Phase 2 `[CONSTRAINED]` items incorporated.
- **Unresolved Trade-Offs for PI Decision:** Run live API call to populate quantitative Pareto options.

## 5. Computational Validation Plan (Pre-Bench De-Risking)
Execute analytical scaling (`seat_09`) and converged multiscale simulation (`seat_08`) prior to benchtop synthesis.

## 6. Wet-Lab Execution & Falsifying Controls Plan
Execute synthesis/encapsulation (`seat_05`, `seat_06`, `seat_10`) paired with orthogonal label-free controls (`seat_11`).

## 7. Open Parameter Ledger
- All mock parameters placeholder-only; re-run without `--dry-run` for live research synthesis.
"""
            payload = {
                "feasibility_status": "CONDITIONALLY_FEASIBLE",
                "dominant_bottleneck": "Dry-run placeholder bottleneck",
                "dossier_markdown": dossier,
            }

        txt = json.dumps(payload, indent=2)
        return LLMResponse(txt, estimate_tokens(system_prompt + user_prompt), estimate_tokens(txt))

def load_seat_playbook(
    repo_root: Path,
    member: Dict[str, Any],
    allow_candidate: bool,
    seat_spec: Dict[str, Any],
) -> Tuple[str, str]:
    """
    Loads the promoted `playbook.md` for a seat.
    If `--allow-candidate` is set, falls back cleanly to `playbook_candidate.md`
    or a registry-derived summary so partial councils can still be tested.
    """
    promoted = repo_root / member["playbook_path"]
    if promoted.exists():
        return promoted.read_text(encoding="utf-8"), str(promoted.relative_to(repo_root))

    if allow_candidate:
        cand = repo_root / member["candidate_fallback_path"]
        if cand.exists():
            return cand.read_text(encoding="utf-8"), f"{cand.relative_to(repo_root)} (unpromoted candidate)"
        fallback_md = (
            f"# Provisional Registry Playbook — {seat_spec['id']}: {seat_spec['name']}\n"
            f"- Core Question: {seat_spec['core_question']}\n"
            f"- Frameworks: {'; '.join(seat_spec.get('governing_frameworks', []))}\n"
            f"- Dimensionless Numbers: {'; '.join(seat_spec.get('key_dimensionless_numbers', []))}\n"
            f"- Signature Failure Modes: {'; '.join(seat_spec.get('signature_failure_modes', []))}\n"
            f"- Handoffs: {'; '.join(seat_spec.get('handoff_boundaries', []))}\n"
        )
        return fallback_md, "niches_registry_fallback (not yet tournament-trained)"

    raise FileNotFoundError(
        f"Missing promoted champion playbook: {promoted}. "
        f"Run tournament + `validation/run_ablation.py --seat {member['seat_id']}`, "
        f"or pass `--allow-candidate` to run with provisional playbooks."
    )

def build_phase1_system_prompt(
    project_context: str,
    seat_spec: Dict[str, Any],
    playbook_text: str,
) -> str:
    return (
        f"# Council of Experts — Phase 1 Independent Lens Translation\n\n"
        f"You hold **{seat_spec['id']} ({seat_spec['name']})** on the 11-Seat Scientific Council.\n"
        f"Analyze the PI's research problem strictly through your domain's first-principles laws.\n"
        f"You CANNOT see other seats' answers yet. Give concrete, quantitative inputs, bottlenecks, "
        f"actionable design/experimental suggestions, and executable Python verification code.\n\n"
        f"## Global Scientific Constitution\n{project_context}\n\n"
        f"## Your Distilled Champion Playbook\n{playbook_text}\n\n"
        f"## Required JSON Output Format (ONLY valid JSON, max ~1200 tokens)\n"
        f"{{\n"
        f'  "seat_id": "{seat_spec["id"]}",\n'
        f'  "seat_title": "{seat_spec["name"]}",\n'
        f'  "dimensionless_regime_map": [{{"group": "...", "value_or_range": "...", "implication": "..."}}],\n'
        f'  "hard_physical_constraints": ["..."],\n'
        f'  "dominant_bottleneck": "...",\n'
        f'  "proposed_mechanism_and_solutions": ["..."],\n'
        f'  "python_verification_code": "self-contained python script with asserts (or empty string if purely qualitative)",\n'
        f'  "cross_seat_dependency_requests": [{{"target_seat_id": "seat_XX", "request": "..."}}]\n'
        f"}}"
    )

def build_phase2_system_prompt(
    project_context: str,
    seat_spec: Dict[str, Any],
    playbook_text: str,
) -> str:
    return (
        f"# Council of Experts — Phase 2 Structured Constraint Collision\n\n"
        f"You hold **{seat_spec['id']} ({seat_spec['name']})** acting as an adversarial scientific auditor.\n"
        f"Audit the target seats' Phase 1 proposals rigorously using your domain's physical laws.\n"
        f"Classify every key claim as `SURVIVES`, `CONSTRAINED` (give exact narrowed parameter window), "
        f"or `VETOED` (give quantitative physical proof of failure + minimal viable fix).\n\n"
        f"## Global Scientific Constitution\n{project_context}\n\n"
        f"## Your Distilled Champion Playbook\n{playbook_text}\n\n"
        f"## Required JSON Output Format (ONLY valid JSON, max ~900 tokens)\n"
        f"{{\n"
        f'  "collision_id": "...",\n'
        f'  "auditor_seat_id": "{seat_spec["id"]}",\n'
        f'  "target_seat_ids": ["seat_XX"],\n'
        f'  "verdicts": [\n'
        f'    {{\n'
        f'      "target_seat_id": "seat_XX",\n'
        f'      "claim_audited": "...",\n'
        f'      "tag": "SURVIVES | CONSTRAINED | VETOED",\n'
        f'      "quantitative_justification": "...",\n'
        f'      "required_design_adjustment": "..."\n'
        f'    }}\n'
        f'  ]\n'
        f"}}"
    )

def build_phase3_system_prompt(orchestrator_prompt: str, project_context: str) -> str:
    return (
        f"{orchestrator_prompt}\n\n"
        f"## Global Scientific Constitution\n{project_context}\n\n"
        f"## Required JSON Output Envelope (ONLY valid JSON)\n"
        f"Put your complete 7-section Markdown PI Research Dossier inside `dossier_markdown`:\n"
        f"{{\n"
        f'  "feasibility_status": "FEASIBLE | CONDITIONALLY_FEASIBLE | INFEASIBLE_AS_STATED",\n'
        f'  "dominant_bottleneck": "single sentence naming the governing physical bottleneck",\n'
        f'  "dossier_markdown": "# Council of Experts — PI Research Dossier\\n..."\n'
        f"}}"
    )

def format_individual_briefs_markdown(
    phase1_briefs: Dict[str, Dict[str, Any]],
    phase1_sandboxes: Dict[str, Dict[str, Any]],
    phase2_collisions: List[Dict[str, Any]],
) -> str:
    """Renders a readable appendix containing every expert's raw inputs, suggestions, and critiques."""
    lines = ["# Appendix: Individual Expert Inputs & Constraint Collisions\n"]
    lines.append("## Phase 1 — Independent Domain Briefs\n")
    for sid, brief in phase1_briefs.items():
        lines.append(f"### {sid}: {brief.get('seat_title', '')}")
        lines.append(f"- **Dominant Bottleneck:** {brief.get('dominant_bottleneck', '')}")
        lines.append("- **Hard Physical Constraints:**")
        for c in brief.get("hard_physical_constraints", []):
            lines.append(f"  - {c}")
        lines.append("- **Proposed Mechanisms & Solutions:**")
        for s in brief.get("proposed_mechanism_and_solutions", []):
            lines.append(f"  - {s}")
        sb = phase1_sandboxes.get(sid)
        if sb and sb.get("executed"):
            lines.append(
                f"- **Sandbox Check:** exit_code={sb['exit_code']}, "
                f"dim_pass={sb['dimensional_check_passed']} | `{sb['stdout_summary'][:240]}`"
            )
        lines.append("")

    lines.append("## Phase 2 — Structured Constraint Collisions\n")
    for col in phase2_collisions:
        lines.append(f"### {col.get('collision_id')} (Auditor: `{col.get('auditor_seat_id')}`)")
        for v in col.get("verdicts", []):
            lines.append(
                f"- **[{v.get('tag')}] `{v.get('target_seat_id')}` — {v.get('claim_audited')}**\n"
                f"  - *Justification:* {v.get('quantitative_justification')}\n"
                f"  - *Adjustment:* {v.get('required_design_adjustment')}"
            )
        lines.append("")
    return "\n".join(lines)

def main() -> None:
    parser = argparse.ArgumentParser(description="Convene the 11-Seat Council of Experts on a scientific project.")
    parser.add_argument("--squad", default="full_council", help="Squad preset from council/expert_council.yaml")
    parser.add_argument("--seats", nargs="+", help="Explicit seat IDs overriding --squad (e.g., seat_01 seat_03 seat_11)")
    parser.add_argument("--brief", type=Path, help="Path to a Markdown project brief file")
    parser.add_argument("--problem", type=str, help="Inline problem statement (alternative to --brief)")
    parser.add_argument("--allow-candidate", action="store_true", help="Allow unpromoted/fallback playbooks")
    parser.add_argument("--dry-run", action="store_true", help="Run full 3-phase Council locally at $0 API cost")
    parser.add_argument("--repo-root", type=Path, default=REPO_ROOT_DEFAULT)
    args = parser.parse_args()

    repo_root = args.repo_root.resolve()
    council_cfg = load_yaml(repo_root / "council" / "expert_council.yaml")
    registry = load_yaml(repo_root / "config" / "niches_registry.yaml")
    t_cfg = load_yaml(repo_root / "config" / "tournament_config.yaml")
    project_context = load_project_context(repo_root)
    orchestrator_prompt = (repo_root / council_cfg["orchestrator_prompt_path"]).read_text(encoding="utf-8")

    # Resolve project brief text
    if args.brief:
        problem_text = args.brief.read_text(encoding="utf-8").strip()
    elif args.problem:
        problem_text = args.problem.strip()
    else:
        raise SystemExit("[ERROR] Provide either `--brief path/to/brief.md` or `--problem \"...\"`.")

    # Resolve active seats
    if args.seats:
        active_seat_ids = list(dict.fromkeys(args.seats))
    else:
        squad_def = council_cfg.get("squads", {}).get(args.squad)
        if not squad_def:
            valid = ", ".join(council_cfg.get("squads", {}).keys())
            raise SystemExit(f"[ERROR] Unknown squad '{args.squad}'. Valid squads: {valid}")
        active_seat_ids = list(squad_def["seats"])

    members_by_id = {m["seat_id"]: m for m in council_cfg["members"]}
    loaded_playbooks: Dict[str, str] = {}
    seat_specs: Dict[str, Dict[str, Any]] = {}
    playbook_sources: Dict[str, str] = {}

    print(f"=== Convening Council ({len(active_seat_ids)} seats) ===")
    for sid in active_seat_ids:
        spec = find_seat_spec(registry, sid)
        pb_text, pb_src = load_seat_playbook(repo_root, members_by_id[sid], args.allow_candidate, spec)
        seat_specs[sid] = spec
        loaded_playbooks[sid] = pb_text
        playbook_sources[sid] = pb_src
        print(f"  [SEATED] {sid} ({spec['name']}) <- {pb_src}")

    if args.dry_run:
        client: BaseLLMClient = CouncilDryRunClient()
    else:
        try:
            client = build_role_client("default")
        except ValueError as exc:
            raise SystemExit(f"[ERROR] {exc}") from exc

    session_id = f"session_{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}"
    session_dir = repo_root / council_cfg["sessions_output_dir"] / session_id
    session_dir.mkdir(parents=True, exist_ok=True)
    sandbox_timeout = int(t_cfg["judge"]["sandbox"]["timeout_seconds"])

    total_in_tok, total_out_tok = 0, 0

    # =========================================================================
    # PHASE 1: Blind Independent Lens Translation + Sandbox Verification
    # =========================================================================
    print("\n--- Phase 1: Blind Independent Lens Translation ---")
    phase1_briefs: Dict[str, Dict[str, Any]] = {}
    phase1_sandboxes: Dict[str, Dict[str, Any]] = {}

    for sid in active_seat_ids:
        sys_p = build_phase1_system_prompt(project_context, seat_specs[sid], loaded_playbooks[sid])
        meta = {"seat_id": sid, "seat_title": seat_specs[sid]["name"]}
        user_p = (
            f"PHASE_TAG:PHASE_1\n"
            f"COUNCIL_META:{json.dumps(meta)}\nEND_COUNCIL_META\n\n"
            f"## PI Scientific Project Brief\n{problem_text}"
        )
        if hasattr(client, "complete_json"):
            brief, resp = client.complete_json(sys_p, user_p, max_tokens=2200, temperature=0.2)
        else:
            resp = client.complete(sys_p, user_p, max_tokens=2200, temperature=0.2)
            brief = extract_json_object(resp.text)
        total_in_tok += resp.input_tokens
        total_out_tok += resp.output_tokens
        phase1_briefs[sid] = brief

        code = brief.get("python_verification_code", "")
        if code and code.strip():
            sb_res = verify_code(code, benchmark_assertions=None, timeout_seconds=sandbox_timeout)
        else:
            sb_res = {
                "executed": False,
                "exit_code": 0,
                "dimensional_check_passed": False,
                "bounds_check_passed": True,
                "stdout_summary": "No verification code submitted.",
            }
        phase1_sandboxes[sid] = sb_res
        print(f"  [P1 DONE] {sid} | sandbox_exec={sb_res['executed']} exit={sb_res['exit_code']}")

    # =========================================================================
    # PHASE 2: Structured Constraint Collision
    # =========================================================================
    print("\n--- Phase 2: Structured Constraint Collision ---")
    phase2_collisions: List[Dict[str, Any]] = []
    active_set = set(active_seat_ids)

    for axis in council_cfg.get("collision_axes", []):
        auditors = [a for a in axis["auditors"] if a in active_set]
        targets = [t for t in axis["targets"] if t in active_set]
        if not auditors or not targets:
            continue

        target_bundle = {
            t: {"phase1_brief": phase1_briefs[t], "sandbox": phase1_sandboxes[t]}
            for t in targets
        }

        for auditor_id in auditors:
            sys_p = build_phase2_system_prompt(project_context, seat_specs[auditor_id], loaded_playbooks[auditor_id])
            meta = {
                "collision_id": axis["id"],
                "auditor_seat_id": auditor_id,
                "target_seat_ids": targets,
            }
            user_p = (
                f"PHASE_TAG:PHASE_2\n"
                f"COUNCIL_META:{json.dumps(meta)}\nEND_COUNCIL_META\n\n"
                f"## PI Scientific Project Brief\n{problem_text}\n\n"
                f"## Mandatory Collision Question\n{axis['question']}\n\n"
                f"## Your Own Phase 1 Brief\n{json.dumps(phase1_briefs[auditor_id], indent=2)}\n\n"
                f"## Target Seats' Phase 1 Briefs & Sandbox Traces\n{json.dumps(target_bundle, indent=2)}"
            )
            if hasattr(client, "complete_json"):
                col_out, resp = client.complete_json(sys_p, user_p, max_tokens=1500, temperature=0.1)
            else:
                resp = client.complete(sys_p, user_p, max_tokens=1500, temperature=0.1)
                col_out = extract_json_object(resp.text)
            total_in_tok += resp.input_tokens
            total_out_tok += resp.output_tokens
            phase2_collisions.append(col_out)
            tags = [v.get("tag", "?") for v in col_out.get("verdicts", [])]
            print(f"  [P2 DONE] {axis['id']} | {auditor_id} -> {targets} | verdicts={tags}")

    # =========================================================================
    # PHASE 3: Lead Orchestrator Synthesis
    # =========================================================================
    print("\n--- Phase 3: Lead Orchestrator Synthesis ---")
    orch_sys = build_phase3_system_prompt(orchestrator_prompt, project_context)
    orch_meta = {"session_id": session_id, "active_seats": active_seat_ids}
    orch_user = (
        f"PHASE_TAG:PHASE_3\n"
        f"COUNCIL_META:{json.dumps(orch_meta)}\nEND_COUNCIL_META\n\n"
        f"## PI Scientific Project Brief\n{problem_text}\n\n"
        f"## Phase 1 Domain Briefs\n{json.dumps(phase1_briefs, indent=2)}\n\n"
        f"## Phase 1 Sandbox Results\n{json.dumps(phase1_sandboxes, indent=2)}\n\n"
        f"## Phase 2 Structured Constraint Collisions\n{json.dumps(phase2_collisions, indent=2)}"
    )
    if hasattr(client, "complete_json"):
        synthesis, resp = client.complete_json(orch_sys, orch_user, max_tokens=4500, temperature=0.15)
    else:
        resp = client.complete(orch_sys, orch_user, max_tokens=4500, temperature=0.15)
        synthesis = extract_json_object(resp.text)
    total_in_tok += resp.input_tokens
    total_out_tok += resp.output_tokens

    # Persist all session artifacts cleanly
    dossier_md = synthesis.get("dossier_markdown", "")
    appendix_md = format_individual_briefs_markdown(phase1_briefs, phase1_sandboxes, phase2_collisions)
    full_dossier_path = session_dir / "council_dossier.md"
    full_dossier_path.write_text(f"{dossier_md}\n\n---\n\n{appendix_md}", encoding="utf-8")

    session_record = {
        "session_id": session_id,
        "timestamp_utc": utc_now_iso(),
        "dry_run": args.dry_run,
        "active_seats": active_seat_ids,
        "playbook_sources": playbook_sources,
        "feasibility_status": synthesis.get("feasibility_status"),
        "dominant_bottleneck": synthesis.get("dominant_bottleneck"),
        "token_usage": {
            "total_input_tokens": total_in_tok,
            "total_output_tokens": total_out_tok,
            "estimated_usd": round(client.estimate_cost_usd(total_in_tok, total_out_tok), 4),
        },
        "problem_brief": problem_text,
        "phase1_briefs": phase1_briefs,
        "phase1_sandboxes": phase1_sandboxes,
        "phase2_collisions": phase2_collisions,
    }
    atomic_write_json(session_dir / "session_record.json", session_record)

    print(f"\n[COMPLETE] Feasibility: {synthesis.get('feasibility_status')}")
    print(f"[DOSSIER]  Saved full Research Dossier + all expert inputs to: {full_dossier_path}")
    print(f"[COST]     In={total_in_tok:,} tok | Out={total_out_tok:,} tok | Est=${session_record['token_usage']['estimated_usd']:.4f}")

if __name__ == "__main__":
    main()
