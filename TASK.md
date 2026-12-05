# Task Checklist — Consilience (Priority Order)

## Completed Setup & Preflight
- [x] Convert source conversation and extract all repository files into `/home/k_pushpesh/Consilience`
- [x] Apply de-biasing patches and add `config/scientific_integrity_constitution.md` (Articles 1–7)
- [x] Wire `tournament/llm_client.py` and `load_project_context()` across `matrix_generator.py`, `runner.py`, `run_ablation.py`, and `run_council.py`
- [x] Set up `.venv` and install `requirements.txt`
- [x] Generate candidate rosters across `seat_01`..`seat_11`
- [x] Initialize git repository, push to `origin/main` (`https://github.com/push432/Consilience.git`), and add `.gitignore`
- [x] Create `PROGRESS.md`, `TASK.md`, `CHECKPOINT.md`, and `GEMINI.md`

## Immediate Pending Tasks (Wait for User Confirmation Before Starting)
1. [ ] **Commit & Push State Management Files:** Commit `PROGRESS.md`, `TASK.md`, `CHECKPOINT.md`, and `GEMINI.md` to `main` and push to `origin`.
2. [ ] **Verify Phase 2 Zero-Cost Dry-Run Gate (`$0` API Spend):** Confirm clean `--dry-run` pass across `seat_01`..`seat_11`, `validation/run_ablation.py --seat seat_03 --dry-run`, and `council/run_council.py --squad full_council --allow-candidate --dry-run`, then clean dry-run artifacts from `state/` and `champions/`.
3. [ ] **Resolve Live Execution Path (Phase 3 Approval Gate):** Confirm with user whether to run live tournaments via `tournament/runner.py` using external OpenAI-compatible env vars (`LLM_BASE_URL`, `LLM_API_KEY`, `LLM_MODEL`, optional `JUDGE_LLM_MODEL`) or wait for Antigravity workflow quota reset (resets in ~75h from `task-301` failure).
4. [ ] **Execute Live Pilot (`seat_03`, `bracket_size: 8`):** Run/resume `seat_03` tournament (`python tournament/runner.py --seat seat_03 --resume` or fresh `seat_03` run) and verify `state/seat_03_checkpoint.json` completes without sanity/budget halts.
5. [ ] **Validate Pilot Champion (`seat_03`):** Run `python validation/run_ablation.py --seat seat_03`, review holdout ablation lifts (`C vs A`, `C vs B`), and obtain user sign-off on `bracket_size` (`8`, `16`, or `64`) for remaining seats.
6. [ ] **Scale to Remaining 10 Seats (`seat_01`..`seat_11`):** Generate rosters at approved `bracket_size`, run tournaments, and run `validation/run_ablation.py` for each seat; commit and push after each completed seat/phase.
7. [ ] **Deliver Final v1 Report:** Write `champions/COUNCIL_STATUS.md` summarizing promotion status, Elo, playbook token counts, holdout lifts, and USD spend across all 11 seats, then commit and push to GitHub.
