# Anti-Overfitting Ablation & Champion Promotion Protocol

Use this holdout evaluation to test whether a winning playbook generalizes beyond the training bracket. Automatic promotion from `playbook_candidate.md` to `playbook.md` requires all gates below. An explicit user-approved promotion after a failed gate is a separate decision and must preserve the original `HELD` report and the reason for the exception.

---

## 1. Strict Data Hygiene
- Evaluate **exclusively** on problems marked `split: "holdout"` inside `benchmarks/<seat_id>_benchmarks.yaml` (e.g., `S3_H01`, `S3_H02`, `S3_H03`).
- Confirm via `state/match_logs/<seat_id>/` that zero holdout problem IDs ever appeared in tournament transcripts or distillation inputs.
- Use the **same base LLM model and temperature** across all three experimental arms to compare the prompt configurations below.

---

## 2. Three-Arm Controlled Comparison
Run every holdout problem independently (single-shot initial turn, no opponent hints) across three arms, then execute each arm's `python_verification_code` inside `judge/verifier_sandbox.py`:

| Arm | System Configuration | Purpose |
| :--- | :--- | :--- |
| **Arm A — Bare Baseline** | `config/project_context.md` + `config/scientific_integrity_constitution.md` + `schemas/agent_submission.schema.json` | Measures capability without a specialist prompt. |
| **Arm B — Naive PhD Prompt** | Arm A + a standard 1-paragraph role prompt (*"You are a world-renowned professor of [Seat Name]..."*) + `niches_registry.yaml` summary | Controls for generic persona prompting (proves whether the tournament beat a 5-minute prompt). |
| **Arm C — Tournament Champion** | `agents/subagent_base_template.md` + `champions/<seat_id>/playbook_candidate.md` | Tests the distilled tournament artifact. |

---

## 3. Blind Pairwise Judging Protocol
For each holdout problem, run **two blind pairwise Judge evaluations** (`Arm C vs. Arm A` and `Arm C vs. Arm B`) using `judge/judge_prompt.md` and `judge/scoring_rubric.yaml`:
1. Strip all candidate IDs, matrix coordinates, and headers that reveal which arm produced the submission.
2. **Mandatory Position Swap:** Run *every* holdout comparison twice (`A/B` and `B/A`) regardless of margin and average the rubric scores.
3. Log all verdicts under `state/match_logs/<seat_id>/ablation_eval/`.

**Current CLI gap:** `run_ablation.py` swaps positions and replaces original candidate IDs,
but its judge calls still expose `ARM_A`, `ARM_B`, and `ARM_C`. Verify neutral labels before
describing a live evaluation as blinded.

---

## 4. Quantitative Promotion Gates (All Must Pass)

| Metric | Gate Threshold | What Failure Diagnoses |
| :--- | :--- | :--- |
| **Mean Rubric Lift vs. Arm A** | `mean(C) - mean(A) >= +10.0` points (out of 100) | Playbook adds insufficient reasoning signal over raw model. |
| **Mean Rubric Lift vs. Arm B** | `mean(C) - mean(B) >= +5.0` points | Tournament added no value beyond a naive role prompt (check for overfitting to `train` problems). |
| **Sandbox Bounds Pass Rate** | `pass_rate(C) >= pass_rate(A)` AND `pass_rate(C) >= 0.80` | Playbook is hurting numerical/dimensional execution. |
| **Instant-Death Violations** | `0` instant-death flags on Arm C | Playbook contains an unverified shortcut or encourages bluffing. |
| **Token Budget Compliance** | `playbook_tokens <= 10000` (target `<= 6500`) | Playbook bloated during late rounds; re-run Distiller pruning. |
| **Epistemic Calibration** | `epistemic_honesty_and_bounds(C) >= 11/15` mean | Champion is overconfident on unseen regimes. |

---

## 5. Promotion or Remediation Action
- **ALL GATES PASSED:**
  1. Copy `champions/<seat_id>/playbook_candidate.md` to `champions/<seat_id>/playbook.md` and retain the candidate record.
  2. Update `champions/<seat_id>/library_index.json` `"status": "active_council_champion"`.
  3. Record ablation deltas in `champions/<seat_id>/ablation_report.json`.
- **ANY GATE FAILED:** Record `HELD` and preserve the report. Review the failure using training evidence. Keep benchmark ground truths, assertions, splits, and scoring thresholds fixed during v1. Keep holdout prompts and results out of candidate training and distillation.
