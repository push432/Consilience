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

## Pending in Order

1. [ ] **Qualifier 1 (`paused_sanity_flag` after Round 2):** Completed Round 2 (`C02` & `C62` at `1240.0`, `2-0`; `C12`, `C23`, `C43`, `C56` at `1208.0`, `1-1`). Round 2 triggered `HALT_CRITICAL: Judge position bias detected (pos_a_win_rate=0.33)` (`3/9` non-draws, all `9` swap-checked). Awaiting user confirmation to accept Round 2 and run Round 3/3, or re-run Round 2.
2. [ ] Complete the seven Seat 3 qualifiers, then the final with the seven qualifier winners and `seat_03_C11`. Update `champions/seat_03/tournament_log.md` and push as each round finishes.
3. [ ] Run the three-arm holdout ablation only for the final winner and present the promotion decision and playbook for review. Keep the recorded pilot promotion distinct from the final result.
4. [ ] After Seat 3 sign-off, resume Seat 1 and work through Seat 2 and Seats 4–11. The planned bracket is 64 candidates and six Swiss rounds per seat. Keep a `tournament_log.md` for each and validate each candidate on the holdout split.
5. [ ] Deliver `champions/COUNCIL_STATUS.md` with each seat's status, Elo, playbook token count, holdout lifts, and available spend data.

Update the checkpoint, progress record, and relevant seat log at each material milestone. Commit, push, and verify on GitHub before proceeding.
