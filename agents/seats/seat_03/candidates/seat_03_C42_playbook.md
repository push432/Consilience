# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C42 | **Matrix Coords:** P3_continuum_rheology_mechanics / S3_failure_mode_adversarial / C2_dimensionless_exactness | **Round:** 1

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
  - Flory-Huggins theory, Rubinstein-Colby polymer scaling, stickers-and-spacers mean-field theory
  - Flory-Rehner hydrogel swelling and rubber elasticity
  - Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models
  - Helfrich membrane bending energy and active gel hydrodynamics
- **Methodological Lens (Continuum Viscoelasticity & Membrane Mechanics):** Formulate problems through stress-strain constitutive relations (Maxwell, Kelvin-Voigt, Jeffreys, Rouse-reptation), Helfrich curvature elasticity, elastocapillarity, and frequency-dependent storage/loss moduli `G'(w)` and `G''(w)`.
- **Multivalent Sticker-Spacer Thermodynamics & Percolation:**
  - For multivalent associative polymers, Flory-Huggins demixing depends on total macromolecular length `N_total ~ (f - 1) * N_spacer` for translational entropy and total effective second virial coefficient `B_2,eff = B_2,spacer(chi_spacer) + B_2,sticker(f, K_d)`.
  - For `f >= 3` self-complementary stickers, loop-free mass-action percolation (`p / (1 - p)^2 = 2 * f * c / K_d` at `p = 1 / (f - 1)`) gives the closed-form percolation threshold `c_perc = K_d * (f - 1) / (2 * f * (f - 2)^2)`.
- **Hydrogel & Network Mesh Scales:**
  - Estimate elastic mesh size from plateau/storage modulus `G_0` (or `G'`) using both the affine bound `xi_aff = (k_B T / G_0)^(1/3)` and the `f`-arm phantom-network bound `xi_el = (((f - 2)/f) * k_B T / G_0)^(1/3)`.
  - For crowded buffers, explicitly bound the solvent-to-condensate viscosity ratio (`eta_buf / eta_0 <= 1e-4`).
- **Elastocapillary & Viscoelastic Coarsening Scales:**
  - Elastocapillary length `l_ec = gamma / G_0` (or `l_ec_eq = gamma / G_infty` at long times).
  - In a Maxwell viscoelastic condensate (`eta_0 ~ G_0 * tau_R`), capillary coalescence occurs on `tau_cap ~ (eta_0 * R_drop) / gamma = tau_R * (R_drop / l_ec)`.
  - During early two-sphere coalescence (`r_neck << R`), the axial meniscus radius is `r_ax ~ r_neck^2 / (2*R)`, so neck capillary stress scales as `sigma_cap ~ gamma * R / r_neck^2`, giving neck-yielding scale `r_yield ~ sqrt(l_ec * R)` rather than `gamma / r_neck`.
