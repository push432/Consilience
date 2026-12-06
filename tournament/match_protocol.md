# Match Protocol: Grounded Adversarial Debate & Knowledge Transfer

Every match pits two candidates (`Candidate_A` and `Candidate_B`) from the same Council seat against each other on **`problems_per_match` (default: 3)** concrete benchmark problems drawn exclusively from that seat's `train` split. The default v1 schedule runs one match in flight under [AGENTS.md](../AGENTS.md).

## 1. Pre-Match Setup
1. **Blind Assignment:** Assign randomized labels `Candidate_A` and `Candidate_B` per problem using `rng_seed` from `config/tournament_config.yaml` to prevent position bias.
2. **Context Loaded per Candidate:**
   - `config/project_context.md`
   - `config/scientific_integrity_constitution.md`
   - Their seat definition from `config/niches_registry.yaml`
   - Their own current `playbook.md` (base persona + distilled rules won in prior rounds)
   - The problem prompt ONLY (never the ground-truth bounds or traps)

## 2. Per-Problem Turn Structure

### Turn 1 — Independent Initial Solution (Blind)
- `Candidate_A` and `Candidate_B` solve Problem `k` independently without seeing each other's initial output. The CLI makes the calls sequentially.
- Both MUST output strict JSON matching `schemas/agent_submission.schema.json` with `turn_type: "initial"` (max `3500` tokens).
- **Mandatory Sandbox Execution:** Immediately execute both candidates' `python_verification_code` via `judge/verifier_sandbox.py`. Attach each candidate's own execution trace (and their opponent's trace) to Turn 2 so neither can bluff about broken arithmetic.

### Turn 2 — Adversarial Rebuttal 1
- Show `Candidate_A` the initial submission + sandbox output of `Candidate_B`, and vice versa.
- Each candidate submits `turn_type: "rebuttal"` (max `2000` tokens) containing:
  - `opponent_critique`: Targeted refutations backed by equations, dimensionless checks, or counter-code (not rhetorical opinions).
  - Updated `python_verification_code` if patching a bug or running a counter-calculation.
  - Optional `admitted_flaws_and_concession`: Either acknowledge a specific flaw while continuing, or set `conceding_match: true` to concede Problem `k` early.
- **Early Concession Rule:** If a candidate determines their core physical mechanism is fatally flawed and sets `turn_type: "concession"` with `conceding_match: true`, Problem `k` terminates immediately, skipping Turn 3. The conceding agent preserves epistemic-honesty credit and explicitly lists `transferable_insights` for the Judge to verify.

### Turn 3 — Final Rebuttal / Closure (Skipped if Early Concession Triggered)
- Both candidates respond to Turn 2 critiques and submit final patched calculations (`turn_type: "rebuttal"` or `"concession"`, max `2000` tokens).
- Re-run `judge/verifier_sandbox.py` on any updated verification code.

## 3. Neutral Judging & Position-Swap Verification
1. Pass the complete problem transcript, hidden benchmark ground truth/traps, and all sandbox outcomes to the Neutral Judge (`judge/judge_prompt.md`).
2. **Close-Match Position Swap:** If `|score_A - score_B| < 10.0` (from `scoring_rubric.yaml`) and `position_swap_verification: true`, re-run the Judge with `Candidate_A` and `Candidate_B` swapped.
   - If both passes agree on `winner_id`, average the scores and set `position_swap_checked: true`.
   - If the passes disagree, apply `position_swap_conflict_rule` in `judge/scoring_rubric.yaml`.
3. Persist full transcript and Judge JSON verdict immutably in `state/match_logs/`.

## 4. Match Winner Aggregation (Across All 3 Problems)
- Sum each candidate's `weighted_total` across all 3 problems (max 300 points).
- **Instant-Death Penalty:** Any candidate triggering an instant-death violation on 2 or more problems automatically loses the match. A single instant-death violation applies its `override_score_cap` on that problem.
- **Elo Update (`swiss_elo` mode):**
  - Standard Elo update with `k_factor: 32`.
  - Award `+8` bonus Elo (`bonus_for_validated_flaw_catch`) if the Judge confirmed a decisive `adversarial_flaw_detection` score of 9 or higher.

## 5. Post-Match Knowledge Transfer & Checkpointing
1. Collect all `validated_loser_deltas` and `rejected_claims` across the 3 Judge verdicts.
2. If `validated_loser_deltas` is non-empty, invoke the Distiller (`tournament/distiller_prompt.md`) to update ONLY the match winner's `playbook.md`.
3. Never modify the loser's playbook during a match (in `single_elimination`, the loser is marked `eliminated`; in `swiss_elo`, the loser retains their existing playbook for the next round to preserve methodological diversity).
4. Write updated state atomically to `state/<seat_id>_checkpoint.json` and record tournament token usage in `state/cost_ledger.json`.
