# Consilience — Workspace Agent Instructions

## Mission (v1 Scope Only)
Your sole objective at this stage is to **verify the repository, run the grounded evolutionary
tournaments across the 11 seats (`seat_01`..`seat_11`), validate every champion on its hidden
holdout set, and produce promoted playbooks in `champions/seat_01..11/playbook.md`**.

## Hard Anti-Over-Engineering Guardrails (STRICT)
1. **DO NOT refactor or redesign the architecture.** Do not add databases, web UIs, vector
   stores, new orchestration frameworks, Dockerfiles, or extra abstraction layers.
2. **DO NOT edit benchmark ground truths, `sandbox_assertions`, or `holdout` splits** to
   make an agent pass. Never expose `split: "holdout"` problems during tournament matches.
3. **DO NOT implement items from `docs/FUTURE_ROADMAP_AND_OPTIMIZATION.md`** during v1.
   That document is strictly for post-v1 polishing after all 11 baseline champions exist.
4. **Minimal Surgical Fixes Only:** Only touch Python files (`runner.py`, `run_ablation.py`,
   `run_council.py`, `verifier_sandbox.py`) if needed to wire `tournament/llm_client.py`,
   fix an actual runtime bug, or append `config/scientific_integrity_constitution.md` to
   loaded context.

## Mandatory Execution Order
Follow the workspace skill `run-council-tournaments` (`.agents/skills/run-council-tournaments/SKILL.md`):
1. **Preflight Audit:** Verify all 11 seat matrices, 11 benchmark YAMLs, schemas, and zero
   context-leakage terms; install `requirements.txt`.
2. **Wire Resilient Client & Constitution (Small Patch Only):** Ensure `runner.py` and
   `run_ablation.py` use `tournament/llm_client.py` (with retries, JSON repair, and optional
   `JUDGE_LLM_MODEL`) and concatenate `config/scientific_integrity_constitution.md` into
   `project_context`.
3. **Zero-Cost Dry-Run Gate:** Run `matrix_generator.py --bracket-size 8` and
   `runner.py --dry-run` across all 11 seats, plus `run_ablation.py --seat seat_03 --dry-run`
   and `run_council.py --squad full_council --allow-candidate --dry-run`. Fix any import,
   schema, or path error before making any paid API call.
4. **Human Approval Gate Before Live Spend:** Before running live paid API tournaments,
   confirm that `LLM_BASE_URL`, `LLM_API_KEY`, `LLM_MODEL` (and optional `JUDGE_LLM_MODEL`)
   are configured, state the estimated USD ceiling from `config/tournament_config.yaml`,
   and ask the user whether to start with the **Seat 3 Pilot (`bracket_size: 8`)**.
5. **Pilot First -> Then Scale:** Complete live `seat_03` (`bracket_size: 8`) + live
   `validation/run_ablation.py --seat seat_03`. Present the ablation report and
   `champions/seat_03/playbook.md` to the user for review. Only after user sign-off, scale
   across the remaining 10 seats (`seat_01..seat_11`) at the user's chosen `bracket_size`
   (`8`, `16`, or `64`).

## Scientific Integrity & Checkpoint Hygiene
- Never bypass `tournament/sanity_check.md` halts (`paused_sanity_flag`) or `budget_caps`.
  If a seat pauses, report the exact flag and checkpoint path to the user.
- Always resume interrupted seats with `--resume` rather than wiping `state/`.
- Never fabricate test results, skip failed holdout gates, or manually promote a champion
  that failed `validation/run_ablation.py` without explicit user instruction.
