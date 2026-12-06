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

## Pending in Order

1. [ ] Fix and verify mid-round recovery and round-boundary handoffs. Verify cost tracking before a live run and neutral judge labels before holdout ablation. Record results in [CHECKPOINT.md](CHECKPOINT.md).
2. [ ] Confirm Seat 3 full-run scope, model configuration, and live-spend approval. Preserve the pilot record and start the 64-candidate, six-round run with separate state.
3. [ ] Complete Seat 3's full bracket, update `champions/seat_03/tournament_log.md` as rounds finish, run the three-arm holdout ablation, and present the promotion decision and playbook for review. Keep the recorded pilot promotion distinct from the full-run result.
4. [ ] After Seat 3 sign-off, resume Seat 1 and work through Seat 2 and Seats 4–11. The planned bracket is 64 candidates and six Swiss rounds per seat. Keep a `tournament_log.md` for each and validate each candidate on the holdout split.
5. [ ] Deliver `champions/COUNCIL_STATUS.md` with each seat's status, Elo, playbook token count, holdout lifts, and available spend data.

Update the checkpoint, progress record, and relevant seat log at each material milestone. Commit, push, and verify on GitHub before proceeding.
