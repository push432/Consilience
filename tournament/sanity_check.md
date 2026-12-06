# Inter-Round Sanity Check & Audit Protocol

Review this protocol after **every completed round** before generating pairings for Round `r + 1`. The current CLI writes its automated results to `sanity_reports[]` in `state/<seat_id>_checkpoint.json`. The CLI checks playbook size and required sections, judge position and verbosity bias, quarantined-claim leaks, and code-faking flags. Record any additional review findings from the checks below in the seat's tournament log.

If ANY check returns `HALT_CRITICAL`, immediately set `checkpoint.status = "paused_sanity_flag"` and require human review before resuming.

---

## Check 1 — Playbook Bloat & Structural Integrity
- **Measure:** Token count and section header compliance across all active `playbook.md` files.
- **Thresholds:**
  - `PASS`: All playbooks `<= 7500` tokens and contain all 6 mandatory sections.
  - `WARN`: Any playbook between `7501` and `10000` tokens (trigger aggressive compression in next distillation).
  - `HALT_CRITICAL`: Any playbook `> 10000` tokens, missing a mandatory section, or containing raw conversational transcript text.

## Check 2 — Rule Contradiction & Seat-Boundary Drift
- **Measure:** Run an automated static/LLM consistency audit over each top-8 survivor's `playbook.md`.
- **Inspect for:**
  1. Direct logical contradictions without regime qualifiers (e.g., Rule A says "always assume well-mixed" while Rule B says "never assume well-mixed").
  2. Seat-boundary drift (more than 20% of rules belonging to a different seat's core scope without being placed in Section 5 `Cross-Seat Handoff Triggers`).
- **Thresholds:**
  - `PASS`: Zero unresolved contradictions; boundary drift `<= 20%`.
  - `HALT_CRITICAL`: Any unresolved physical contradiction or severe scope drift.

## Check 3 — Neutral Judge Bias Diagnostics
- **Measure:** Aggregate all `judge_verdict` files from the completed round:
  1. **Position Bias:** `position_a_win_rate = wins_by_A / non_draw_problem_verdicts`. The CLI applies the critical position threshold when at least six non-draw problem verdicts are available.
  2. **Verbosity Bias:** Pearson correlation `r` between `(tokens_A - tokens_B)` and `(score_A - score_B)`.
  3. **Swap Stability:** `swap_flip_rate = swapped_matches_that_flipped / total_swapped_matches`.
- **Thresholds:**
  - `PASS`: `0.35 <= position_a_win_rate <= 0.65`, `r <= 0.50`, `swap_flip_rate <= 0.15`.
  - `WARN`: `r` between `0.50` and `0.60`, or `swap_flip_rate` between `0.15` and `0.25`.
  - `HALT_CRITICAL`: `position_a_win_rate > 0.65` or `< 0.35`, OR `r > 0.60`, OR `swap_flip_rate > 0.25`.

## Check 4 — Hallucination Quarantine & Sandbox Integrity
- **Measure:**
  1. Cross-check all updated playbooks against the cumulative `rejected_claims` ledger from `state/match_logs/`.
  2. Track round-over-round `sandbox_pass_rate` and `sandbox_code_faking` incidence.
- **Thresholds:**
  - `PASS`: Zero leaked `rejected_claims`; `sandbox_code_faking == 0`; `sandbox_pass_rate` stable or increasing.
  - `WARN`: `sandbox_pass_rate` drops by more than `15%` compared to prior round.
  - `HALT_CRITICAL`: Any quarantined claim leaked into a playbook, or repeated `sandbox_code_faking` undetected by AST inspection.

## Check 5 — Population Diversity & Orthogonal Survival
- **Measure:**
  1. Compute pairwise cosine distance across embeddings of active playbooks (`mean_diversity = 1 - mean_cosine_similarity`).
  2. Count surviving representation across each axis of the `4 x 4 x 4` matrix (`paradigm`, `decomposition`, `bias`).
- **Thresholds:**
  - `PASS`: `mean_diversity >= 0.20` and at least 2 distinct values remain active on each of the 3 axes (in Rounds 1–3).
  - `WARN`: Only 1 value remains on one axis early in the tournament (inspect whether a benchmark trap unfairly favors one style over true physics).
  - `HALT_CRITICAL`: `mean_diversity < 0.15` before the final round (indicates premature diversity collapse / convergence to generic boilerplate).

---

## Recovery Playbook When Halted
Record the precise flag and checkpoint in the shared handoff and get human review before resuming. Use saved round evidence for diagnosis and preserve the original verdicts and protocol thresholds.

1. **Judge Bias Halt:** Inspect flipped matches in `state/match_logs/`, tighten ambiguous anchor language in `judge/scoring_rubric.yaml`, and re-judge the flagged round from saved transcripts (zero candidate re-generation cost).
2. **Playbook Bloat / Contradiction Halt:** Roll back the affected candidate's `playbook.md` to the previous round snapshot and re-run `tournament/distiller_prompt.md` with stricter compression.
3. **Diversity Collapse Halt:** Verify that `benchmarks/seat_*_benchmarks.yaml` covers multiple distinct sub-regimes of the niche rather than repeating one problem type.
