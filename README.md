# Consilience — Evolutionary Multi-Agent Scientific Council

An evolutionary multi-agent framework that generates, stress-tests, and distills 11 domain-expert AI agents through grounded adversarial tournaments, then orchestrates them as a multidisciplinary scientific council.

## Core Thesis
Expertise is not encyclopedic memorization—it is first-principles decomposition, rigorous constraint checking, and knowing which physical model or experimental tool applies. Instead of bloating system prompts with raw text, each domain champion is forged via a fact-checked tournament and distilled into a compact, high-density **Core Playbook (5k–10k tokens)** paired with an external **Reference Library**.

## Architecture Overview
1. **Orthogonal Seeding (4 × 4 × 4 Matrix):** Each of the 11 niches generates 64 structurally distinct candidate methodologies across three orthogonal axes (Theoretical Paradigm × Decomposition Strategy × Epistemic Bias).
2. **Grounded Tournament:** Candidates compete on verifiable, trap-laden domain benchmarks. A neutral Judge verifies math, units, and physical bounds inside an isolated Python/SymPy sandbox. Hallucination or conservation-law violation triggers instant defeat.
3. **Contrastive Knowledge Transfer:** When Candidate A defeats Candidate B, a Distiller extracts only the validated constraints or edge cases B caught that A missed, compressing them into crisp rules and pruning bloat after every round.
4. **3-Phase Council Execution:** On real research problems, all 11 champions execute independent Lens Translation, undergo structured Constraint Collision, and hand off surviving designs to a Lead Orchestrator.

## Repository Layout
```text
council_of_experts/
├── README.md
├── config/
│   ├── project_context.md        # Master scientific scope & epistemic constitution
│   ├── niches_registry.yaml      # Canonical 11-seat definitions & boundaries
│   └── tournament_config.yaml    # Bracket mode, Elo config, token & budget caps
├── schemas/
│   ├── agent_submission.schema.json
│   ├── judge_verdict.schema.json
│   └── checkpoint.schema.json
├── judge/                        # Milestone 2: Judge prompt, rubric, Python verifier
├── benchmarks/                   # Milestone 3–4: Ground-truth train/holdout problems
├── agents/                       # Milestone 3: Base template & 4x4x4 generator
├── tournament/                   # Milestone 2 & 4: Match protocol, distiller, runner
├── state/                        # Runtime checkpoints, cost ledger, match transcripts
├── validation/                   # Milestone 4: Champion vs. baseline ablation protocol
├── champions/                    # Distilled 5k–10k token playbooks & RAG indices
└── council/                      # Milestone 4: Multi-agent council orchestration
```

## Quickstart Workflow

1. Start with the [master prompt](MASTER_PROMPT.md) to sync with GitHub and identify the current step in [CHECKPOINT.md](CHECKPOINT.md).
2. Follow [AGENTS.md](AGENTS.md) and the [tournament runbook](.agents/skills/run-council-tournaments/SKILL.md) for preflight, isolated dry-runs, and live-spend approval.
3. Run one match at a time by default and review the [sanity checks](tournament/sanity_check.md) after every round.
4. Evaluate the champion against both baselines on the hidden holdout set using the [ablation protocol](validation/ablation_eval.md). Record the automated holdout result and any explicit promotion decision in the seat's tournament log.
5. Update the shared records and verify the milestone commit on GitHub before proceeding.
