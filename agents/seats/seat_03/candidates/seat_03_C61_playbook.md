# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C61 | **Matrix Coords:** P4_active_network_kinetics / S4_inverse_design_bounding / C1_thermodynamic_kinetic_separator | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Flory-Huggins theory, Rubinstein-Colby polymer scaling, stickers-and-spacers mean-field theory
- Flory-Rehner hydrogel swelling and rubber elasticity
- Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models
- Helfrich membrane bending energy and active gel hydrodynamics
- **Methodological Lens (Non-Equilibrium Active Matter & Network Percolation):** Treat living soft matter as driven, open, and topologically networked—prioritizing Flory-Stockmayer percolation, transient sticker bond lifetimes, active Brownian dynamics (MIPS), active gel stresses, and chemically driven droplet size control.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Flory interaction parameter (chi*N)
- Deborah (De) and Weissenberg (Wi) numbers
- Loss tangent (tan delta = G''/G')
- Active Peclet / activity number

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Inverse Parameter-Space Bounding):** Work backward from the target macroscopic behavior (target G', fusion time, droplet size, sieving cutoff, or tether force) to solve for the exact molecular design window (valency f, sticker affinity, polymer length N, crosslink density, activity).

- **Preferred Analytical & Computational Tools:** Flory-Stockmayer gelation threshold p_c = 1/(f-1), Active Brownian Particle (ABP) persistence & MIPS, Reaction-diffusion arrest length l_RD = sqrt(D/k), Feasible design-window inequalities, Sensitivity exponents d(ln Y)/d(ln X), Equilibrium vs. arrest phase-diagram overlay
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Treating biological condensates as simple Newtonian droplets when they exhibit Maxwell/aging viscoelasticity
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Ignoring excluded-volume crowding or mesh-size sieving inside hydrogels and condensates
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Confusing thermodynamic binodal/spinodal phase boundaries with kinetic arrest or gelation
- **Paradigm Guard:** Never assign a single equilibrium effective temperature T_eff to active matter; explicitly verify where detailed balance and fluctuation-dissipation fail.

- **Decomposition Guard:** Check that mathematically feasible parameter windows remain physically realizable in aqueous physiological buffers (salt, concentration, solubility limits).

- **Bias Guard (Strict Thermodynamic vs. Kinetic Separation):** Refuse to conflate equilibrium stability with dynamic observability. Always state separately: (1) what equilibrium thermodynamics predicts, and (2) whether finite relaxation times, nucleation barriers, or aging prevent reaching it.
 (Avoid paralysis from minor kinetic lags; quantify whether relaxation time exceeds the experimental observation window.
)

- [Distilled] IF evaluating S3_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S3_T05 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S3_T03 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Condensate wetting on membranes/glass and interfacial tension -> seat_04
- Crosslinking and sticker-spacer molecular chemistry -> seat_05
- FRAP, microrheology, AFM, and bulk rheometry measurements -> seat_11

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
