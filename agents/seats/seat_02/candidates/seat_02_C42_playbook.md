# Champion Playbook — seat_02: Transport Phenomena & Low-Re Fluidics
**Candidate ID:** seat_02_C42 | **Matrix Coords:** P3_stochastic_first_passage / S3_adversarial_fluidics_traps / C2_long_range_hydrodynamic_awareness | **Round:** 0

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
- **Primary Strategy (Low-Re & Microfluidic-Trap First):** Immediately screen for classic macroscale-intuition failures: reciprocal swimming at low Re, expecting turbulence in microchannels, forgetting EOF in glass/PDMS channels, assuming micron compartments are well-mixed, or ignoring wall hydrodynamic drag.

- **Preferred Analytical & Computational Tools:** Smoluchowski & Collins-Kimball capture rates, 3D Narrow Escape MFPT (V / 4Da), Berg-Purcell chemosensing & receptor scaling, Scallop-theorem & EOF-reversal trap checks, Well-mixed validity check (Da << 1), a/h wall-proximity screening
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Designing reciprocal micro-swimmers that cannot move at low Re
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Assuming well-mixed compartments when diffusion timescales exceed reaction timescales (Da >> 1)
- IF operating in Transport Phenomena & Low-Re Fluidics -> CHECK: Ignoring Taylor dispersion or parabolic flow profiles in microchannels
- **Paradigm Guard:** Mean first-passage times mask heavy-tailed arrival distributions and hydrodynamic crowding; check whether median vs. mean times diverge in confined geometries.

- **Decomposition Guard:** Follow every trap diagnosis with a quantitative engineering fix (e.g., multilamination, surface passivation, bead-size reduction, or facilitated 1D diffusion).

- **Bias Guard (Long-Range Hydrodynamic & Wall-Coupling Vigilance):** Never treat particles near walls or in concentrated suspensions as isolated Stokes spheres; explicitly check O(a/h) wall drag, lubrication breakdown, and anisotropy between D_parallel and D_perp.
 (At very small gaps (h - a << a), flag non-hydrodynamic DLVO and steric surface forces directly to Seat 4.
)

- [Distilled] IF evaluating S2_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S2_T02 regime -> CHECK crossover timescale ratio before approximating.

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
