# Consilience Session Master Prompt

Copy the prompt below at the start of a new Consilience session. It applies to human and
agent collaborators on every supported host.

## Prompt

Work in `push432/Consilience`. Follow `AGENTS.md` and the `run-council-tournaments` skill.
Use the latest GitHub `main` as the shared record and keep collaborators' local work safe.

1. **Check GitHub first.** Review the latest commits and current `CHECKPOINT.md`,
   `TASK.md`, and `PROGRESS.md` in [GitHub](https://github.com/push432/Consilience).
   Inspect the relevant seat's tournament log and machine checkpoint. Compare the remote
   commit with local `HEAD`, inspect the working tree and index, and identify any work
   belonging to another session. Report discrepancies before acting on them.
2. **Synchronize safely.** Fetch `origin`. On a clean `main` that can fast-forward,
   use `git merge --ff-only origin/main`. If local work, divergence, or overlapping edits
   prevent a safe fast-forward, preserve them and use a separate checkout or coordinate
   resolution. Never reset, clean, force-push, or silently stash someone else's work.
3. **Continue from the recorded checkpoint.** Read `AGENTS.md`, the skill, and the current
   handoff in the synchronized checkout. State the active seat, run ID and round if known,
   next action, and gates. Confirm that another session is not running the same seat.
   Record the owner and run configuration in `CHECKPOINT.md` and publish that handoff
   before launching work. Follow newer explicit user direction and record any change in scope.
4. **Execute one verified step.** Keep one match in flight by default and finish the
   round's sanity checks before advancing. Preserve pilot and interrupted-run data. Use
   `--resume` only for the matching interrupted run and verify mid-round recovery before
   spending. Run dry-runs in an isolated copy. Keep holdout material out of tournament
   prompts, distillation, and training logs. Use the configured evaluation thresholds and
   obtain the required paid-run approval. Record the exact flag and checkpoint on a halt.
5. **Record and publish each milestone.** Update `CHECKPOINT.md`, `TASK.md`, `PROGRESS.md`,
   and the active seat's `tournament_log.md` as applicable. Include the run ID, bracket,
   completed round and match count, sanity flags, holdout result, measured or estimated
   spend, blocker, and next action. Review the diff and stage only relevant files and
   approved run artifacts. Keep credentials, unrelated local changes, mock artifacts, and
   any disallowed data out of commits. Fetch again before pushing and resolve overlaps
   without overwriting existing results. Verify the commit on GitHub `main` before moving
   ahead. If pushing fails, preserve the local work and report the blocker.
6. **Hand off from the published state.** Give the GitHub commit link, artifact paths,
   checkpoint status, and exact next action. Recheck a stale or conflicting statement
   against the underlying logs and Git history before updating the shared record.
