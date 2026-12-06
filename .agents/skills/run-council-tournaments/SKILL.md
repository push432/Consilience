---
name: run-council-tournaments
description: Audits the Council of Experts repository, runs zero-cost dry-run verification across all 11 seats, executes the grounded pilot and full tournaments with holdout ablation promotion, and delivers final champion playbooks without over-engineering. Use when setting up, verifying, or running the Council of Experts tournaments. Do not use for implementing post-v1 roadmap features (see docs/FUTURE_ROADMAP_AND_OPTIMIZATION.md).
---

# Run Council of Experts Tournaments (v1 Delivery Runbook)

Start with [MASTER_PROMPT.md](../../../MASTER_PROMPT.md) and follow
[AGENTS.md](../../../AGENTS.md). Use the latest [checkpoint](../../../CHECKPOINT.md) to
identify the active phase and preserve evidence from completed phases. Keep post-v1 work
in the roadmap.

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
Use a disposable full copy of the repository with working Python dependencies. In that copy
set `swiss_rounds: 3` and start with empty runtime output directories. Run all commands below,
check exit codes and tracebacks, and record any halt or missing artifact. The tournament
must produce the provisional Seat 3 playbook for the ablation test.
```bash
for s in seat_01 seat_02 seat_03 seat_04 seat_05 seat_06 seat_07 seat_08 seat_09 seat_10 seat_11; do
  python agents/matrix_generator.py --seat "$s" --bracket-size 8
  python tournament/runner.py --seat "$s" --dry-run
done
python validation/run_ablation.py --seat seat_03 --dry-run
python council/run_council.py --squad full_council --allow-candidate --dry-run \
  --problem "Estimate diffusion and settling times in a sealed inert particle suspension."
```

*(On Windows PowerShell, use a `foreach ($s in ...)` loop.)*
Keep mock artifacts in the disposable copy. The live checkout's checkpoints and champions
are working records.

## Phase 3 — Live Spend Approval Gate (HALT & CONFIRM)

Before any paid API call:

1. Check that `LLM_BASE_URL`, `LLM_API_KEY`, and `LLM_MODEL` are set (and report whether `JUDGE_LLM_MODEL` / `DISTILLER_LLM_MODEL` are configured).
2. Report the active `bracket_size`, `swiss_rounds`, and `budget_caps` from `config/tournament_config.yaml`.
3. State which calls the estimate covers and how holdout costs will be measured. Get
   approval for the specific live seat and bracket before spending. A completed pilot does
   not authorize spending on a full bracket.

## Phase 4 — Pilot Record (`seat_03`, `bracket_size: 8`)

1. Run `python agents/matrix_generator.py --seat seat_03 --bracket-size 8`.
2. Run `python tournament/runner.py --seat seat_03`. If paused on budget or sanity flag, stop and present `state/seat_03_checkpoint.json` to the user.
3. Once completed, run `python validation/run_ablation.py --seat seat_03`.
4. **HALT and present results to the user:**
  - Mean rubric lift vs. Arm A and Arm B,
  - Sandbox pass rate & zero instant-death check,
  - Token count of `champions/seat_03/playbook.md` (or `playbook_candidate.md` if held).
  - Record the automated holdout outcome and any explicit promotion decision separately.

The initial pilot is complete. Its evidence is pinned in the
[pilot promotion commit](https://github.com/push432/Consilience/commit/0f13913d290771b169104f41c0fdb319d07de695).
Proceed from the shared checkpoint.

## Phase 5 — Full 11-Seat Tournament Execution

Finish `seat_03` first. Keep its pilot winner and run the [seven qualifier rosters](../../../champions/seat_03/qualifier_rosters.json)
in order. Use a separate run root for each qualifier and for the final. Each starts with
eight candidates, three Swiss rounds, and fresh Elo standings. Copy the declared candidate
IDs into that root's `selected_candidate_ids` and set `active_bracket_size` to `8`. Keep the
original pilot roster, checkpoint and evidence in the shared repository. Populate the
final roster with the seven qualifier winners and the pilot winner, carrying forward
their winning playbooks. Publish each round checkpoint, match evidence, log and run
costs before resuming. Run holdout ablation only for the final winner and review the
result before resuming the remaining ten seats.

For the first round in a fresh stage root, run `python tournament/runner.py --seat seat_03 --repo-root <stage-root> --through-round 1`.
For the next round in that same root, add `--resume` and set `--through-round` to the
next round number. Archive run state and changed playbooks together under a stage-specific
path so the checkpoint still resolves in another session.

1. Generate the active roster at the approved `bracket_size` with `python agents/matrix_generator.py --seat <seat> --bracket-size <N>` for a fresh run. Preserve the existing roster and checkpoint when resuming Seat 1.
2. Run `python tournament/runner.py --seat <seat>` with one match in flight by default. For an interrupted run, verify the resume path and use `--resume` with the matching checkpoint. Treat budget and sanity halts as review gates.
3. Use `--through-round <round-number>` to stop at the current round boundary. Update the seat's `tournament_log.md`, `CHECKPOINT.md`, `TASK.md`, and `PROGRESS.md` at each material milestone. Commit, push, and verify on GitHub before proceeding.
4. Run `python validation/run_ablation.py --seat <seat>` once the tournament completes. Record `PROMOTED` or `HELD`, the quantitative results, available tournament costs, and separately tracked holdout spend. Retain any existing active playbook if the new candidate is held. An override requires explicit user approval.

## Phase 6 — Final v1 Delivery Report

Once all 11 seats finish, write `champions/COUNCIL_STATUS.md` summarizing:

- Promotion status, Elo, playbook token count, and holdout ablation lifts (`C vs A`, `C vs B`) for all 11 seats,
- Total USD spent per seat,
- Any held seats needing benchmark tuning in v2,
- Exact CLI command to convene the live 11-seat Council on the user's first scientific project.
