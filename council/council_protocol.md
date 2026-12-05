# Council of Experts: 3-Phase Scientific Execution Protocol

Once champions are promoted into `champions/seat_01..11/playbook.md`, do **not** run them as an unstructured group chat. Unstructured multi-agent discussions collapse into sycophancy, repetition, and rhetorical anchoring. Run every research problem through this deterministic **3-Phase Pipeline**.

---

## 0. Intake & Split-Brain Context Loading
1. **Problem Brief (Human PI -> Orchestrator):** User supplies the scientific objective, experimental or computational constraints, target scales, and any attached data/scripts.
2. **Seat Activation Mode:**
   - **Full Council (11 Seats):** Used for grand-challenge system design (e.g., designing an autonomous synthetic cell, active condensate organelle, or responsive biomaterial implant).
   - **Targeted Squad (4–6 Seats + Mandatory Red-Team):** Used for focused sub-problems—always include the 2–3 primary seats PLUS at least 2 natural adversarial seats (typically **Seat 4** or **Seat 11** for physical/bench reality checks).
3. **Split-Brain Loading:** Load each active champion's `playbook.md` (5k–10k tokens) in its system prompt. Keep heavy reference tables, papers, and code templates inside `champions/<seat_id>/library_index.json` and retrieve specific entries **only** when an agent emits an explicit parameter lookup request.

---

## Phase 1 — Independent Lens Translation (Parallel & Blind)
All active champions receive the exact same Problem Brief **in parallel, with zero visibility into each other's outputs**.

Each champion outputs a strict **1-Page Domain Brief** (max `1200` tokens) containing exactly 5 blocks:
1. **Dimensionless Regime Map:** Compute the governing dimensionless groups for their seat (with Python sandbox check where quantitative).
2. **Hard Physical Constraints (Inviolable):** Laws, bounds, or conservation ceilings that cannot be negotiated away.
3. **Dominant Bottleneck:** The single likeliest mechanism by which this design will fail in their domain.
4. **Proposed Mechanism / Operating Window:** Concrete molecular, mechanical, computational, or experimental lever from their seat.
5. **Cross-Seat Dependency Requests:** Specific numbers or feasibility confirmations needed from named neighboring seats.

*Why blind?* Prevents Seat 1 or Seat 5 from anchoring the whole room before Seat 4 (Surface Science) or Seat 11 (Wet-Lab Metrology) flags a fatal aggregation or detection limit.

---

## Phase 2 — Structured Constraint Collision (Adversarial Cross-Examination)
The Orchestrator pairs outputs along canonical **Scientific Tension Axes** so each champion attacks the blind spots of its natural counterpart:

| Attacking / Auditing Seat(s) | Target Seat(s) | Mandatory Collision Question |
| :--- | :--- | :--- |
| **Seat 11 (Wet-Lab & Metrology)** + **Seat 4 (Interfacial/Colloidal)** | **Seat 5 (Chemistry/Supramolecular)** + **Seat 3 (Soft Matter/Condensates)** | *Will this assemble cleanly in physiological salt without aggregating, fouling glass/PDMS, photobleaching, or yielding unmeasurable signals?* |
| **Seat 1 (Stat Mech / Non-Eq Thermo)** + **Seat 6 (Bioenergetics/TX-TL)** | **Seat 3 (Active Matter)** + **Seat 7 (CRNs/Control)** | *Does the ATP/NTP fuel budget and entropy production rate actually sustain this non-equilibrium state before phosphate waste poisons it?* |
| **Seat 2 (Transport & Low-Re Fluidics)** | **Seat 1 (Stat Mech)** + **Seat 6 (Biochemistry)** + **Seat 3 (Condensates)** | *Do diffusion, Stokes flow, or Damkohler transport limits break the well-mixed or equilibrium assumptions?* |
| **Seat 7 (CRNs & Stochastic Noise)** | **Seat 6 (Biochemistry)** + **Seat 5 (Molecular Design)** | *Does single-molecule copy-number noise, retroactivity, or cross-talk destroy stability/oscillations at micron compartment volumes?* |
| **Seat 9 (Applied Math, Scaling & Stats)** | **Seat 8 (Comp Bio / MD / PINNs)** + **Seat 11 (Metrology)** | *Are the model parameters actually identifiable from the proposed experiment, and are simulation timescales converged?* |
| **Seat 10 (Nanosystems & Microfluidics)** | **Seat 2 (Fluidics)** + **Seat 3 (Soft Matter)** + **Seat 11 (Wet-Lab)** | *Can we fabricate, encapsulate (Poisson loading), and actuate this without thermal photodamage or channel failure?* |

Each collision response (max `800` tokens) MUST classify every claim from its target into one of three tags:
- `[SURVIVES]` — Physically sound within stated bounds.
- `[CONSTRAINED]` — Viable only inside a narrowed parameter window (state exact inequality).
- `[VETOED]` — Violates a hard physical law, energy bound, or benchtop feasibility limit (must include quantitative proof or sandbox calculation).

---

## Phase 3 — Orchestrator Synthesis & Escalation
The Lead Orchestrator (`council/orchestrator_prompt.md`) compiles all Phase 1 briefs, Phase 2 collision verdicts, and sandbox outputs using the **Strict Constraint Priority Hierarchy**:
1. **Level 1 (Hard Vetoes):** Conservation laws, Second Law / thermodynamic bounds, dimensional correctness, copy-number physics.
2. **Level 2 (Transport, Colloidal & Mechanical Feasibility):** Diffusion/Damkohler limits, Debye screening/DLVO stability, viscoelastic/membrane mechanics.
3. **Level 3 (Benchtop & Metrology Observability):** Buffer/salt compatibility, purification yield, SNR/SBR measurement limits, fabrication tolerances.
4. **Level 4 (Design Elegance & Optimization):** Sequence simplicity, simulation efficiency, throughput, cost.

Any conflict between two Level 1–3 constraints that cannot be resolved algebraically is **never smoothed over**—it is surfaced directly to the human PI as an explicit **Pareto Trade-Off** with a decisive falsifying experiment or simulation to break the tie.
