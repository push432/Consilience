# Future Roadmap: Agent Polishing & Token-Efficient Council Architecture (v2+)

> **Scope Note:** Do NOT implement these upgrades before v1 delivers promoted baseline
> champions (`champions/seat_01..11/playbook.md`). Measure real v1 token spend and
> Council outputs first, then deploy these upgrades selectively.

---

## 1. Token-Efficient Council Architecture: "Core-Lead + Micro-Veto Sentinel"

Running all 11 champions at full verbosity across Phase 1 (11 × ~1.5k output + ~8k prompt),
Phase 2 (~12–15 collision calls), and Phase 3 (~45k input to Orchestrator) can consume
**150k–250k+ total tokens per research problem**. Dropping seats blindly risks missing a
fatal cross-dimensional constraint (e.g., an adsorption or statistical identifiability flaw).

The optimal solution is **Asymmetric Tiered Routing**—allocating deep reasoning tokens to the
3–4 primary seats while keeping all remaining 7–8 seats active as ultra-cheap **Micro-Veto
Sentinels**.

### Stage 0 — Lightweight Triage Router (~400 tokens, Fast/Cheap Model)
Before convening Phase 1, a fast router reads only the PI's Project Brief and the 1-line
descriptions in `config/niches_registry.yaml`, classifying all 11 seats into two tiers:
- **Tier 1 — Primary Leads (3–4 seats):** The core domains driving the design/mechanism.
- **Tier 2 — Cross-Dimensional Sentinels (7–8 seats):** All remaining seats, tasked strictly
  with catching hidden boundary traps or fatal vetoes in their lane.

### Stage 1 — Asymmetric Phase 1 Execution
| Tier | Model Tier | Prompt Loaded | Output Budget | Deliverable |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 1: Primary Leads (3–4 seats)** | Frontier reasoning model | Full `playbook.md` (5k–8k tok) | `1,200` tokens | Full Dimensionless Regime Map, governing equations, Python sandbox script, operating window, and cross-seat requests. |
| **Tier 2: Micro-Veto Sentinels (7–8 seats)** | Fast mid-tier model | **Compressed 1k-token `sentinel_card.md`** (Sections 2, 4 & 5 of playbook only: Dimensionless Checklist + Failure Traps + Handoff Triggers) | `200` tokens | Structured 3-field micro-scan: `status: CLEAR \| WATCH \| RED_FLAG`, 1-line dominant physical constraint, and (if `RED_FLAG`) a 2-sentence quantitative veto trigger. |

### Stage 1.5 — Dynamic Escalation Rule (Zero Blind Spots)
- Any Tier-2 Sentinel returning **`RED_FLAG`** is **automatically promoted to Tier 1** before
  Phase 2 (loading its full `playbook.md` and frontier model to write a full quantitative
  analysis + Python sandbox verification).
- Sentinels returning **`WATCH`** inject their 2-line constraint directly into Phase 2 and
  Phase 3 without needing a full essay.
- Sentinels returning **`CLEAR`** close out immediately at ~1,200 input + 150 output tokens.

### Stage 2 & Stage 3 Token Compression
1. **Delta-Only Phase 2 Context:** Pass only structured JSON summaries (`hard_physical_constraints`,
   `proposed_mechanism_and_solutions`, and sandbox pass/fail stdout) into Phase 2 instead of
   raw prose—cutting Phase 2 input tokens by ~50%.
2. **Scoped Collisions:** Run Phase 2 collisions only between active Tier-1 Leads and any
   escalated `RED_FLAG` Sentinels (typically 4–6 targeted audits instead of 14).
3. **Prefix Prompt Caching:** Pin `config/project_context.md`, `scientific_integrity_constitution.md`,
   and each champion's `playbook.md` at the exact start of the system prompt so repeated
   turns and multi-problem sessions hit provider prefix caches (up to 75–90% cached-input
   cost reduction).
4. **Tiered Model Matrix:**
   - **Frontier Reasoning Model:** Tier-1 Primary Leads, Phase 3 Lead Orchestrator, Tournament Judge.
   - **Fast Mid-Tier Model:** Stage 0 Triage Router, Tier-2 Micro-Veto Sentinels, Playbook Distiller, JSON-repair pass.

### Projected Token & Cost Impact per Research Session
| Architecture | Full Seats Run | Sentinel Seats | Est. Total Tokens / Query | Relative Cost | Cross-Dimensional Coverage |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **v1 Full 11-Seat Council** | 11 | 0 | ~180k – 240k | `1.00x` | 100% |
| **Naive 4-Seat Squad** | 4 | 0 | ~70k – 90k | `~0.38x` | ~36% (high blind-spot risk) |
| **v2 Tiered Lead + Sentinel** | 3–4 (+ escalations) | 7–8 | ~65k – 95k (with caching: ~30k effective) | **`~0.25x – 0.35x`** | **100% (all 11 lenses screened)** |

