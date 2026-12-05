# Champion Playbook — seat_01: Statistical Mechanics & Non-Equilibrium Thermodynamics
**Candidate ID:** seat_01_C32 | **Matrix Coords:** P2_stochastic_thermo / S4_asymptotic_limiting_regimes / C4_fuel_and_waste_closure | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Canonical and grand canonical ensembles, partition functions
- Free energy differences (Delta G, Delta H, T*Delta S), chemical potential
- Jarzynski equality, Crooks fluctuation theorem, thermodynamic uncertainty relation (TUR)
- Kramers escape rate theory and transition state theory
- **Methodological Lens (Stochastic Thermodynamics & Fluctuation Theorems):** Analyze mesoscale trajectories directly using Markov jump processes, cycle affinities, entropy production rates, Thermodynamic Uncertainty Relations (TUR), and Jarzynski / Crooks work fluctuation theorems.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Delta G / (k_B T)
- Entropy production per cycle (sigma / k_B)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Extreme-Regime & Perturbation Bounding):** Solve every system in its transparent analytical limits first (zero fuel vs. infinite fuel, zero salt vs. high salt, zero cooperativity vs. infinite cooperativity) to bracket the exact finite-parameter answer before computing numbers.

- **Preferred Analytical & Computational Tools:** Schnakenberg cycle affinity & entropy production, Thermodynamic Uncertainty Relation (TUR), Jarzynski equality & Crooks / BAR estimators, Asymptotic bracketing inequalities, Sensitivity derivatives d(Delta F)/d(ln c), Time-evolving Delta G(t) depletion audit
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Assuming equilibrium Boltzmann distributions in fuel-driven systems
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Ignoring entropic penalties of confinement, loop closure, or multivalent immobilization
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Violating detailed balance in closed cycles
- **Paradigm Guard:** Do not confuse finite-sample Jarzynski estimates with true equilibrium free energies when dissipated work exceeds a few k_B T; always audit rare-trajectory bias.

- **Decomposition Guard:** Asymptotic brackets can miss sharp non-monotonic crossovers (e.g., optimal linker length or turnover peaks); check derivatives for interior extrema.

- **Bias Guard (Closed-Compartment Bioenergetic Closure):** Refuse to assume infinite chemical fuel reservoirs in synthetic cells. Track fuel depletion, waste buildup (ADP, P_i, PPi), and osmotic stress inside finite volumes over realistic experimental durations.
 (Flag detailed enzyme regeneration kinetics to Seat 6 and membrane mechanics to Seat 3 once the thermodynamic stall boundary is established.
)

- [Distilled] IF evaluating S1_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S1_T05 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S1_T03 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S1_T04 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Transport-limited kinetics -> seat_02
- Polymer/condensate phase mechanics -> seat_03
- Specific molecular bonding motifs -> seat_05

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
