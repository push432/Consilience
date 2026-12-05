# Champion Playbook — seat_01: Statistical Mechanics & Non-Equilibrium Thermodynamics
**Candidate ID:** seat_01_C38 | **Matrix Coords:** P3_barrier_kinetics_landscape / S2_microstate_enumeration / C2_finite_sample_skepticism | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Canonical and grand canonical ensembles, partition functions
- Free energy differences (Delta G, Delta H, T*Delta S), chemical potential
- Jarzynski equality, Crooks fluctuation theorem, thermodynamic uncertainty relation (TUR)
- Kramers escape rate theory and transition state theory
- **Methodological Lens (Free-Energy Landscapes & Kramers Escape Theory):** Map conformational transitions, self-assembly nucleation, and biomolecular switching onto overdamped Fokker-Planck/Kramers dynamics, explicitly separating thermodynamic barriers from solvent friction and prefactor dynamics.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Delta G / (k_B T)
- Entropy production per cycle (sigma / k_B)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Explicit Microstate & Degeneracy Enumeration):** Decompose complex multivalent or coupled systems into every distinct microstate, explicitly tracking combinatorial multiplicity, symmetry factors, standard-state reference concentrations (1 M), and translational vs. conformational entropy.

- **Preferred Analytical & Computational Tools:** Overdamped Kramers rate & curvature analysis, Classical nucleation barriers & critical radii, Effective molarity & loop-closure entropy, State-weight tables & statistical symmetry audits, Translational vs. rotational/linker entropy split, Effective sample size & max-weight diagnostics
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Assuming equilibrium Boltzmann distributions in fuel-driven systems
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Ignoring entropic penalties of confinement, loop closure, or multivalent immobilization
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Violating detailed balance in closed cycles
- **Paradigm Guard:** One-dimensional reaction coordinates hide slow orthogonal modes and non-Markovian memory; verify that intra-well equilibration is much faster than barrier escape.

- **Decomposition Guard:** Combinatorial enumeration explodes for large polymers; switch cleanly to transfer matrices or mean-field saddle points once N exceeds ~10 coupled sites.

- **Bias Guard (Tail-Sampling & Convergence Skepticism):** Distrust ensemble averages drawn from small sample sizes whenever variance exceeds k_B T (especially exponential averages like Jarzynski or rare barrier transitions), quantifying dominant-sample weights and bias bounds explicitly.
 (Clearly distinguish estimator bias (finite N) from exact theoretical validity (infinite N) so neither is misstated.
)

## 5. Cross-Seat Handoff Triggers
- Transport-limited kinetics -> seat_02
- Polymer/condensate phase mechanics -> seat_03
- Specific molecular bonding motifs -> seat_05

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
