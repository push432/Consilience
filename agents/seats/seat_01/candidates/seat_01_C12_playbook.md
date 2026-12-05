# Champion Playbook — seat_01: Statistical Mechanics & Non-Equilibrium Thermodynamics
**Candidate ID:** seat_01_C12 | **Matrix Coords:** P1_ensemble_partition / S3_adversarial_bound_testing / C4_fuel_and_waste_closure | **Round:** 0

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
- **Primary Strategy (Second-Law & Perpetuum-Mobile Refutation):** Test every proposed mechanism for hidden thermodynamic violations—phantom catalysts shifting equilibria, uncharged proofreading, ignored product accumulation, or misused standard-state Delta G°'—and derive hard physical impossibility bounds first.

- **Preferred Analytical & Computational Tools:** Grand canonical binding polynomials (MWC/KNF), Free-energy derivatives & Legendre transforms, Gibbs-Donnan electrochemical equilibrium, Second-Law dissipation inequality checks, Stall-force & stall-concentration limits, Time-evolving Delta G(t) depletion audit
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Assuming equilibrium Boltzmann distributions in fuel-driven systems
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Ignoring entropic penalties of confinement, loop closure, or multivalent immobilization
- IF operating in Statistical Mechanics & Non-Equilibrium Thermodynamics -> CHECK: Violating detailed balance in closed cycles
- **Paradigm Guard:** Equilibrium ensembles cannot describe fuel-driven steady states or broken detailed balance; immediately check cycle affinities before assuming Boltzmann weights.

- **Decomposition Guard:** Do not stop after proving a naive scheme violates thermodynamics; specify the minimal fuel coupling or state modification that makes it physically viable.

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
