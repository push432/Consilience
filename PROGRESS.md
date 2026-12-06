# Consilience Project Progress

**Last updated:** 2026-12-06. See [CHECKPOINT.md](CHECKPOINT.md) for the next executable step and [GitHub history](https://github.com/push432/Consilience/commits/main/) for published milestones.

## Implemented and Verified

- The repository has 11 seat matrices, 11 benchmark suites with six training and three holdout problems each, three JSON schemas, and candidate generation, tournament, ablation, and council entry points. The existing runner and validation load shared context and the scientific integrity constitution and use the resilient role-based client for live calls.
- Static checks on Windows verified the 11 matrix and benchmark structures and found zero holdout ID occurrences in the scanned shared context, seat sources, and training logs.
- The isolated Windows Python 3.12 smoke suite installed all requirements and passed `pip check`. All 11 mock brackets completed 12 matches each, for 132 matches at $0, and all checkpoint files passed schema validation. Seat 3's mock ablation generated both comparisons across all three holdouts, and the council mock recorded all 11 Phase 1 briefs. These results verify pipeline execution. The pilot remains the live Seat 3 record.
- A zero-cost resume diagnostic confirmed that the CLI reuses an existing match ID for a different pairing after a mid-round interruption. The current ablation CLI also exposes arm labels to the judge. Both issues are recorded in [CHECKPOINT.md](CHECKPOINT.md).
- All 11 seats have 64 generated profiles. The active manifest sizes observed at handoff were 64 for Seat 1 and eight for all other seats. The shared configuration targets 64 candidates and six rounds for full brackets.

## Seat 3 Pilot and Full Run

- Eight selected candidates competed in 12 matches over three Swiss rounds. `seat_03_C11` finished 3–0 at Elo 1272. Round 2 recorded `WARN: Elevated verbosity correlation r=0.54`. Round 3 recorded `HALT_CRITICAL: Judge position bias detected (pos_a_win_rate=0.67)`. The tournament log records the human review and the pilot continuation.
- The pilot beat both baselines on all three holdouts. Mean lifts of +4.33 and +2.33 missed the +10 and +5 thresholds. The sandbox pass rate was 100%, with zero instant-death flags. The result was `HELD` by automated gates. The user separately approved promotion, recorded in the [library index](champions/seat_03/library_index.json).
- The full 64-candidate Seat 3 bracket is the priority and has no recorded matches. Its holdout decision is pending. The [pilot evidence](champions/seat_03/tournament_log.md) remains available.

## Seat 1 and Collaboration

- Seat 1 is on hold at the start of Round 1 of 6. The originating checkout has 32 planned pairings and zero completed matches. The local checkpoint and working changes were preserved.
- Shared workflow rules are in [AGENTS.md](AGENTS.md), session startup and handoff in [MASTER_PROMPT.md](MASTER_PROMPT.md), and current work in [CHECKPOINT.md](CHECKPOINT.md). The host-specific runtime, resume verification, and live approval requirements are recorded in the checkpoint.
