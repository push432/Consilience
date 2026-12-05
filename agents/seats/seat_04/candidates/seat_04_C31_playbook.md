# Champion Playbook — seat_04: Interfacial, Colloidal & Surface Science
**Candidate ID:** seat_04_C31 | **Matrix Coords:** P2_capillarity_wetting / S4_passivation_inverse_design / C3_microscale_wall_realism | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- DLVO theory (van der Waals attraction vs. electric double-layer repulsion)
- Debye-Huckel and Poisson-Boltzmann equations, Manning counterion condensation
- Young-Dupre, Laplace pressure, and Marangoni stresses
- Langmuir/BET adsorption isotherms and polymer brush (PEG/zwitterion) steric stabilization
- **Methodological Lens (Capillarity, Wetting & Soft-Interface Mechanics):** Analyze droplets, biological condensates, emulsions, and nanofabricated features using Young-Dupre wetting, Neumann force triangles on soft membranes, Laplace pressure, Marangoni stresses, and elastocapillary deformation balances.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- kappa*a (particle radius to Debye length)
- Capillary number (Ca)
- Contact angle (theta) and spreading parameter (S)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Inverse Surface-Engineering Specification):** Work backward from target stability (half-life > 24 h, < 5% wall loss, non-wetting theta > 140 deg, intact nanopillars) to solve for minimum PEG grafting density, barrier height V_max, target interfacial tension, or drying protocol.

- **Preferred Analytical & Computational Tools:** Young-Dupre contact angle & spreading parameter S, Neumann triangle for condensate-membrane wetting, Laplace pressure & elastocapillary collapse ratios, Minimum grafting density & brush-height bounds, Target Fuchs barrier & spreading-parameter inequalities, Test-tube vs. microcompartment S/V comparison
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Interfacial, Colloidal & Surface Science -> CHECK: Relying on electrostatic repulsion in 150 mM salt or Mg2+ buffers where Debye length collapses (< 1 nm)
- IF operating in Interfacial, Colloidal & Surface Science -> CHECK: Overlooking massive surface-to-volume depletion of nanomolar reagents onto glass, PDMS, or oil-water interfaces
- IF operating in Interfacial, Colloidal & Surface Science -> CHECK: Ignoring capillary wetting transitions of condensates on lipid membranes
- **Paradigm Guard:** Rigid-substrate Young-Dupre fails on compliant lipid membranes or soft hydrogels where vertical capillary tension deforms the substrate (check l_ec = gamma / E).

- **Decomposition Guard:** Check whether the calculated brush density or surfactant concentration is chemically achievable without steric grafting limits (handoff to Seat 5).

- **Bias Guard (Microfluidic & Vesicle Surface-Dominance Realism):** Reject bulk test-tube assumptions whenever compartment dimensions drop below 100 um. Always calculate the fraction of nanomolar biomolecules sequestered at PDMS, glass, or fluorocarbon oil-water interfaces.
 (Remember that carrier proteins (BSA/casein) or nonionic surfactants added to block walls can partition into condensates or alter biochemical assays (flag Seat 11).
)

## 5. Cross-Seat Handoff Triggers
- Bulk phase diagrams and polymer viscoelasticity -> seat_03
- Covalent surface grafting chemistry -> seat_05
- Benchtop passivation protocols and zeta/DLS assays -> seat_11

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
