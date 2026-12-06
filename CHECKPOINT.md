# Checkpoint — Consilience

**Last updated:** 2026-12-06

**Shared branch:** [GitHub main](https://github.com/push432/Consilience/tree/main)

## Current Execution State
- **Priority:** Complete the full `seat_03` bracket and holdout review before resuming the other seats.
- **Active stage:** `seat_03` `qualifier_01`, run `seat_03_20261206_201258`, **PAUSED ON SANITY FLAG (`paused_sanity_flag`) after Round 2/3**. Round 2 completed all four matches (`M01`: `C02` def. `C23`; `M02`: `C62` def. `C43`; `M03`: `C12` def. `C29` 284.5–269.5; `M04`: `C56` def. `C33` 290.0–273.5). Round 2 sanity halted with `HALT_CRITICAL: Judge position bias detected (pos_a_win_rate=0.33)` (`3/9` non-draws, all `9` position-swap checked). Standings: `seat_03_C02` (`1240.0`, `2-0`), `seat_03_C62` (`1240.0`, `2-0`), `C12`/`C23`/`C43`/`C56` (`1208.0`, `1-1`), `C29`/`C33` (`1176.0`, `0-2`). See [machine checkpoint](state/seat_03_stages/qualifier_01/state/seat_03_checkpoint.json).
- **Active council playbook (1/11):** `seat_03_C11`, Elo `1272.0`, at `champions/seat_03/playbook.md`. The eight-candidate pilot finished 12 matches in three rounds. The Round 3 position-bias halt and failed lift gates are recorded. The pilot playbook was promoted with explicit sign-off and remains the active Seat 3 playbook pending review of the full run. See the [pilot log](champions/seat_03/tournament_log.md) and [pilot promotion commit](https://github.com/push432/Consilience/commit/0f13913d290771b169104f41c0fdb319d07de695).
- **Seat 1 on hold by user request:** A local 64-candidate checkpoint at `state/seat_01_checkpoint.json` and 32 Round 1 pairings at `state/match_logs/seat_01/round_01_pairs.json` had zero completed matches. The originating checkout also contains uncommitted candidate playbook edits. Preserve these files and review the local edits before picking up this seat. The Seat 1 machine state was local at the time of this handoff.

## Before Live Execution

- **Zero-cost preflight passed.** A temporary Windows Python 3.12 environment installed `requirements.txt` and passed `pip check`. All 11 isolated seat smoke brackets ran three rounds and 12 matches each at $0. All 11 checkpoints passed schema validation. The Seat 3 mock ablation wrote its report for all three holdouts, and the full-council mock produced 11 briefs. The temporary outputs belong to the smoke run.
- **Qualifier and recovery verified at $0.** The `qualifier_01` mock ran 12 matches over three rounds. An interruption after Match 1 preserved its logs and resumed at Match 2. `--through-round` stopped at each requested round boundary, and resuming a completed bracket preserved its result. Mock results do not advance any candidate.
- **Ablation judge aliases verified.** A judge probe confirmed neutral labels on both orientations and correct mapping of scores and instant-death flags back to their experimental arms.
- **Execution mode:** The user chose isolated Codex contestants and the current chat model as judge, then authorized two simultaneous matches. Matches 2 and 3 overlapped, and Match 4 began before Match 3 finished. Disjoint pairs from the same frozen round may overlap. The runner records results in match order. This path uses the Codex session and local verifier.

## Next Action on Resume
1. Await user decision on `qualifier_01` Round 2 `paused_sanity_flag` (`pos_a_win_rate=0.333`, `3/9` non-draws, all `9` swap-checked): accept Round 2 and proceed to Round 3/3, or re-run Round 2.
2. Execute and publish one Seat 3 round at a time. Advance the seven qualifier winners to the final with the pilot winner, preserving their earned playbooks. Run holdout only for the final winner, record the promotion decision, and review it before proceeding to Seat 1.
