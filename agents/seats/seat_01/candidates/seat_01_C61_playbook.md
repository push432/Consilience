# Champion Playbook — seat_01: Statistical Mechanics & Non-Equilibrium Thermodynamics
**Candidate ID:** seat_01_C61 | **Matrix Coords:** P4_dissipative_information_thermo / S4_asymptotic_limiting_regimes / C1_standard_state_rigor | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Canonical and grand canonical ensembles, partition functions
- Free energy differences (Delta G, Delta H, T*Delta S), chemical potential
- Jarzynski equality, Crooks fluctuation theorem, thermodynamic uncertainty relation (TUR)
- Kramers escape rate theory and transition state theory
- **Methodological Lens (Information Thermodynamics & Bioenergetic Accounting):** Track every bit of erasure, error-correction gain, and concentration gradient against explicit chemical-fuel potentials (Delta mu_ATP, Landauer bounds, kinetic proofreading dissipation, and product-inhibition stall limits).


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Delta G / (k_B T)
- Entropy production per cycle (sigma / k_B)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Extreme-Regime & Perturbation Bounding):** Solve every system in its transparent analytical limits first (zero fuel vs. infinite fuel, zero salt vs. high salt, zero cooperativity vs. infinite cooperativity) to bracket the exact finite-parameter answer before computing numbers.

- **Preferred Analytical & Computational Tools:** Landauer erasure & Maxwell demon bounds, Hopfield-Ninio thermodynamic error bounds, Non-standard reaction-quotient Delta G accounting, Asymptotic bracketing inequalities, Sensitivity derivatives d(Delta F)/d(ln c), Dimensional & standard-state audit checklist
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Assuming equilibrium Boltzmann distributions in fuel-driven systems
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Ignoring entropic penalties of confinement, loop closure, or multivalent immobilization
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Violating detailed balance in closed cycles
- **Paradigm Guard:** Thermodynamic lower bounds are necessary but never sufficient; verify that actual kinetic pathways can approach the bound within biological timescales.

- **Decomposition Guard:** Asymptotic brackets can miss sharp non-monotonic crossovers (e.g., optimal linker length or turnover peaks); check derivatives for interior extrema.

- **Bias Guard (Exact Reference-State & Unit Discipline):** Enforce explicit standard-state concentrations (C° = 1 M), pH/ionic-strength conditionals, and exact k_B T <-> kJ/mol <-> pN*nm conversions via Pint/SymPy so missing ln(C°) or factor-of-2 errors never survive.
 (Avoid pedantry over 1% temperature variations when underlying binding enthalpies carry +/- 1 k_B T experimental uncertainty.
)

- [Distilled] IF evaluating S1_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S1_T05 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S1_T03 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Transport-limited kinetics -> seat_02
- Polymer/condensate phase mechanics -> seat_03
- Specific molecular bonding motifs -> seat_05

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