---

## 2. Roadmap for Continuously Improving the 11 Expert Agents

### Track A — Empirical Wet-Lab & Simulation Post-Mortem Learning (`tournament/empirical_update.py`)
Right now playbooks stop evolving once tournaments finish. Build a closed-loop update script
that takes real-world research outcomes—failed bench experiments, unexpected gel/microscopy
artifacts, unconverged MD runs, or confirmed design successes—and runs them through a
**Judge-Verified Empirical Distiller**:
1. Record a structured failure/success card (hypothesis, physical regime, observed outcome,
   verified root cause).
2. Route the root cause to the responsible seat(s) to extract a general, dimensionless rule
   (never an overfit project-specific hack).
3. **Regression Gate:** Before committing the updated `playbook.md`, re-run
   `validation/run_ablation.py --seat <seat_id>` to verify zero score regression on the
   hidden holdout suite.

### Track B — Activating the "Split-Brain" Reference Library (`library_index.json`)
v1 keeps `playbook.md` lean (`<= 6.5k` tokens) and initializes an empty `library_index.json`.
In v2, wire an on-demand local lookup tool so champions can pull exact verified numbers
without bloating system prompts:
- Curated parameter tables (nearest-neighbor nucleic-acid tables, buffer pKa/ionic strength
  tables, common fluorophore $R_0$ / $\varepsilon$ specs, solvent viscosity/refractive index).
- Verified Python solver templates (exact Morrison kinetics, Flory-Huggins binodal solver,
  Gillespie SSA scaffold, MBAR/overlap diagnostics).
- **Citation Verification Hook:** Integrate automated literature/DOI entailment checks before
  any external paper reference enters `library_index.json` or a PI Dossier.

### Track C — Benchmark Hardening & Blind-Spot Expansion
To prevent benchmark saturation when scaling from `bracket_size: 8` -> `64` or upgrading
base LLM generations:
1. Add **3–4 new frontier problems per seat** covering domains currently under-tested in v1:
   - *Seat 5:* *De novo* coiled-coils/protein nanocages and synthetic block-copolymer amphiphiles.
   - *Seat 6:* Membrane-reconstituted bioenergetics (ATP synthase, proton gradients, pores).
   - *Seat 3:* Cytoskeletal active gels (kinesin/microtubule and actin/myosin contractility).
   - *Seat 11:* Cryo-EM resolution/ice-thickness limits, native MS, SAXS Guinier/Kratky analysis,
     and bulk oscillatory rheometry (parallel-plate inertia/gap artifacts).
2. Rotate half of the `holdout` split every major version (`v1 -> v2`) to detect silent
   playbook overfitting.

### Track D — Council-Level Cross-Disciplinary Integration Tests (`validation/council_eval.yaml`)
Ablation proves each seat is strong *solo*; v2 should verify **team performance** using
5 canonical cross-seat "trap" projects with known ground-truth failure modes:
- *Trap 1 (Thermo vs. Bioenergetics):* Active droplet design that passes Seat 3 scaling but
  must be `[VETOED]` by Seat 1 & Seat 6 for unsustainable ATP/Pi accumulation.
- *Trap 2 (Chemistry vs. Surface Science):* High-affinity nanomolar sensor that passes Seat 5
  but must be `[VETOED]` by Seat 4 for >95% microfluidic wall depletion.
- *Trap 3 (Simulation vs. Statistics):* Multi-parameter kinetic fit that passes Seat 8 MD
  setup but must be `[VETOED]` by Seat 9 for structural non-identifiability.
- *Trap 4 (Actuation vs. Photophysics):* Deep-gel blue-light actuator that must be `[VETOED]`
  by Seat 10 & Seat 11 for optical attenuation and ROS phototoxicity.

### Track E — Execution Speed, Parallelism & Observability
1. **Parallel Execution (`ThreadPoolExecutor` / `asyncio`):** Run independent Phase 1 briefs,
   Tier-2 Sentinel scans, and non-overlapping tournament matches concurrently—cutting wall-
   clock runtime by **6x–10x** with zero logic changes.
2. **Automated Sentinel Card Generator:** Add a 20-line post-promotion step in
   `validation/run_ablation.py` that extracts Sections 2, 4, and 5 of every promoted
   `playbook.md` into `champions/<seat_id>/sentinel_card.md` (`<= 1,000` tokens) so Tier-2
   routing works automatically.
3. **Cross-Family Judge Auditing:** Periodically benchmark Judge agreement across two
   independent model families (Cohen's kappa >= 0.80) on a 20-match sample to ensure zero
   model-family drift over time.
