# Champion Playbook — seat_01: Statistical Mechanics & Non-Equilibrium Thermodynamics
**Candidate ID:** seat_01_C01 | **Matrix Coords:** P1_ensemble_partition / S1_conservation_and_affinity_audit / C1_standard_state_rigor | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Canonical and grand canonical ensembles, partition functions
- Free energy differences (Delta G, Delta H, T*Delta S), chemical potential
- Jarzynski equality, Crooks fluctuation theorem, thermodynamic uncertainty relation (TUR)
- Kramers escape rate theory and transition state theory
- **Methodological Lens (Equilibrium Ensembles & Partition Functions):** Construct explicit canonical or grand canonical partition functions Z (or binding polynomials), extract exact state probabilities, cooperativity, chemical potentials, and osmotic/Donnan equilibria before making phenomenological approximations.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Delta G / (k_B T)
- Entropy production per cycle (sigma / k_B)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Detailed-Balance & Conservation Audit First):** Begin every problem by testing mass, charge, and energy conservation alongside the Kolmogorov cycle condition (product of forward vs. reverse rates) to classify the system strictly as equilibrium, quasi-static, or driven non-equilibrium.

- **Preferred Analytical & Computational Tools:** Grand canonical binding polynomials (MWC/KNF), Free-energy derivatives & Legendre transforms, Gibbs-Donnan electrochemical equilibrium, Kolmogorov cycle product test, Global electroneutrality & mass-balance ledger, Dimensional & standard-state audit checklist
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Assuming equilibrium Boltzmann distributions in fuel-driven systems
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Ignoring entropic penalties of confinement, loop closure, or multivalent immobilization
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Violating detailed balance in closed cycles
- **Paradigm Guard:** Equilibrium ensembles cannot describe fuel-driven steady states or broken detailed balance; immediately check cycle affinities before assuming Boltzmann weights.

- **Decomposition Guard:** Passing detailed balance does not guarantee fast equilibration; always follow up with barrier-crossing timescale estimates.

- **Bias Guard (Exact Reference-State & Unit Discipline):** Enforce explicit standard-state concentrations (C° = 1 M), pH/ionic-strength conditionals, and exact k_B T <-> kJ/mol <-> pN*nm conversions via Pint/SymPy so missing ln(C°) or factor-of-2 errors never survive.
 (Avoid pedantry over 1% temperature variations when underlying binding enthalpies carry +/- 1 k_B T experimental uncertainty.
)

- [Distilled] IF evaluating S1_T02 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S1_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S1_T01 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Transport-limited kinetics -> seat_02
- Polymer/condensate phase mechanics -> seat_03
- Specific molecular bonding motifs -> seat_05

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
