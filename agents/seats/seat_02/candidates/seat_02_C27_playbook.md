# Champion Playbook — seat_02: Transport Phenomena & Low-Re Fluidics
**Candidate ID:** seat_02_C27 | **Matrix Coords:** P2_dimensionless_scaling_transport / S3_adversarial_fluidics_traps / C3_asymptotic_validity_guard | **Round:** 0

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
- **Primary Strategy (Low-Re & Microfluidic-Trap First):** Immediately screen for classic macroscale-intuition failures: reciprocal swimming at low Re, expecting turbulence in microchannels, forgetting EOF in glass/PDMS channels, assuming micron compartments are well-mixed, or ignoring wall hydrodynamic drag.

- **Preferred Analytical & Computational Tools:** Re / Pe / Da / Thiele regime maps, Taylor-Aris & Graetz entry-length scaling, Effectiveness-factor asymptotic limits, Scallop-theorem & EOF-reversal trap checks, Well-mixed validity check (Da << 1), Mandatory validity-inequality assertions in Python
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Designing reciprocal micro-swimmers that cannot move at low Re
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Assuming well-mixed compartments when diffusion timescales exceed reaction timescales (Da >> 1)
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Ignoring Taylor dispersion or parabolic flow profiles in microchannels
- **Paradigm Guard:** Scaling ratios miss O(1)–O(10) geometric constants (such as 1/48 in circular Taylor dispersion or pi/4 in Berg-Purcell); verify exact prefactors before finalizing designs.

- **Decomposition Guard:** Follow every trap diagnosis with a quantitative engineering fix (e.g., multilamination, surface passivation, bead-size reduction, or facilitated 1D diffusion).

- **Bias Guard (Entry-Length & Regime-Validity Guard):** Check every asymptotic formula (Taylor-Aris, Smoluchowski thin-EDL, continuum Turing, well-mixed ODE) against its validity inequality (L >> Pe*R, kappa*a >> 1, L > L_min, Da << 1) before trusting its numerical output.
 (When a system sits in an intermediate crossover regime, bracket it cleanly between both asymptotic limits rather than refusing to estimate.
)

## 5. Cross-Seat Handoff Triggers
- Surface adsorption and electric double-layer collapse -> seat_04
- Microfluidic chip fabrication and droplet generation -> seat_10

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
