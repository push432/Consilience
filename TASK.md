# Task Checklist — Consilience (Priority Order)

## Completed Setup & Preflight
- [x] Convert source conversation and extract all repository files into `/home/k_pushpesh/Consilience`
- [x] Apply de-biasing patches and add `config/scientific_integrity_constitution.md` (Articles 1–7)
- [x] Wire `tournament/llm_client.py` and `load_project_context()` across `matrix_generator.py`, `runner.py`, `run_ablation.py`, and `run_council.py`
- [x] Set up `.venv` and install `requirements.txt`
- [x] Generate candidate rosters across `seat_01`..`seat_11`
- [x] Initialize git repository, push to `origin/main` (`https://github.com/push432/Consilience.git`), and add `.gitignore`
- [x] Create `PROGRESS.md`, `TASK.md`, `CHECKPOINT.md`, and `GEMINI.md`

## Immediate Pending Tasks (In Priority Order)
1. [x] **Commit & Push State Management Files:** Commit `PROGRESS.md`, `TASK.md`, `CHECKPOINT.md`, and `GEMINI.md` to `main` and push to `origin`.
2. [x] **Verify Phase 2 Zero-Cost Dry-Run Gate (`$0` API Spend):** Verified clean `--dry-run` pass on `seat_03` (`bracket_size: 8`) and cleaned dry-run artifacts.
3. [x] **Resolve Live Execution Path (Phase 3 Approval Gate):** User confirmed subagent-based tournament execution.
4. [ ] **Execute Live Pilot (`seat_03`, `bracket_size: 8`):** Rounds 1–3 completed, but Round 3 triggered `paused_sanity_flag` (`HALT_CRITICAL: Judge position bias detected (pos_a_win_rate=0.67)` on `6/9` non-draws, all `9` swap-checked). Awaiting user decision to crown `seat_03_C11` (`1272.0`) or re-run Round 3.
5. [ ] **Validate Pilot Champion (`seat_03`):** Run `python validation/run_ablation.py --seat seat_03`, review holdout ablation lifts (`C vs A`, `C vs B`), and obtain user sign-off on `bracket_size` (`8`, `16`, or `64`) for remaining seats.
6. [ ] **Scale to Remaining 10 Seats (`seat_01`..`seat_11`):** Generate rosters at approved `bracket_size`, run tournaments, and run `validation/run_ablation.py` for each seat; commit and push after each completed seat/phase.
7. [ ] **Deliver Final v1 Report:** Write `champions/COUNCIL_STATUS.md` summarizing promotion status, Elo, playbook token counts, holdout lifts, and USD spend across all 11 seats, then commit and push to GitHub.
