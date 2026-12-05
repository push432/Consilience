---
name: run-council-tournaments
description: Audits the Council of Experts repository, runs zero-cost dry-run verification across all 11 seats, executes the grounded pilot and full tournaments with holdout ablation promotion, and delivers final champion playbooks without over-engineering. Use when setting up, verifying, or running the Council of Experts tournaments. Do not use for implementing post-v1 roadmap features (see docs/FUTURE_ROADMAP_AND_OPTIMIZATION.md).
---

# Run Council of Experts Tournaments (v1 Delivery Runbook)

Execute these 6 phases strictly in order. Do not refactor unrelated code or add post-v1 features.

## Phase 1 — Repository & Integrity Preflight
1. Verify repository structure contains:
   - `config/{project_context.md,scientific_integrity_constitution.md,niches_registry.yaml,tournament_config.yaml}`
   - `schemas/{agent_submission,judge_verdict,checkpoint}.schema.json`
   - `judge/{__init__.py,judge_prompt.md,scoring_rubric.yaml,verifier_sandbox.py}`
   - `agents/{__init__.py,subagent_base_template.md,matrix_generator.py}` and `agents/seats/seat_01..11/orthogonal_matrix.yaml`
   - `benchmarks/seat_01..11_benchmarks.yaml`
   - `tournament/{__init__.py,match_protocol.md,distiller_prompt.md,sanity_check.md,llm_client.py,runner.py}`
   - `validation/{ablation_eval.md,run_ablation.py}`
   - `council/{council_protocol.md,orchestrator_prompt.md,expert_council.yaml,project_brief_template.md,run_council.py}`
2. Create a Python virtual environment (if none exists) and run `pip install -r requirements.txt`.
3. Verify `judge/verifier_sandbox.py` preserves Windows runtime env vars (`SYSTEMROOT`, `WINDIR`, `TEMP`, `TMP`, `PATHEXT`) when `os.name == "nt"`.
4. Verify `agents/matrix_generator.py`, `tournament/runner.py`, `validation/run_ablation.py`, and `council/run_council.py` load BOTH `config/project_context.md` AND `config/scientific_integrity_constitution.md`, and wire `tournament/llm_client.py` (`build_role_client` + `complete_json` against `schemas/*.schema.json`) for live API runs.

## Phase 2 — Zero-Cost Full-Stack Smoke Test (`$0` API Spend)
Run all commands below and confirm exit code `0` with zero tracebacks:
```bash
for s in seat_01 seat_02 seat_03 seat_04 seat_05 seat_06 seat_07 seat_08 seat_09 seat_10 seat_11; do
  python agents/matrix_generator.py --seat "$s" --bracket-size 8
  python tournament/runner.py --seat "$s" --dry-run
done
python validation/run_ablation.py --seat seat_03 --dry-run
python council/run_council.py --squad full_council --allow-candidate --dry-run \
  --problem "Design a fuel-driven, micron-scale synthetic compartment sustaining stable condensates for 12 h."
```

*(On Windows PowerShell, use a `foreach ($s in ...)` loop.)*
Clean dry-run artifacts from `state/` and `champions/` once verified so dry-run mock playbooks are never mistaken for live champions.

## Phase 3 — Live Spend Approval Gate (HALT & CONFIRM)

Before any paid API call:

1. Check that `LLM_BASE_URL`, `LLM_API_KEY`, and `LLM_MODEL` are set (and report whether `JUDGE_LLM_MODEL` / `DISTILLER_LLM_MODEL` are configured).
2. Report the active `bracket_size`, `swiss_rounds`, and `budget_caps` from `config/tournament_config.yaml`.
3. **HALT and ask the user to confirm:** *"Dry-run passed across all 11 seats. Proceed with live pilot tournament on `seat_03` (`bracket_size: 8`)?"*

## Phase 4 — Live Pilot (`seat_03`, `bracket_size: 8`)

1. Run `python agents/matrix_generator.py --seat seat_03 --bracket-size 8`.
2. Run `python tournament/runner.py --seat seat_03`. If paused on budget or sanity flag, stop and present `state/seat_03_checkpoint.json` to the user.
3. Once completed, run `python validation/run_ablation.py --seat seat_03`.
4. **HALT and present results to the user:**
  - Mean rubric lift vs. Arm A and Arm B,
  - Sandbox pass rate & zero instant-death check,
  - Token count of `champions/seat_03/playbook.md` (or `playbook_candidate.md` if held).
  - Ask the user whether to proceed to all remaining seats at `bracket_size: 8`, `16`, or `64`.

## Phase 5 — Full 11-Seat Tournament Execution

For each remaining seat `seat_01..seat_11` (skipping already-promoted seats):

1. Generate roster at the user-approved `bracket_size` (`python agents/matrix_generator.py --seat <seat> --bracket-size <N>`).
2. Run `python tournament/runner.py --seat <seat>` (use `--resume` if continuing an interrupted seat).
3. Run `python validation/run_ablation.py --seat <seat>`.
4. Log seat status (`PROMOTED` vs. `HELD`) and cumulative spend from `state/cost_ledger.json`. Never manually override a failed promotion gate without user approval.

## Phase 6 — Final v1 Delivery Report

Once all 11 seats finish, write `champions/COUNCIL_STATUS.md` summarizing:

- Promotion status, Elo, playbook token count, and holdout ablation lifts (`C vs A`, `C vs B`) for all 11 seats,
- Total USD spent per seat,
- Any held seats needing benchmark tuning in v2,
- Exact CLI command to convene the live 11-seat Council on the user's first scientific project.
