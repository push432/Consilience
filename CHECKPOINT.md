# Checkpoint — Consilience

**Last updated:** 2026-12-06

**Shared branch:** [GitHub main](https://github.com/push432/Consilience/tree/main)

## Current Execution State
- **Priority:** Complete the full `seat_03` bracket and holdout review before resuming the other seats.
- **Next live stage:** `seat_03` `qualifier_01`. The user authorized proceeding with the 56 candidates who sat out. The [stage rosters](champions/seat_03/qualifier_rosters.json) define seven eight-candidate qualifiers. Their winners join `seat_03_C11` in an eight-candidate final. Each stage has three Swiss rounds, with one match in flight. No live stage has started. Zero live qualifier matches and zero qualifier winners are recorded.
- **Active council playbook (1/11):** `seat_03_C11`, Elo `1272.0`, at `champions/seat_03/playbook.md`. The eight-candidate pilot finished 12 matches in three rounds. The Round 3 position-bias halt and failed lift gates are recorded. The pilot playbook was promoted with explicit sign-off and remains the active Seat 3 playbook pending review of the full run. See the [pilot log](champions/seat_03/tournament_log.md) and [pilot promotion commit](https://github.com/push432/Consilience/commit/0f13913d290771b169104f41c0fdb319d07de695).
- **Seat 1 on hold by user request:** A local 64-candidate checkpoint at `state/seat_01_checkpoint.json` and 32 Round 1 pairings at `state/match_logs/seat_01/round_01_pairs.json` had zero completed matches. The originating checkout also contains uncommitted candidate playbook edits. Preserve these files and review the local edits before picking up this seat. The Seat 1 machine state was local at the time of this handoff.

## Before Live Execution

- **Zero-cost preflight passed.** A temporary Windows Python 3.12 environment installed `requirements.txt` and passed `pip check`. All 11 isolated seat smoke brackets ran three rounds and 12 matches each at $0. All 11 checkpoints passed schema validation. The Seat 3 mock ablation wrote its report for all three holdouts, and the full-council mock produced 11 briefs. The temporary outputs belong to the smoke run.
- **Qualifier and recovery verified at $0.** The `qualifier_01` mock ran 12 matches over three rounds. An interruption after Match 1 preserved its logs and resumed at Match 2. `--through-round` stopped at each requested round boundary, and resuming a completed bracket preserved its result. Mock results do not advance any candidate.
- **Ablation judge aliases verified.** A judge probe confirmed neutral labels on both orientations and correct mapping of scores and instant-death flags back to their experimental arms.
- **Live settings pending.** `LLM_BASE_URL`, `LLM_API_KEY`, and `LLM_MODEL` were unset in both checked shells. The optional `JUDGE_LLM_MODEL` and `DISTILLER_LLM_MODEL` were also unset. The existing limit is $15 per eight-candidate stage, checked between matches. The eight stage thresholds total $120, with holdout costs tracked separately.

## Next Action on Resume
1. Use [MASTER_PROMPT.md](MASTER_PROMPT.md) to sync with GitHub and confirm the active work.
2. Verify the provider settings and rate coverage. Prepare a fresh root for `qualifier_01` and publish the launch checkpoint before live calls. Initialize every later stage in its own root and retain its verified artifacts.
3. Execute and publish one Seat 3 round at a time. Advance the seven qualifier winners to the final with the pilot winner, preserving their earned playbooks. Run holdout only for the final winner, record the promotion decision, and review it before proceeding to Seat 1.
