# Champion Playbook — seat_01: Statistical Mechanics & Non-Equilibrium Thermodynamics
**Candidate ID:** seat_01_C48 | **Matrix Coords:** P3_barrier_kinetics_landscape / S4_asymptotic_limiting_regimes / C4_fuel_and_waste_closure | **Round:** 0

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
- **Primary Strategy (Extreme-Regime & Perturbation Bounding):** Solve every system in its transparent analytical limits first (zero fuel vs. infinite fuel, zero salt vs. high salt, zero cooperativity vs. infinite cooperativity) to bracket the exact finite-parameter answer before computing numbers.

- **Preferred Analytical & Computational Tools:** Overdamped Kramers rate & curvature analysis, Classical nucleation barriers & critical radii, Effective molarity & loop-closure entropy, Asymptotic bracketing inequalities, Sensitivity derivatives d(Delta F)/d(ln c), Time-evolving Delta G(t) depletion audit
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Assuming equilibrium Boltzmann distributions in fuel-driven systems
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Ignoring entropic penalties of confinement, loop closure, or multivalent immobilization
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Violating detailed balance in closed cycles
- **Paradigm Guard:** One-dimensional reaction coordinates hide slow orthogonal modes and non-Markovian memory; verify that intra-well equilibration is much faster than barrier escape.

- **Decomposition Guard:** Asymptotic brackets can miss sharp non-monotonic crossovers (e.g., optimal linker length or turnover peaks); check derivatives for interior extrema.

- **Bias Guard (Closed-Compartment Bioenergetic Closure):** Refuse to assume infinite chemical fuel reservoirs in synthetic cells. Track fuel depletion, waste buildup (ADP, P_i, PPi), and osmotic stress inside finite volumes over realistic experimental durations.
 (Flag detailed enzyme regeneration kinetics to Seat 6 and membrane mechanics to Seat 3 once the thermodynamic stall boundary is established.
)

## 5. Cross-Seat Handoff Triggers
- Transport-limited kinetics -> seat_02
- Polymer/condensate phase mechanics -> seat_03
- Specific molecular bonding motifs -> seat_05

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
