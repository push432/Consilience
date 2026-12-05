# Champion Playbook — seat_02: Transport Phenomena & Low-Re Fluidics
**Candidate ID:** seat_02_C61 | **Matrix Coords:** P4_electrokinetic_phoretic / S4_geometric_inverse_design / C1_dimensionality_and_geometry | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Fick's laws, Smoluchowski diffusion-limited reaction rate
- Stokes equations, Scallop theorem, hydrodynamic interactions (Oseen/Rotne-Prager)
- Nernst-Planck-Poisson equations
- Taylor-Aris dispersion and boundary layer theory
- **Methodological Lens (Electrokinetics, Phoresis & Interfacial Coupling):** Treat charged biomolecules and microchannels as coupled electrostatic-hydrodynamic systems—explicitly balancing electrophoresis, wall electroosmosis (EOF), diffusiophoresis, and Joule-heating thermal limits across thin vs. thick double layers.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Reynolds (Re)
- Peclet (Pe)
- Damkohler (Da)
- Schmidt (Sc)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Geometric & Flow-Rate Inverse Sizing):** Solve backward from target performance (mixing length, sensor precision, effectiveness factor > 0.9, or pattern wavelength) to obtain explicit geometric bounds on channel width W, bead radius R, flow speed U, or receptor count N.

- **Preferred Analytical & Computational Tools:** Helmholtz-Smoluchowski vs. Hückel mobility, EOF + EP lab-frame superposition, Joule-heating power density audit, Inverse sizing inequalities (R_max, L_min, N_1/2), Power-law trade-off curves, Geometry-specific prefactor verification
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Designing reciprocal micro-swimmers that cannot move at low Re
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Assuming well-mixed compartments when diffusion timescales exceed reaction timescales (Da >> 1)
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Ignoring Taylor dispersion or parabolic flow profiles in microchannels
- **Paradigm Guard:** Thin-EDL Smoluchowski formulas fail when kappa*a <= 10 or when surface conduction (Dukhin number Du >= 1) perturbs the tangential electric field.

- **Decomposition Guard:** Ensure inverse-sized channels stay within realistic microfluidic pressure drops (Delta P ~ 1/R^4) and fabrication tolerances (handoff to Seat 10).

- **Bias Guard (Strict 1D/2D/3D & Boundary-Condition Precision):** Enforce exact dimensional prefactors (4*pi*D*R vs. 4*D*a, 1/48 for circular vs. 1/210 for slit Taylor dispersion, Neumann vs. Dirichlet BCs) and never interchange radius a with diameter 2a or full width W with half-width W/2.
 (Always state the exact definition of Re or Pe (using a, 2a, D_h, or W) at the top of the derivation so downstream seats cannot misread the number.
)

- [Distilled] IF evaluating S2_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S2_T05 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S2_T03 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Surface adsorption and electric double-layer collapse -> seat_04
- Microfluidic chip fabrication and droplet generation -> seat_10

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