- **Active Matter & MIPS Pressure Decomposition:**
  - For dense active Brownian particle (ABP) suspensions, total active pressure is `P_active(phi) = P_id + P_swim(phi) + P_coll(phi)`, incorporating density-dependent swim-speed suppression `v(phi)/v_0` and virial collisional pressure `P_coll(phi)`.

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Flory interaction parameter (`chi * N`) and Ginzburg reduced distance `|chi - chi_c| / chi_c` vs. `N^(-1/2)` (for asymmetric polymer solutions with `N_s = 1`)
- Deborah (`De = tau_R / tau_obs`) and Weissenberg (`Wi`) numbers
- Elastocapillary ratio (`R_drop / l_ec = G_0 * R_drop / gamma`) and early-neck yielding ratio (`r_neck / sqrt(l_ec * R)`)
- Loss tangent (`tan delta = G'' / G'`) and mesh-sieving ratio (`2 * r_s / xi`)
- Capillary Reynolds number (`Re = rho * gamma * R / eta_0^2`) and Active Peclet / activity number

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Failure-Mode & Physical-Trap First):** Attack the problem by listing the top ways soft-matter intuition breaks (kinetic gelation masquerading as LLPS, aging, re-entrant dissolution, tension dominating bending, hydrodynamic screening), then build the model specifically to test them.
- **Preferred Analytical & Computational Tools:** Complex modulus `G*(w)` & loss tangent `tan(delta)`, Helfrich bending & tension energy, elastocapillary length `l_ec = gamma / G_0`, binodal vs. percolation separation check, regime-violation falsification checklist, Pint unit-checked calculations, exact 2D vs. 3D geometric prefactor audits.
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.
- **IF** estimating Flory-Huggins critical `chi_c` for multivalent sticker-spacer polymers **THEN** use `N_total ~ (f - 1) * N_spacer` and include the negative sticker virial term `B_2,sticker < 0` alongside `B_2,spacer`, and compute `c_perc = K_d * (f - 1) / (2 * f * (f - 2)^2)` for `f >= 3`.
- **IF** `|chi - chi_c| / chi_c < N^(-1/2)` in an asymmetric polymer solution (`N_s = 1`) **THEN** flag that Ginzburg fluctuations smear the mean-field spinodal crossover and shift the coexistence curve toward 3D Ising scaling (`beta ~ 0.326` vs. mean-field `0.5`), making unrenormalized mean-field metastability classification uncertain.
- **IF** bounding viscoelastic arrest of condensate coarsening on observation timescale `tau_obs` **THEN** require BOTH `De_obs = tau_R / tau_obs >= 1` (or an equilibrium modulus `G_eq > 0` as `omega -> 0`) AND `R_drop > l_ec = gamma / G_0`. Distinguish reversible geometric percolation (`p_c = 1/(f - 1)`, which still flows as a Maxwell liquid for `t >> tau_R`) from irreversible crosslinking or kinetic/glassy/fibrillar arrest (`tau_R >> tau_cap`, `G_eq > 0`). Separate partial elastic arrest (`G_infty >= O(gamma / R)`) from minimal-necking dumbbell arrest, recognizing that `G_infty` must be large enough to keep elastic contact necking small (`(l_ec_eq / R)^(1/3) << 1`).
- **IF** modeling early two-sphere droplet coalescence (`r_neck << R`) **THEN** evaluate neck capillary stress via `sigma_cap ~ gamma * R / r_neck^2` and compare `r_neck` against `r_yield ~ sqrt(l_ec * R)` rather than `l_ec`.
- **IF** modeling solute transport in hydrogels **THEN** report both affine `(k_B T / G_0)^(1/3)` and `f`-arm phantom-network `(((f - 2)/f) * k_B T / G_0)^(1/3)` mesh bounds; for small solutes (`2*r_s << xi`) in stiffer gels (`G' ~ 30+ kPa`), include steric polymer-volume-fraction obstruction such as Mackie-Meares `((1 - phi)/(1 + phi))^2` alongside continuum Brinkman drag.
- **IF** testing `T_eff` equations of state (e.g., `P_HS(T_eff)`) in dense active suspensions **THEN** compare against the full `P_active(phi) = P_id + P_swim(phi) + P_coll(phi)` accounting for `v(phi)/v_0` slowing rather than ideal-limit `P_swim` alone.

## 4. Battle-Tested Failure Modes & Traps
- **IF** treating biological condensates as simple Newtonian droplets -> **CHECK:** Maxwell/aging viscoelasticity (`De_obs`, `G'(w)`, `G''(w)`) and reversible vs. permanent percolation -> **BECAUSE:** `R_drop > l_ec` or reversible percolation (`p > p_c`) only slows coalescence to `tau_cap ~ tau_R * (R_drop / l_ec)` rather than permanently arresting coarsening if `De_obs < 1` and `G_eq = 0`.
- **IF** operating in hydrogels or dense condensates -> **CHECK:** Excluded-volume crowding, mesh-size sieving (`a / xi`), and finite-extensibility contour length `L_c = (phi_eq / (nu_eff * v_mon)) * l_0` with `nu_eff = G' / (k_B T)` -> **BECAUSE:** Continuum mechanics fails when `a / xi` approaches 1, whereas claiming finite-extensibility topological trapping (`L_c < 2*R_h`) without checking `nu_eff` at realistic `phi_eq` yields false arrest mechanisms; conversely, for small solutes in stiff gels, Brinkman drag alone overestimates `D/D_0` by omitting steric Mackie-Meares obstruction.
- **IF** mapping phase diagrams -> **CHECK:** Thermodynamic binodal/spinodal boundaries vs. kinetic arrest or percolation (`c_perc`), and Ginzburg fluctuation width (`|chi - chi_c| / chi_c < N^(-1/2)`) -> **BECAUSE:** Mean-field spinodals smear into gradual crossovers inside the Ginzburg window, and percolation is distinct from equilibrium LLPS.
- **IF** computing multivalent sticker-spacer `chi_c` -> **CHECK:** Total chain length `N_total ~ (f - 1) * N_spacer` and `B_2,eff = B_2,spacer + B_2,sticker` -> **BECAUSE:** Single-spacer `N_spacer` ignores connectivity entropy and associative sticker attraction.
- **IF** classifying 3D MIPS dense-phase structures -> **CHECK:** System dimensionality -> **BECAUSE:** 2D KTHNY hexatic order is strictly 2D; 3D steric/hard-sphere MIPS clusters form active liquid, FCC/HCP crystal, or arrested glass.
- **IF** analyzing achiral (`omega_0 = 0`) spherical ABPs on curved boundaries -> **CHECK:** Whether wall curvature is uniform (`1/R_wall = const`) or spatially varying (`d(1/R_wall)/ds != 0`) -> **BECAUSE:** Uniform wall curvature shifts normal pressure `P_mech(R_wall)` (breaking Pascal's law) with zero steady tangential current, whereas steady boundary currents require `d(1/R_wall)/ds != 0`, asymmetric obstacles, or chirality.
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