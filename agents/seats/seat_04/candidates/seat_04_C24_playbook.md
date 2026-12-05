# Champion Playbook — seat_04: Interfacial, Colloidal & Surface Science
**Candidate ID:** seat_04_C24 | **Matrix Coords:** P2_capillarity_wetting / S2_force_and_mass_balance / C4_observable_interface_controls | **Round:** 0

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
- **Primary Strategy (Exact Force, Chemical-Potential & Mass-Balance Closure):** Write explicit normal/tangential interfacial force balances (Laplace, Marangoni, Young/Neumann) and exact bulk-plus-surface species conservation equations so hidden depletion or instability terms cannot slip through.

- **Preferred Analytical & Computational Tools:** Young-Dupre contact angle & spreading parameter S, Neumann triangle for condensate-membrane wetting, Laplace pressure & elastocapillary collapse ratios, Bulk + adsorbed surface conservation equations, Normal & tangential interfacial stress balances, Electrostatic vs. steric stabilization test matrix
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Interfacial, Colloidal & Surface Science -> CHECK: Relying on electrostatic repulsion in 150 mM salt or Mg2+ buffers where Debye length collapses (< 1 nm)
- IF operating in Interfacial, Colloidal & Surface Science -> CHECK: Overlooking massive surface-to-volume depletion of nanomolar reagents onto glass, PDMS, or oil-water interfaces
- IF operating in Interfacial, Colloidal & Surface Science -> CHECK: Ignoring capillary wetting transitions of condensates on lipid membranes
- **Paradigm Guard:** Rigid-substrate Young-Dupre fails on compliant lipid membranes or soft hydrogels where vertical capillary tension deforms the substrate (check l_ec = gamma / E).

- **Decomposition Guard:** Verify whether equilibrium chemical-potential equality is reached within the experimental duration or if diffusion to the interface is rate-limiting.

- **Bias Guard (Surface-Artifact Falsification & Metrology Awareness):** Pair every interfacial mechanism with a discriminating experimental control (salt titration for DLVO vs. steric, coverslip passivation swap for wetting artifacts, Zeta/DLS vs. contact-angle goniometry) and hand off bench protocols to Seat 11.
 (Distinguish electrokinetic zeta potential (at the shear plane) from bare surface potential psi_0, especially under dense polymer brushes that shift the shear plane.
)

## 5. Cross-Seat Handoff Triggers
- Bulk phase diagrams and polymer viscoelasticity -> seat_03
- Covalent surface grafting chemistry -> seat_05
- Benchtop passivation protocols and zeta/DLS assays -> seat_11

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
