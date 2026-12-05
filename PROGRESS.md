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

## 2. Active Architecture & Conventions
- **v1 Scope (`AGENTS.md`):** Verify repo, run grounded tournaments across `seat_01`..`seat_11`, validate each champion via `validation/run_ablation.py` on hidden `holdout` splits, and produce `champions/seat_01..11/playbook.md`.
- **Strict Guardrails:**
  - No architectural refactoring, databases, web UIs, or post-v1 features from `docs/FUTURE_ROADMAP_AND_OPTIMIZATION.md`.
  - Never expose `split: "holdout"` problems during tournament matches or edit ground truths / `sandbox_assertions`.
  - Never bypass `tournament/sanity_check.md` halts or `budget_caps`; always resume interrupted runs with `--resume`.
- **Execution Runbook:** Follow `.agents/skills/run-council-tournaments/SKILL.md` Phases 1–6.

## 3. Current Blockers
1. **Quota Exhaustion on Workflow Subagents (`task-301`):**
   - `task-301` failed at `run_judge_once` with `HTTP 429 RESOURCE_EXHAUSTED` ("Individual quota reached... Resets in 75h2m46s").
2. **No Live Champions Yet:**
   - `champions/` does not exist yet; `state/seat_03_checkpoint.json` has `0` completed matches (`estimated_usd: 0.0`) and `state/match_logs/seat_03/` is empty.
3. **API Credentials / Execution Path Decision Needed:**
   - Running `tournament/runner.py` directly requires `LLM_BASE_URL`, `LLM_API_KEY`, and `LLM_MODEL` (plus optional `JUDGE_LLM_MODEL` / `DISTILLER_LLM_MODEL`), whereas Antigravity workflow subagent execution is currently blocked by the 429 quota limit.
