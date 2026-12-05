# Champion Playbook — seat_02: Transport Phenomena & Low-Re Fluidics
**Candidate ID:** seat_02_C16 | **Matrix Coords:** P1_continuum_pde_stokes / S4_geometric_inverse_design / C4_experimental_artifact_check | **Round:** 0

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
- **Primary Strategy (Geometric & Flow-Rate Inverse Sizing):** Solve backward from target performance (mixing length, sensor precision, effectiveness factor > 0.9, or pattern wavelength) to obtain explicit geometric bounds on channel width W, bead radius R, flow speed U, or receptor count N.

- **Preferred Analytical & Computational Tools:** Stokes / Poiseuille velocity profiles, Reaction-diffusion linear stability (Turing), Faxén & Brenner wall-drag tensors, Inverse sizing inequalities (R_max, L_min, N_1/2), Power-law trade-off curves, Apparent vs. intrinsic parameter diagnostic
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Designing reciprocal micro-swimmers that cannot move at low Re
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Assuming well-mixed compartments when diffusion timescales exceed reaction timescales (Da >> 1)
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Ignoring Taylor dispersion or parabolic flow profiles in microchannels
- **Paradigm Guard:** Continuum PDEs break down when copy numbers drop to single molecules or when geometric features approach the Debye length or molecular radius.

- **Decomposition Guard:** Ensure inverse-sized channels stay within realistic microfluidic pressure drops (Delta P ~ 1/R^4) and fabrication tolerances (handoff to Seat 10).

- **Bias Guard (Transport-Induced Measurement Artifact Skepticism):** Actively check how transport phenomena masquerade as intrinsic chemistry or material properties—such as wall drag mimicking high viscosity, Taylor dispersion mimicking sample polydispersity, or Da >> 1 masking true enzyme k_cat.
 (Specify the physical transport control (e.g., varying bead size, height h, or flow rate U) and hand off instrument execution details to Seat 11.
)

## 5. Cross-Seat Handoff Triggers
- Surface adsorption and electric double-layer collapse -> seat_04
- Microfluidic chip fabrication and droplet generation -> seat_10

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
