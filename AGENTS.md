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
Start each session with [MASTER_PROMPT.md](MASTER_PROMPT.md). GitHub `main` and its latest
[CHECKPOINT.md](CHECKPOINT.md) define the shared handoff. Follow the workspace skill
[`run-council-tournaments`](.agents/skills/run-council-tournaments/SKILL.md) from the current
phase.

1. **Preflight Audit:** Verify all 11 seat matrices, 11 benchmark YAMLs, schemas, and zero
   context-leakage terms; install `requirements.txt`.
2. **Wire Resilient Client & Constitution (Small Patch Only):** Ensure `runner.py` and
   `run_ablation.py` use `tournament/llm_client.py` (with retries, JSON repair, and optional
   `JUDGE_LLM_MODEL`) and concatenate `config/scientific_integrity_constitution.md` into
   `project_context`.
3. **Zero-Cost Dry-Run Gate:** Run `matrix_generator.py --bracket-size 8` and
   `runner.py --dry-run` across all 11 seats, plus `run_ablation.py --seat seat_03 --dry-run`
   and `run_council.py --squad full_council --allow-candidate --dry-run` in an isolated copy
   configured for three Swiss rounds. Fix import, schema, and path errors before live spend.
4. **Human Approval Gate Before Live Spend:** Before running live paid API tournaments,
   confirm that `LLM_BASE_URL`, `LLM_API_KEY`, `LLM_MODEL` (and optional `JUDGE_LLM_MODEL`)
   are configured, state the configured tournament limit and the coverage of the cost
   estimate, and get approval for the specific seat and bracket before spending.
5. **Pilot, Full Seat 3, Then Scale:** The initial `seat_03` pilot used eight candidates.
   Retain its evidence and recorded promotion decision. Finish the full `seat_03` bracket
   and its holdout ablation first. Present the playbook and report for review before the
   remaining ten seats proceed. Use the bracket size and rounds recorded in the handoff.

## Execution and Shared Handoffs

- Run one seat and **one match in flight** by default. Change the match limit only when
  explicitly approved and supported by the runner. Finish the current match and checkpoint
  it before launching another. Complete inter-round sanity checks before the next round.
- After each material milestone, including a completed round, holdout decision, halt, or
  handoff, update `CHECKPOINT.md`, `TASK.md`, and `PROGRESS.md`. Maintain
  `champions/<seat_id>/tournament_log.md` as the seat progresses. Record round results,
  validated playbook changes, flags, ablation metrics, and spend where measured.
- Commit only the verified changes and approved run artifacts for that milestone. Push to
  GitHub `main` and verify the published commit before advancing. Preserve collaborators'
  uncommitted changes and never force-push or overwrite another contributor's checkpoint.
- Coordinate ownership of the active run in `CHECKPOINT.md` before launching it. Every
  session reads the latest GitHub handoff and checks for concurrent work.

## Scientific Integrity & Checkpoint Hygiene
- Never bypass `tournament/sanity_check.md` halts (`paused_sanity_flag`) or `budget_caps`.
  If a seat pauses, report the exact flag and checkpoint path to the user.
- Resume an interrupted run with `--resume` once the resume path is verified for its
  checkpoint. A separate bracket needs its own run state and outputs. Preserve the earlier
  run before starting a new bracket for the same seat.
- Never fabricate test results, skip failed holdout gates, or manually promote a champion
  that failed `validation/run_ablation.py` without explicit user instruction.
