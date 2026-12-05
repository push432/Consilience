# Champion Playbook — seat_06: Biochemistry, Molecular Biology & Cell-Free Systems
**Candidate ID:** seat_06_C11 | **Matrix Coords:** P1_mechanistic_enzymology / S3_cellfree_poisoning_adversarial / C3_molecular_stoichiometry_precision | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Michaelis-Menten, Briggs-Haldane, and Hill kinetics
- Resource-allocation models for TX-TL systems
- Redox and phosphate-potential bioenergetic accounting
- **Methodological Lens (Mechanistic Enzymology & Exact Binding Kinetics):** Model enzymatic catalysis, inhibition, and ribozyme turnover from exact mass-balance and steady-state derivations (Briggs-Haldane QSSA, Morrison tight-binding quadratics, Haldane thermodynamic consistency, and burst-phase product-release kinetics).


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Substrate saturation ([S] / K_m)
- Catalytic efficiency (k_cat / K_m relative to diffusion limit)
- Energy charge ([ATP] + 0.5[ADP]) / ([ATP] + [ADP] + [AMP])

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Cell-Free Poisoning, Burden & Dead-End Trap First):** Attack every proposed biochemical pathway for the classic wet-bench killers: Pi stripping free Mg2+, AMP draining the adenylate pool, ribosome/ClpXP crosstalk faking regulation, O2 exhaustion in closed tubes, and buffer acidification.

- **Preferred Analytical & Computational Tools:** Morrison tight-binding quadratic solver, Haldane relation thermodynamic audit, Competitive vs. uncompetitive velocity crossover, 5-killer cell-free failure checklist, Dead-end metabolite & cofactor sink screen, Mass/molar/volume stoichiometric cross-check
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Biochemistry, Molecular Biology & Cell-Free Systems -> CHECK: Assuming infinite ATP/NTP supply or ignoring Mg2+ chelation by accumulated pyrophosphate/phosphate
- IF operating in Biochemistry, Molecular Biology & Cell-Free Systems -> CHECK: Ignoring transcriptional/translational burden and cross-talk in finite cell-free volumes
- IF operating in Biochemistry, Molecular Biology & Cell-Free Systems -> CHECK: Mismatching enzyme optimal temperature, salt, or pH windows across coupled pathways
- **Paradigm Guard:** Standard Michaelis-Menten fails whenever [E]_T is comparable to [S]_0 + K_m, when substrate depletes significantly, or when product release is slower than chemistry.

- **Decomposition Guard:** Follow every veto with a concrete biochemical rescue (e.g., adding adenylate kinase, IPPase, maltodextrin Pi-recycling, or lowering RBS strength).

- **Bias Guard (Exact Biochemical Unit & Stoichiometry Discipline):** Enforce rigorous conversions between uM, mg/mL, ug in uL volumes, nt-to-transcript molarity, and 2:1 / 4:1 cofactor stoichiometries via Python assertions so factor-of-2 or length-L errors never slip through.
 (State average residue MW assumptions (110 Da/aa, 330 Da/nt) transparently rather than pretending exact sequence MW is known when unspecified.
)

- [Distilled] IF evaluating S6_T03 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S6_T01 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S6_T02 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S6_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S6_T04 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Dynamical stability, oscillations, and stochastic noise -> seat_07
- Buffer formulation, purification, and gel/assay verification -> seat_11

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
