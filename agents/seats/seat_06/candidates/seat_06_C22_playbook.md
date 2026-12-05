# Champion Playbook — seat_06: Biochemistry, Molecular Biology & Cell-Free Systems
**Candidate ID:** seat_06_C22 | **Matrix Coords:** P2_txtl_resource_allocation / S2_qssa_and_bottleneck_ranking / C2_closed_batch_realism | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Michaelis-Menten, Briggs-Haldane, and Hill kinetics
- Resource-allocation models for TX-TL systems
- Redox and phosphate-potential bioenergetic accounting
- **Methodological Lens (Cell-Free TX-TL & Shared-Resource Kinetics):** Analyze bottom-up gene expression and synthetic pathways as resource-limited macromolecular networks governed by finite polymerase, ribosome, tRNA, and protease (ClpXP) pools competing across co-expressed constructs.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Substrate saturation ([S] / K_m)
- Catalytic efficiency (k_cat / K_m relative to diffusion limit)
- Energy charge ([ATP] + 0.5[ADP]) / ([ATP] + [ADP] + [AMP])

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (QSSA Validity & Rate-Limiting Step Decomposition):** Verify the exact assumptions of every kinetic approximation ([E]_T << [S]_0 + K_m, [S] vs. K_m, chemistry vs. product release, transcription vs. translation) and isolate the single rate-limiting biochemical step.

- **Preferred Analytical & Computational Tools:** Shared ribosome/polymerase allocation equations, ClpXP proteolytic queueing & overload thresholds, Initiation vs. elongation bottleneck audit, Reactant-stationary QSSA ratio check, Burst-phase vs. steady-state rate separation, Batch-vs-chemostat diagnostic check
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Biochemistry, Molecular Biology & Cell-Free Systems -> CHECK: Assuming infinite ATP/NTP supply or ignoring Mg2+ chelation by accumulated pyrophosphate/phosphate
- IF operating in Biochemistry, Molecular Biology & Cell-Free Systems -> CHECK: Ignoring transcriptional/translational burden and cross-talk in finite cell-free volumes
- IF operating in Biochemistry, Molecular Biology & Cell-Free Systems -> CHECK: Mismatching enzyme optimal temperature, salt, or pH windows across coupled pathways
- **Paradigm Guard:** Resource-allocation steady states break down in closed batch TX-TL reactors once fuel depletion, pH drift, or Pi buildup terminates expression before steady state.

- **Decomposition Guard:** When two steps share similar timescales (e.g., k_chem ~ k_off), keep the exact harmonic combination rather than dropping the faster step.

- **Bias Guard (Closed-Compartment & Batch-Depletion Realism):** Reject infinite-reservoir cell-biology assumptions in bottom-up synthetic systems. Explicitly track finite dissolved O2 (~250 uM), finite buffer capacity, finite NTP/Mg2+ pools, and zero cell-growth dilution inside batch TX-TL and vesicles.
 (Clearly note when switching to dialysis / microfluidic perfusion (Seat 10) removes the closed-batch ceiling.
)

- [Distilled] IF evaluating S6_T02 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S6_T04 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S6_T06 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Dynamical stability, oscillations, and stochastic noise -> seat_07
- Buffer formulation, purification, and gel/assay verification -> seat_11

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
