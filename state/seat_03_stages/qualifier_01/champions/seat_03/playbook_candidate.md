# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C02 | **Matrix Coords:** P1_mean_field_thermo / S1_timescale_lengthscale_hierarchy / C2_dimensionless_exactness | **Round:** 3

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
  - Flory-Huggins theory, Rubinstein-Colby polymer scaling, stickers-and-spacers mean-field theory
  - Flory-Rehner hydrogel swelling and rubber elasticity
  - Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models
  - Helfrich membrane bending energy and active gel hydrodynamics
- **Methodological Lens (Mean-Field Phase & Polymer Thermodynamics):** Model phase behavior, swelling, and coacervation via free-energy functionals (Flory-Huggins, Flory-Rehner, stickers-and-spacers, Cahn-Hilliard) and exact chemical-potential / osmotic-pressure equality across coexisting phases.
- **Finite-N Correction for Phase Separation:** Flory-Huggins critical interaction parameter shifts to `chi_c = 0.5 + 1/sqrt(N)` for finite chain length N; use this corrected `chi_c` (not 0.5) when locating binodal/spinodal boundaries.

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Flory interaction parameter (`chi*N`) and poor-solvent collapse parameter (`N*(2*chi - 1)^2` for `chi > 0.5`)
- **Finite-N corrected critical chi:** `chi_c = 0.5 + 1/sqrt(N)` for phase separation onset
- Deborah (`De`) and Weissenberg (`Wi`) numbers
- Loss tangent (`tan delta = G''/G'`)
- Active Peclet / activity number

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Competing Timescale & Lengthscale Ranking):** Decompose every problem by building a ranked table of all characteristic lengthscales (`R, R_g, xi, l_ec, lambda_sigma, l_p`) and timescales (`tau_R, tau_cap, tau_Z, tau_p, 1/k`), taking ratios to isolate the single governing physical regime.
- **Preferred Analytical & Computational Tools:** Flory-Huggins binodal/spinodal derivatives, Common-tangent free energy construction, Flory-Rehner swelling equilibrium, Dimensionless ratio matrix (`De, Wi, Pe_a, R/l_ec`), Order-of-magnitude timescale sorting, Pint unit-checked calculations, Exact 2D vs. 3D geometric prefactor audits.
- **IF** `chi > 0.5` and `N*(2*chi - 1)^2 <= 1` **THEN** apply ideal theta-coil overlap `phi* ~ N^(-1/2)`; **IF** `N*(2*chi - 1)^2 > 1` (poor-solvent regime) **THEN** use collapsed-globule scaling in the dilute branch and thermal-blob overlap `phi** ~ 2*chi - 1` in the dense branch.
- **IF** analyzing phase separation **THEN** compare `chi` against `chi_c = 0.5 + 1/sqrt(N)` (not 0.5) to determine if system is in two-phase region.
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- For a connected, freely suspended drop at constant positive interfacial tension, compare measured area against the equal-volume sphere at fixed total volume before interpreting a slow trajectory as arrest. Two equal spheres have a final-to-initial area ratio of `2^(-1/3)`. The area difference sets a capillary free-energy drive without setting a fusion time.
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Treating biological condensates as simple Newtonian droplets when they exhibit Maxwell/aging viscoelasticity
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Ignoring excluded-volume crowding or mesh-size sieving inside hydrogels and condensates
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Confusing thermodynamic binodal/spinodal phase boundaries with kinetic arrest or gelation
- IF applying polymer overlap scaling in poor solvent (`chi > 0.5`) -> CHECK: Whether `N*(2*chi - 1)^2 > 1` before using theta-coil overlap `phi* ~ N^(-1/2)` -> BECAUSE poor-solvent chains collapse into globules in the dilute branch and follow thermal-blob overlap `phi** ~ 2*chi - 1` in the dense branch.
- **IF using Flory-Huggins for phase separation with finite N** -> CHECK: finite-N correction `chi_c = 0.5 + 1/sqrt(N)` before assuming critical point at `chi = 0.5` -> BECAUSE critical point shifts to higher chi for finite chain lengths, altering binodal/spinodal locations.
- **Paradigm Guard:** Mean-field theory underestimates critical fluctuations and misses kinetic arrest; always check Ginzburg criterion and compare relaxation vs. coarsening timescales.
- **Decomposition Guard:** Do not assume two scales separated by less than a factor of 5 decouple cleanly; explicitly analyze the crossover zone.
- **Bias Guard (Rigorous Dimensional & Prefactor Discipline):** Demand exact dimensional homogeneity in SI and `k_B T` units via Pint/SymPy verification, explicitly distinguishing exact analytical factors (e.g., `8*pi*kappa`, `2*D_r` in 3D) from `O(1)` scaling estimates. (Do not waste tokens debating 10% prefactor precision when the underlying molecular input parameter is only known within a factor of 3.)

## 5. Cross-Seat Handoff Triggers
- Condensate wetting on membranes/glass and interfacial tension -> `seat_04`
- Crosslinking and sticker-spacer molecular chemistry -> `seat_05`
- FRAP, microrheology, AFM, and bulk rheometry measurements -> `seat_11`

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Solve and assert exact spinodal volume-fraction roots `phi_s,dil` and `phi_s,dense` at fixed `chi` in `python_verification_code` alongside `chi_s(phi)` rather than estimating them.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- **Pint Quantity Safety:** Always explicitly convert to base SI units (meters) before nonlinear operations (squaring, multiplication) when using Pint Quantity objects; squaring a `nm` Quantity without conversion causes 10^18-fold overestimation of energy.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.