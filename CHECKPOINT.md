# Checkpoint — Consilience

**Last updated:** 2026-12-06

**Shared branch:** [GitHub main](https://github.com/push432/Consilience/tree/main)

## Current Execution State
- **Priority:** Complete the full `seat_03` bracket and holdout review before resuming the other seats.
- **Active stage:** `seat_03` **`qualifier_01` COMPLETED** (`seat_03_C02` won `3W-0L`, Elo `1264.0`, `1036` tokens, advancing to `seat_03` Final alongside pilot winner `seat_03_C11`). **Starting `qualifier_02`** (`seat_03_C03`, `C09`, `C24`, `C30`, `C34`, `C44`, `C53`, `C63`) via OpenRouter (`nvidia/nemotron-3-ultra-550b-a55b:free` at `$0.00`).
- **Active council playbook (1/11):** `seat_03_C11`, Elo `1272.0`, at `champions/seat_03/playbook.md`. The eight-candidate pilot finished 12 matches in three rounds. The Round 3 position-bias halt and failed lift gates are recorded. The pilot playbook was promoted with explicit sign-off and remains the active Seat 3 playbook pending review of the full run. See the [pilot log](champions/seat_03/tournament_log.md) and [pilot promotion commit](https://github.com/push432/Consilience/commit/0f13913d290771b169104f41c0fdb319d07de695).
- **Seat 1 on hold by user request:** A local 64-candidate checkpoint at `state/seat_01_checkpoint.json` and 32 Round 1 pairings at `state/match_logs/seat_01/round_01_pairs.json` had zero completed matches. The originating checkout also contains uncommitted candidate playbook edits. Preserve these files and review the local edits before picking up this seat. The Seat 1 machine state was local at the time of this handoff.

## Before Live Execution

- **Zero-cost preflight passed.** A temporary Windows Python 3.12 environment installed `requirements.txt` and passed `pip check`. All 11 isolated seat smoke brackets ran three rounds and 12 matches each at $0. All 11 checkpoints passed schema validation. The Seat 3 mock ablation wrote its report for all three holdouts, and the full-council mock produced 11 briefs. The temporary outputs belong to the smoke run.
- **Qualifier and recovery verified at $0.** The `qualifier_01` mock ran 12 matches over three rounds. An interruption after Match 1 preserved its logs and resumed at Match 2. `--through-round` stopped at each requested round boundary, and resuming a completed bracket preserved its result. Mock results do not advance any candidate.
- **Ablation judge aliases verified.** A judge probe confirmed neutral labels on both orientations and correct mapping of scores and instant-death flags back to their experimental arms.
- **Execution mode:** The user chose isolated Codex contestants and the current chat model as judge, then authorized two simultaneous matches. Matches 2 and 3 overlapped, and Match 4 began before Match 3 finished. Disjoint pairs from the same frozen round may overlap. The runner records results in match order. This path uses the Codex session and local verifier.

## Next Action on Resume
1. Run `qualifier_02` Rounds 1–3 via OpenRouter (`state/seat_03_stages/qualifier_02`), auditing each round's logs and sanity check before advancing.
2. Complete `qualifier_03`–`qualifier_07` and the `seat_03` Final (`seat_03_C11`, `seat_03_C02`, and qualifier winners 2–7), then run holdout ablation on the final winner.
