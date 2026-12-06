# Project Progress — Consilience

**Last Updated:** 2026-12-05  
**Git HEAD:** `0702fd2` (`main` -> `https://github.com/push432/Consilience.git`)

## 1. Implemented So Far
- **Core Repository Structure (v1):**
  - `config/`: `project_context.md`, `scientific_integrity_constitution.md` (including Article 7 safety guardrails), `niches_registry.yaml` (11 seats, de-biased), `tournament_config.yaml` (`bracket_size: 8`, `swiss_rounds: 3`, `problems_per_match: 3`, `budget_caps`: \$15 pilot / \$120 full 64).
  - `schemas/`: `agent_submission.schema.json`, `judge_verdict.schema.json`, `checkpoint.schema.json`.
  - `judge/`: `judge_prompt.md`, `scoring_rubric.yaml`, `verifier_sandbox.py` (isolated Python subprocess with Windows runtime env preservation).
  - `agents/`: `subagent_base_template.md`, `matrix_generator.py`, and all 11 `orthogonal_matrix.yaml` files (`seat_01`..`seat_11`).
  - `benchmarks/`: `benchmark_template.yaml` and all 11 benchmark suites (`seat_01_benchmarks.yaml`..`seat_11_benchmarks.yaml`, 6 `train` + 3 `holdout` each, sanitized).
  - `tournament/`: `match_protocol.md`, `distiller_prompt.md`, `sanity_check.md`, `llm_client.py` (exponential backoff retries, `jsonschema` validation + 1-shot JSON repair, cross-family `JUDGE_LLM_MODEL` / `DISTILLER_LLM_MODEL` overrides), `runner.py`.
  - `validation/`: `ablation_eval.md`, `run_ablation.py`.
  - `council/`: `council_protocol.md`, `orchestrator_prompt.md`, `expert_council.yaml`, `project_brief_template.md`, `run_council.py`.
  - `docs/`: `FUTURE_ROADMAP_AND_OPTIMIZATION.md` (post-v1 only; do not implement during v1).
  - Workspace governance: `AGENTS.md`, `.agents/skills/run-council-tournaments/SKILL.md`, `requirements.txt`, `.gitignore`.
- **Environment & Wiring:**
  - `.venv/` created and dependencies installed.
  - `load_project_context()` in `agents/matrix_generator.py` concatenates `config/project_context.md` + `config/scientific_integrity_constitution.md`, and is used by `runner.py`, `run_ablation.py`, and `run_council.py`.
  - `build_role_client()` from `tournament/llm_client.py` is wired into `runner.py`, `run_ablation.py`, and `run_council.py`.
  - Candidate rosters generated under `agents/seats/seat_01..11/candidates/` (193 files per seat: 64 candidates × 3 files + `roster_manifest.json`).
- **Pilot Progress (`seat_03`, `bracket_size: 8`):**
  - Round 1/3 completed (`passed=True`, `pos_a_rate=0.5`, `max_pb=1752`, `flags=[]`); winners (Elo `1224.0`): `seat_03_C11`, `seat_03_C32`, `seat_03_C42`, `seat_03_C55`.
  - Round 2/3 completed (`passed=True`, `pos_a_rate=0.6`, `max_pb=2541`, `flags=['WARN: Elevated verbosity correlation r=0.54']`); winners: `seat_03_C11` (`1248.0`), `seat_03_C42` (`1248.0`), `seat_03_C01` (`1216.0`), `seat_03_C61` (`1215.63`).
  - Round 3/3 completed matches (`seat_03_C11` 3W-0L Elo `1272.0`, `seat_03_C01` 2W-1L Elo `1240.0`, `seat_03_C55` 2W-1L Elo `1238.18`, `seat_03_C61` 2W-1L Elo `1237.81`), then **halted on sanity flag**: `paused_sanity_flag` (`HALT_CRITICAL: Judge position bias detected (pos_a_win_rate=0.67)` — `6/9` non-draws, all `9` swap-checked).

## 3. Current Blockers
1. **Sanity Halt on `seat_03` Round 3 (`paused_sanity_flag`):**
   - `state/seat_03_checkpoint.json` paused after Round 3 sanity check (`position_a_win_rate=0.667` > `0.65` threshold; `6/9` non-draws, all `9` position-swap checked).
   - Per `AGENTS.md` / `GEMINI.md`, awaiting user decision before crowning `seat_03_C11` or re-running Round 3.
