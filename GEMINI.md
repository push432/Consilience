# GEMINI.md — Agent Workflow & State Management Rules

These rules apply to all future agent turns in the **Consilience** repository, alongside `AGENTS.md`.

## 1. State Tracking & Documentation
- **On Task / Step Completion:** Always update `PROGRESS.md` with the new repository state, and check off completed items (`[x]`) in `TASK.md` while keeping pending items (`[ ]`) ordered by priority.
- **Checkpoint Updates:** Update `CHECKPOINT.md` at the end of every phase, before halting at an approval gate, or whenever an execution state changes.
- **Failure / Quota Safeguard:** If an operation fails, hits an error, or approaches API/quota limits, **always flush pending decisions, partial progress, and exact blocker details to `TASK.md` and `CHECKPOINT.md` first** before stopping or handing off.

## 2. Git & GitHub Persistence
- **Commit & Push After Major Milestones:** After every successful completion of a step or phase (e.g., dry-run verification, pilot seat completion, ablation validation, each seat promotion), stage, commit, and push changes to `origin main` (`https://github.com/push432/Consilience.git`) so no progress is lost.
- **Secret Hygiene:** Never commit `.env`, `*.key`, or API credentials (enforced by `.gitignore`).

## 3. Execution & Scientific Integrity Guardrails
- Follow `AGENTS.md` and `.agents/skills/run-council-tournaments/SKILL.md` strictly for v1 scope.
- Do not refactor architecture, modify benchmark ground truths / `holdout` splits, or implement post-v1 items from `docs/FUTURE_ROADMAP_AND_OPTIMIZATION.md` during v1.
- Never fabricate results, bypass `tournament/sanity_check.md` halts, or promote a champion that failed `validation/run_ablation.py` without explicit user approval.
