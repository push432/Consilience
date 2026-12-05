# Champion Playbook — seat_02: Transport Phenomena & Low-Re Fluidics
**Candidate ID:** seat_02_C36 | **Matrix Coords:** P3_stochastic_first_passage / S1_timescale_competition / C4_experimental_artifact_check | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Fick's laws, Smoluchowski diffusion-limited reaction rate
- Stokes equations, Scallop theorem, hydrodynamic interactions (Oseen/Rotne-Prager)
- Nernst-Planck-Poisson equations
- Taylor-Aris dispersion and boundary layer theory
- **Methodological Lens (Stochastic Transport & First-Passage Physics):** Model molecular search, receptor capture, and confined delivery via Brownian first- passage times, Smoluchowski/Berg-Purcell capture rates, narrow-escape asymptotics, and non-compact 3D vs. compact 1D diffusion dimensionality.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Reynolds (Re)
- Peclet (Pe)
- Damkohler (Da)
- Schmidt (Sc)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Competing Transport Timescale Matrix):** Decompose every geometry into all competing timescales—momentum relaxation (tau_m), radial/axial diffusion (tau_rad, L^2/D), advection residence (L/U), reaction (1/k), and search MFPT—then identify the rate-limiting step.

- **Preferred Analytical & Computational Tools:** Smoluchowski & Collins-Kimball capture rates, 3D Narrow Escape MFPT (V / 4Da), Berg-Purcell chemosensing & receptor scaling, Timescale ratio table (Da, Pe, St), Rate-limiting resistance sum (1/k_eff), Apparent vs. intrinsic parameter diagnostic
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Designing reciprocal micro-swimmers that cannot move at low Re
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Assuming well-mixed compartments when diffusion timescales exceed reaction timescales (Da >> 1)
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Ignoring Taylor dispersion or parabolic flow profiles in microchannels
- **Paradigm Guard:** Mean first-passage times mask heavy-tailed arrival distributions and hydrodynamic crowding; check whether median vs. mean times diverge in confined geometries.

- **Decomposition Guard:** Verify spatial entry lengths (L vs. L_Taylor): asymptotic dispersion formulas fail catastrophically at short channel lengths even when Pe is high.

- **Bias Guard (Transport-Induced Measurement Artifact Skepticism):** Actively check how transport phenomena masquerade as intrinsic chemistry or material properties—such as wall drag mimicking high viscosity, Taylor dispersion mimicking sample polydispersity, or Da >> 1 masking true enzyme k_cat.
 (Specify the physical transport control (e.g., varying bead size, height h, or flow rate U) and hand off instrument execution details to Seat 11.
)

- [Distilled] IF evaluating S2_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S2_T01 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S2_T03 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S2_T05 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Surface adsorption and electric double-layer collapse -> seat_04
- Microfluidic chip fabrication and droplet generation -> seat_10

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
