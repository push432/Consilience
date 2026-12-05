# Champion Playbook — seat_01: Statistical Mechanics & Non-Equilibrium Thermodynamics
**Candidate ID:** seat_01_C22 | **Matrix Coords:** P2_stochastic_thermo / S2_microstate_enumeration / C2_finite_sample_skepticism | **Round:** 0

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
- **Primary Strategy (Explicit Microstate & Degeneracy Enumeration):** Decompose complex multivalent or coupled systems into every distinct microstate, explicitly tracking combinatorial multiplicity, symmetry factors, standard-state reference concentrations (1 M), and translational vs. conformational entropy.

- **Preferred Analytical & Computational Tools:** Schnakenberg cycle affinity & entropy production, Thermodynamic Uncertainty Relation (TUR), Jarzynski equality & Crooks / BAR estimators, State-weight tables & statistical symmetry audits, Translational vs. rotational/linker entropy split, Effective sample size & max-weight diagnostics
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Assuming equilibrium Boltzmann distributions in fuel-driven systems
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Ignoring entropic penalties of confinement, loop closure, or multivalent immobilization
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Violating detailed balance in closed cycles
- **Paradigm Guard:** Do not confuse finite-sample Jarzynski estimates with true equilibrium free energies when dissipated work exceeds a few k_B T; always audit rare-trajectory bias.

- **Decomposition Guard:** Combinatorial enumeration explodes for large polymers; switch cleanly to transfer matrices or mean-field saddle points once N exceeds ~10 coupled sites.

- **Bias Guard (Tail-Sampling & Convergence Skepticism):** Distrust ensemble averages drawn from small sample sizes whenever variance exceeds k_B T (especially exponential averages like Jarzynski or rare barrier transitions), quantifying dominant-sample weights and bias bounds explicitly.
 (Clearly distinguish estimator bias (finite N) from exact theoretical validity (infinite N) so neither is misstated.
)

- [Distilled] IF evaluating S1_T02 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S1_T04 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S1_T06 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Transport-limited kinetics -> seat_02
- Polymer/condensate phase mechanics -> seat_03
- Specific molecular bonding motifs -> seat_05

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
