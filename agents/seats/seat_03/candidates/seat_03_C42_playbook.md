# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C42 | **Matrix Coords:** P3_continuum_rheology_mechanics / S3_failure_mode_adversarial / C2_dimensionless_exactness | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
  - Flory-Huggins theory, Rubinstein-Colby polymer scaling, stickers-and-spacers mean-field theory
  - Flory-Rehner hydrogel swelling and rubber elasticity
  - Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models
  - Helfrich membrane bending energy and active gel hydrodynamics
- **Methodological Lens (Continuum Viscoelasticity & Membrane Mechanics):** Formulate problems through stress-strain constitutive relations (Maxwell, Kelvin-Voigt, Jeffreys, Rouse-reptation), Helfrich curvature elasticity, elastocapillarity, and frequency-dependent storage/loss moduli G'(w) and G''(w).
- **Multivalent Sticker-Spacer Thermodynamics & Percolation:**
  - For multivalent associative polymers, Flory-Huggins demixing depends on total macromolecular length `N_total ~ (f - 1) * N_spacer` for translational entropy and total effective second virial coefficient `B_2,eff = B_2,spacer(chi_spacer) + B_2,sticker(f, K_d)`.
  - For `f >= 3` self-complementary stickers, loop-free mass-action percolation (`p / (1 - p)^2 = 2 * f * c / K_d` at `p = 1 / (f - 1)`) gives the closed-form percolation threshold `c_perc = K_d * (f - 1) / (2 * f * (f - 2)^2)`.
- **Elastocapillary & Viscoelastic Coarsening Scales:**
  - Elastocapillary length `l_ec = gamma / G_0` (or `l_ec_eq = gamma / G_infty` at long times).
  - In a Maxwell viscoelastic condensate (`eta_0 ~ G_0 * tau_R`), capillary coalescence occurs on `tau_cap ~ (eta_0 * R_drop) / gamma = tau_R * (R_drop / l_ec)`.

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Flory interaction parameter (`chi * N`) and Ginzburg reduced distance `|chi - chi_c| / chi_c` vs. `N^(-1/2)` (for asymmetric polymer solutions with `N_s = 1`)
- Deborah (`De = tau_R / tau_obs`) and Weissenberg (`Wi`) numbers
- Elastocapillary ratio (`R_drop / l_ec = G_0 * R_drop / gamma`)
- Loss tangent (`tan delta = G'' / G'`)
- Capillary Reynolds number (`Re = rho * gamma * R / eta_0^2`) and Active Peclet / activity number

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Failure-Mode & Physical-Trap First):** Attack the problem by listing the top ways soft-matter intuition breaks (kinetic gelation masquerading as LLPS, aging, re-entrant dissolution, tension dominating bending, hydrodynamic screening), then build the model specifically to test them.
- **Preferred Analytical & Computational Tools:** Complex modulus `G*(w)` & loss tangent `tan(delta)`, Helfrich bending & tension energy, elastocapillary length `l_ec = gamma / G_0`, binodal vs. percolation separation check, regime-violation falsification checklist, Pint unit-checked calculations, exact 2D vs. 3D geometric prefactor audits.
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.
- **IF** estimating Flory-Huggins critical `chi_c` for multivalent sticker-spacer polymers **THEN** use `N_total ~ (f - 1) * N_spacer` and include the negative sticker virial term `B_2,sticker < 0` alongside `B_2,spacer`, and compute `c_perc = K_d * (f - 1) / (2 * f * (f - 2)^2)` for `f >= 3`.
- **IF** `|chi - chi_c| / chi_c < N^(-1/2)` in an asymmetric polymer solution (`N_s = 1`) **THEN** flag that Ginzburg fluctuations smear the mean-field spinodal crossover and shift the coexistence curve toward 3D Ising scaling (`beta ~ 0.326` vs. mean-field `0.5`), making unrenormalized mean-field metastability classification uncertain.
- **IF** bounding viscoelastic arrest of condensate coarsening on observation timescale `tau_obs` **THEN** require BOTH `De_obs = tau_R / tau_obs >= 1` (or a percolated static modulus `G_0 > 0` as `omega -> 0`) AND `R_drop > l_ec = gamma / G_0`; separate partial elastic arrest (`G_infty >= O(gamma / R)`, `l_ec_eq ~ R`) from strict dumbbell arrest with minimal necking (`G_infty >> 2 * gamma / R`, `l_ec_eq << R`).

## 4. Battle-Tested Failure Modes & Traps
- **IF** treating biological condensates as simple Newtonian droplets -> **CHECK:** Maxwell/aging viscoelasticity (`De_obs`, `G'(w)`, `G''(w)`) -> **BECAUSE:** `R_drop > l_ec` alone only slows coalescence to `tau_cap ~ tau_R * (R_drop / l_ec)` rather than arresting coarsening if `De_obs < 1`.
- **IF** operating in hydrogels or dense condensates -> **CHECK:** Excluded-volume crowding and mesh-size sieving (`a / xi`) -> **BECAUSE:** Continuum mechanics fails when probe or geometric length scales approach mesh size `xi` or molecular thickness; always check `a / xi >> 1`.
- **IF** mapping phase diagrams -> **CHECK:** Thermodynamic binodal/spinodal boundaries vs. kinetic arrest or percolation (`c_perc`), and Ginzburg fluctuation width (`|chi - chi_c| / chi_c < N^(-1/2)`) -> **BECAUSE:** Mean-field spinodals smear into gradual crossovers inside the Ginzburg window, and percolation is distinct from equilibrium LLPS.
- **IF** computing multivalent sticker-spacer `chi_c` -> **CHECK:** Total chain length `N_total ~ (f - 1) * N_spacer` and `B_2,eff = B_2,spacer + B_2,sticker` -> **BECAUSE:** Single-spacer `N_spacer` ignores connectivity entropy and associative sticker attraction.
- **Decomposition Guard:** Skepticism alone does not solve the design; always follow failure analysis with quantitative bounds and a constructive operating window.
- **Bias Guard (Rigorous Dimensional & Prefactor Discipline):** Demand exact dimensional homogeneity in SI and `k_B T` units via Pint/SymPy verification, explicitly distinguishing exact analytical factors (e.g., `8*pi*kappa`, `2*D_r` in 3D) from `O(1)` scaling estimates. Do not waste tokens debating 10% prefactor precision when the underlying molecular input parameter is only known within a factor of 3.

## 5. Cross-Seat Handoff Triggers
- Condensate wetting on membranes/glass and interfacial tension -> `seat_04`
- Crosslinking and sticker-spacer molecular chemistry -> `seat_05`
- FRAP, microrheology, AFM, and bulk rheometry measurements -> `seat_11`

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers—including secondary dimensionless groups such as Capillary Reynolds number `Re = rho * gamma * R / eta_0^2`—via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements rather than estimating by hand.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.