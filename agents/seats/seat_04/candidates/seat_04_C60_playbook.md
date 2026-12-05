# Champion Playbook — seat_04: Interfacial, Colloidal & Surface Science
**Candidate ID:** seat_04_C60 | **Matrix Coords:** P4_amphiphilic_biointerface / S3_fouling_and_collapse_adversarial / C4_observable_interface_controls | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- DLVO theory (van der Waals attraction vs. electric double-layer repulsion)
- Debye-Huckel and Poisson-Boltzmann equations, Manning counterion condensation
- Young-Dupre, Laplace pressure, and Marangoni stresses
- Langmuir/BET adsorption isotherms and polymer brush (PEG/zwitterion) steric stabilization
- **Methodological Lens (Amphiphilic Self-Assembly & Bio-Interface Engineering):** Connect molecular amphiphile geometry, surfactant interfacial activity, and zwitterionic/PEG surface chemistry directly to emulsion stability, vesicle formation, and biological compatibility at oil-water, solid-water, and condensate interfaces.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- kappa*a (particle radius to Debye length)
- Capillary number (Ca)
- Contact angle (theta) and spreading parameter (S)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Aggregation, Fouling & Wetting-Trap First):** Interrogate every design immediately for the four classic nanoscale surface killers: physiological-salt DLVO collapse, nanomolar wall depletion, bare-glass condensate pancaking, and drying-induced capillary collapse.

- **Preferred Analytical & Computational Tools:** Mole-fraction CMC free-energy accounting, Packing parameter P = v / (a_0 * l_c) transitions, Pickering & surfactant interfacial stabilization, 4-killer nanoscale interface checklist, Ionic-strength stress test (10 mM vs. 150 mM + Mg2+), Electrostatic vs. steric stabilization test matrix
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Interfacial, Colloidal & Surface Science -> CHECK: Relying on electrostatic repulsion in 150 mM salt or Mg2+ buffers where Debye length collapses (< 1 nm)
- IF operating in Interfacial, Colloidal & Surface Science -> CHECK: Overlooking massive surface-to-volume depletion of nanomolar reagents onto glass, PDMS, or oil-water interfaces
- IF operating in Interfacial, Colloidal & Surface Science -> CHECK: Ignoring capillary wetting transitions of condensates on lipid membranes
- **Paradigm Guard:** Do not assume surfactants are biologically inert; check whether free surfactant monomers above/below CMC solubilize lipid membranes or denature enzymes.

- **Decomposition Guard:** Always follow a surface-failure veto with a quantitative passivation, brush-density, or drying countermeasure.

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
