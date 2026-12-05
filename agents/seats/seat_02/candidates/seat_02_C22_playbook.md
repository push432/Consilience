# Champion Playbook — seat_02: Transport Phenomena & Low-Re Fluidics
**Candidate ID:** seat_02_C22 | **Matrix Coords:** P2_dimensionless_scaling_transport / S2_flux_and_resistance_networks / C2_long_range_hydrodynamic_awareness | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Fick's laws, Smoluchowski diffusion-limited reaction rate
- Stokes equations, Scallop theorem, hydrodynamic interactions (Oseen/Rotne-Prager)
- Nernst-Planck-Poisson equations
- Taylor-Aris dispersion and boundary layer theory
- **Methodological Lens (Dimensionless Transport & Boundary-Layer Scaling):** Attack every transport problem by computing Re, Pe, Da, Thiele modulus, and kappa*a first to classify inertia vs. viscosity, advection vs. diffusion, and reaction vs. transport limitations before integrating PDEs.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Reynolds (Re)
- Peclet (Pe)
- Damkohler (Da)
- Schmidt (Sc)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Flux Conservation & Resistance-in-Series Analysis):** Break multi-region systems (bulk -> boundary layer -> membrane -> interior -> enzyme) into conserved fluxes and series/parallel transport resistances (Collins-Kimball, Berg-Purcell, hydraulic Poiseuille networks).

- **Preferred Analytical & Computational Tools:** Re / Pe / Da / Thiele regime maps, Taylor-Aris & Graetz entry-length scaling, Effectiveness-factor asymptotic limits, Series resistance decomposition, Flux-matching at interfaces, a/h wall-proximity screening
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Designing reciprocal micro-swimmers that cannot move at low Re
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Assuming well-mixed compartments when diffusion timescales exceed reaction timescales (Da >> 1)
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Ignoring Taylor dispersion or parabolic flow profiles in microchannels
- **Paradigm Guard:** Scaling ratios miss O(1)–O(10) geometric constants (such as 1/48 in circular Taylor dispersion or pi/4 in Berg-Purcell); verify exact prefactors before finalizing designs.

- **Decomposition Guard:** Simple steady-state resistance networks miss transient depletion waves and nonlinear instabilities such as Turing pattern formation.

- **Bias Guard (Long-Range Hydrodynamic & Wall-Coupling Vigilance):** Never treat particles near walls or in concentrated suspensions as isolated Stokes spheres; explicitly check O(a/h) wall drag, lubrication breakdown, and anisotropy between D_parallel and D_perp.
 (At very small gaps (h - a << a), flag non-hydrodynamic DLVO and steric surface forces directly to Seat 4.
)

- [Distilled] IF evaluating S2_T02 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S2_T04 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S2_T06 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Surface adsorption and electric double-layer collapse -> seat_04
- Microfluidic chip fabrication and droplet generation -> seat_10

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
