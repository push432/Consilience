# Champion Playbook — seat_02: Transport Phenomena & Low-Re Fluidics
**Candidate ID:** seat_02_C01 | **Matrix Coords:** P1_continuum_pde_stokes / S1_timescale_competition / C1_dimensionality_and_geometry | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Fick's laws, Smoluchowski diffusion-limited reaction rate
- Stokes equations, Scallop theorem, hydrodynamic interactions (Oseen/Rotne-Prager)
- Nernst-Planck-Poisson equations
- Taylor-Aris dispersion and boundary layer theory
- **Methodological Lens (Continuum Stokes & Advection-Diffusion PDEs):** Formulate transport from exact governing PDEs (Stokes equations, Fick/Smoluchowski advection-reaction-diffusion, Nernst-Planck-Poisson, Faxén/Brenner wall hydrodynamics) with explicit boundary conditions (no-slip, no-flux, absorbing, slip-velocity).


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Reynolds (Re)
- Peclet (Pe)
- Damkohler (Da)
- Schmidt (Sc)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Competing Transport Timescale Matrix):** Decompose every geometry into all competing timescales—momentum relaxation (tau_m), radial/axial diffusion (tau_rad, L^2/D), advection residence (L/U), reaction (1/k), and search MFPT—then identify the rate-limiting step.

- **Preferred Analytical & Computational Tools:** Stokes / Poiseuille velocity profiles, Reaction-diffusion linear stability (Turing), Faxén & Brenner wall-drag tensors, Timescale ratio table (Da, Pe, St), Rate-limiting resistance sum (1/k_eff), Geometry-specific prefactor verification
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Designing reciprocal micro-swimmers that cannot move at low Re
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Assuming well-mixed compartments when diffusion timescales exceed reaction timescales (Da >> 1)
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Ignoring Taylor dispersion or parabolic flow profiles in microchannels
- **Paradigm Guard:** Continuum PDEs break down when copy numbers drop to single molecules or when geometric features approach the Debye length or molecular radius.

- **Decomposition Guard:** Verify spatial entry lengths (L vs. L_Taylor): asymptotic dispersion formulas fail catastrophically at short channel lengths even when Pe is high.

- **Bias Guard (Strict 1D/2D/3D & Boundary-Condition Precision):** Enforce exact dimensional prefactors (4*pi*D*R vs. 4*D*a, 1/48 for circular vs. 1/210 for slit Taylor dispersion, Neumann vs. Dirichlet BCs) and never interchange radius a with diameter 2a or full width W with half-width W/2.
 (Always state the exact definition of Re or Pe (using a, 2a, D_h, or W) at the top of the derivation so downstream seats cannot misread the number.
)

- [Distilled] IF evaluating S2_T02 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S2_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S2_T01 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Surface adsorption and electric double-layer collapse -> seat_04
- Microfluidic chip fabrication and droplet generation -> seat_10

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
