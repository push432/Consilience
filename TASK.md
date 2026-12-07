# Consilience v1 Task Checklist

## Completed

- [x] Set up the 11 seat matrices, benchmark suites, schemas, runner, verifier, ablation, and council workflow.
- [x] Wire the resilient LLM client and the shared context with the scientific integrity constitution.
- [x] Generate 64 candidate profiles for each seat. Seat 3's pilot selected eight profiles.
- [x] Complete the three-round Seat 3 pilot and record all 12 matches and sanity findings in its [tournament log](champions/seat_03/tournament_log.md).
- [x] Record the Seat 3 pilot holdout result and user-approved promotion of `seat_03_C11`. The ablation itself returned `HELD` on the two lift gates.
- [x] Put Seat 1 on hold. Preserve its local first-round pairing plan, pre-match checkpoint, and existing working changes.
- [x] Reconcile the workflow and add a [master prompt](MASTER_PROMPT.md) for cross-session synchronization and handoffs.
- [x] Pass the isolated Windows preflight and zero-cost gate across all 11 seats, including Seat 3 ablation and the full-council mock. Reproduce the mid-round resume bug without touching live state.
- [x] Assign the 56 unplayed Seat 3 candidates to balanced qualifiers, retain the pilot winner for the final, and verify round-by-round resume and neutral holdout judge aliases with mock clients.
- [x] Initialize and publish Qualifier 1 state and Round 1 pairings for the in-session execution path.
- [x] Complete Qualifier 1, Round 1, Match 1. Record verified verdicts, a 284–283 win for `seat_03_C02`, and its validated playbook transfer.
- [x] Complete Qualifier 1, Round 1, Match 2 while Match 3 is in progress. Record the verified 278–272 win for `seat_03_C23`.
- [x] Complete Qualifier 1, Round 1, Match 3. Record the verified 273–272 win for `seat_03_C43` and its validated playbook transfer.
- [x] Complete Qualifier 1, Round 1, Match 4. Record the verified 282–281 win for `seat_03_C62`, its validated playbook transfer, and the passing Round 1 sanity report.

- [x] Complete Qualifier 1 (`seat_03_C02`, `3W-0L`, Elo `1264.0`) across Rounds 1–3 and advance `seat_03_C02` to the `seat_03` Final.

## Pending in Order

1. [ ] Complete Seat 3 `qualifier_02`–`qualifier_07` (8 candidates, 3 Swiss rounds each via OpenRouter, reviewing each round's logs and sanity checks) and then the `seat_03` Final (`seat_03_C11` + 7 qualifier winners). Update `champions/seat_03/tournament_log.md` and push after each milestone.
2. [ ] Run the three-arm holdout ablation only for the final winner and present the promotion decision and playbook for review. Keep the recorded pilot promotion distinct from the final result.
4. [ ] After Seat 3 sign-off, resume Seat 1 and work through Seat 2 and Seats 4–11. The planned bracket is 64 candidates and six Swiss rounds per seat. Keep a `tournament_log.md` for each and validate each candidate on the holdout split.
5. [ ] Deliver `champions/COUNCIL_STATUS.md` with each seat's status, Elo, playbook token count, holdout lifts, and available spend data.

Update the checkpoint, progress record, and relevant seat log at each material milestone. Commit, push, and verify on GitHub before proceeding.
