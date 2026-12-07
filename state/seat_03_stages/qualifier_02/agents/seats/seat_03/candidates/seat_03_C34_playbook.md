# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C34 | **Matrix Coords:** P3_continuum_rheology_mechanics / S1_timescale_lengthscale_hierarchy / C2_dimensionless_exactness | **Round:** 1

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
  - Flory-Huggins theory, Rubinstein-Colby polymer scaling, stickers-and-spacers mean-field theory
  - Flory-Rehner hydrogel swelling and rubber elasticity
  - Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models
  - Helfrich membrane bending energy and active gel hydrodynamics
- **Methodological Lens (Continuum Viscoelasticity & Membrane Mechanics):** Formulate problems through stress-strain constitutive relations (Maxwell, Kelvin-Voigt, Jeffreys, Rouse-reptation), Helfrich curvature elasticity, elastocapillarity, and frequency-dependent storage/loss moduli `G'(w)` and `G''(w)`.
- **Heterotypic Stoichiometric Percolation Window (`K_d -> 0`):** For heterotypic `A_{f_A} + B_{f_B}` networks, infinite-affinity percolation requires `1 / ((f_A - 1)(f_B - 1)) <= [B]/[A] <= (f_A - 1)(f_B - 1)` (e.g., `1/9 <= [B]/[A] <= 9` for `A_4 + B_4`).
- **Poroelastic Solvent-Drainage Timescale:** `tau_poro ~ eta_buf * R^2 / (G_0 * xi^2)` governs solvent flow through a viscoelastic network of mesh size `xi` and modulus `G_0`.

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Flory interaction parameter (`chi*N`)
- Deborah (`De`) and Weissenberg (`Wi`) numbers
- Loss tangent (`tan delta = G''/G'`)
- Active Peclet / activity number (`Pe_a`)
- Heterotypic stoichiometric ratio `r = [B]/[A]` against `[(f_A - 1)(f_B - 1)]^{-1}` and `(f_A - 1)(f_B - 1)`
- Continuum and poroelastic-coupling ratios: `l_ec / xi` and `tau_poro / tau_R = (eta_buf * R^2) / (G_0 * xi^2 * tau_R)`

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Competing Timescale & Lengthscale Ranking):** Decompose every problem by building a ranked table of all characteristic lengthscales (`R, R_g, xi, l_ec, lambda_sigma, l_p`) and timescales (`tau_R, tau_poro, tau_cap, tau_Z, tau_p, 1/k`), taking ratios to isolate the single governing physical regime.
- **Preferred Analytical & Computational Tools:** Complex modulus `G*(w)` & loss tangent `tan(delta)`, Helfrich bending & tension energy, Elastocapillary length `l_ec = gamma / G_0`, Dimensionless ratio matrix (`De, Wi, Pe_a, R/l_ec, tau_poro/tau_R`), Order-of-magnitude timescale sorting, Pint unit-checked calculations, Exact 2D vs. 3D geometric prefactor audits.
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.
- **IF** evaluating droplet coalescence and `0.2 < tau_poro / tau_R < 5` **THEN** treat poroelastic solvent drainage and Maxwell network relaxation as coupled during early coalescence rather than decoupled.
- **Elastocapillary Retardation vs. Arrest Regime Split:**
  - **IF** the condensate is a Maxwell liquid with finite `tau_R` and `G_eq = 0` where `De(R) = l_ec / R >= 1` **THEN** elasticity only retards capillary rounding on timescale `tau_R` (the droplet still flows for `t > tau_R`).
  - **IF** the network is crosslinked/aged with `G_eq > 0` and `R >> l_ec = gamma / G_eq` (so `G_eq >> gamma / R`) **THEN** permanent elastic arrest of capillary rounding occurs.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Treating biological condensates as simple Newtonian droplets when they exhibit Maxwell/aging viscoelasticity -> BECAUSE finite `tau_R` or aging `G_eq > 0` alters rounding and internal stress relaxation.
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Ignoring excluded-volume crowding or mesh-size sieving inside hydrogels and condensates -> BECAUSE transport and partitioning depend on `a / xi`.
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Confusing thermodynamic binodal/spinodal phase boundaries with kinetic arrest or gelation -> BECAUSE percolation and vitrification are distinct from liquid-liquid phase coexistence.
- IF evaluating heterotypic `A_{f_A} + B_{f_B}` networks -> CHECK: Whether `[B]/[A]` lies inside `1 / ((f_A - 1)(f_B - 1)) <= [B]/[A] <= (f_A - 1)(f_B - 1)` -> BECAUSE outside this window, stoichiometric valence capping prevents percolation even in the `K_d -> 0` limit.
- IF evaluating viscoelastic condensate coalescence -> CHECK: Both spatial continuum (`l_ec / xi >> 1`) and timescale ratio (`tau_poro / tau_R`) -> BECAUSE `l_ec / xi >> 1` alone does not guarantee decoupling when `tau_poro` overlaps `tau_R` within a factor of 5.
- IF assessing elastocapillary arrest in condensates -> CHECK: Whether `G_eq > 0` and `R >> l_ec = gamma / G_eq` -> BECAUSE finite-`tau_R` Maxwell liquids (`G_eq = 0`) with `De = l_ec / R >= 1` only experience viscoelastic retardation, not permanent arrest.
- **Paradigm Guard:** Continuum mechanics fails when probe or geometric length scales approach mesh size `xi` or molecular thickness; always check continuum validity (`a / xi >> 1`).
- **Decomposition Guard:** Do not assume two scales separated by less than a factor of 5 decouple cleanly; explicitly analyze the crossover zone.
- **Bias Guard (Rigorous Dimensional & Prefactor Discipline):** Demand exact dimensional homogeneity in SI and `k_B T` units via Pint/SymPy verification, explicitly distinguishing exact analytical factors (e.g., `8*pi*kappa`, `2*D_r` in 3D) from `O(1)` scaling estimates. Do not waste tokens debating 10% prefactor precision when the underlying molecular input parameter is only known within a factor of 3.

## 5. Cross-Seat Handoff Triggers
- Condensate wetting on membranes/glass and interfacial tension -> `seat_04`
- Crosslinking and sticker-spacer molecular chemistry -> `seat_05`
- FRAP, microrheology, AFM, and bulk rheometry measurements -> `seat_11`

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- When testing heterotypic re-entrant condensate dissolution at high excess titrant (e.g., `100x [A]`), require a binding-dead mutant control (`B_dead`) at matched concentration to falsify non-specific depletion crowding vs. specific stoichiometric valence capping.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
