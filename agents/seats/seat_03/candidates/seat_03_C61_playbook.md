# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C61 | **Matrix Coords:** P4_active_network_kinetics / S4_inverse_design_bounding / C1_thermodynamic_kinetic_separator | **Round:** 2

## 1. Governing Laws & Fundamental Scales
- **Thermal & Concentration Scales (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
  - Flory-Huggins theory, Rubinstein-Colby polymer scaling, stickers-and-spacers mean-field theory
  - Flory-Rehner hydrogel swelling (`Pi_mix + Pi_el = 0`) and rubber elasticity (`G' = nu_e * k_B * T * (phi / phi_0)^(1/3)`)
  - Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models
  - Helfrich membrane bending energy and active gel hydrodynamics
- **Polymer Overlap & Percolation Scales:**
  - Distinguish **molecular overlap concentration** `c*_mol ~ R_g^-3 ~ b^-3 * N_s^(-3*nu)` from **segment overlap concentration** `c*_seg = N_s * c*_mol ~ b^-3 * N_s^(1 - 3*nu)`.
  - **Implicit Swelling-Modulus Coupling:** Coupling `Pi_mix + Pi_el = 0` with `G' = nu_e * k_B * T * (phi / phi_0)^(1/3)` introduces an implicit `phi(nu_e)` dependence, yielding super-linear modulus scaling `G' ~ nu_e^(6/5)` (mean-field) or `G' ~ nu_e^(27/23)` (de Gennes) alongside swelling ratio `Q ~ nu_e^(-3/5)` or `Q ~ nu_e^(-12/23)`.
- **Transient Bond, Sticky-Rouse & Elastocapillary Mechanics:**
  - **Kramers Sticker Lifetime:** Express bond dissociation lifetime using a strictly positive activation barrier `Delta G_off^dagger > 0`: `tau_bond = tau_0 * exp(Delta G_off^dagger / (k_B T))`.
  - **Sticky-Rouse Terminal Relaxation (`p >= p_c`):** In percolated multivalent sticker networks with `S` stickers per chain, the terminal Maxwell relaxation time follows Rubinstein-Semenov scaling `tau_M ~ tau_bond * S^2` (with linear Maxwell limit `lim_{t >> tau_R} G(t) = 0` and intrinsic loss tangent `tan delta = G''(omega) / G'(omega) = 1 / (omega * tau_M)`).
  - **Elastocapillary & JKR Contact Scales:** Define elastocapillary length `l_ec = gamma / G_0` and capillary fusion time `tau_cap ~ eta * R / gamma`. For short-time elastic contact (`t < tau_R`), incompressible JKR balance gives `(a_0 / R)^3 = (9 * pi / 8) * (l_ec / R)`.
- **3D Active Swimmer Collisions:** For mutually moving 3D active swimmers with isotropic orientations, mean relative collision speed is `<v_rel> = (4/3) * v_0` (reducing `tau_coll` by `3/4` relative to fixed-scatterer `v_0`), and equilibrium Carnahan-Starling `g_CS(phi)` is a lower bound on active pair-contact correlation `g(2a)` at `Pe_a >> 1`.
- **Methodological Lens (Non-Equilibrium Active Matter & Network Percolation):** Treat living soft matter as driven, open, and topologically networked—prioritizing Flory-Stockmayer percolation, transient sticker bond lifetimes, active Brownian dynamics (MIPS), active gel stresses, and chemically driven droplet size control.

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
1. Flory interaction parameter (`chi * N`) and dimensionless second-virial balance `B_2^tot * c = (B_2^spacer(chi_spacer, N_s) + B_2^assoc(K_a, f)) * c`
2. Overlap & percolation ratios (`c / c*_mol`, `c_den / c_perc`)
3. Mesh confinement ratio `lambda = 2 * R_h / xi`, continuum microrheology probe-to-mesh ratio `a / xi` (`>> 1` required for continuum), and elastic hopping barrier `Delta F_el / (k_B T)`
4. Elastocapillary ratio `R / l_ec = R * G_0 / gamma` (where `l_ec = gamma / G_0`)
5. Deborah (`De = tau_rel / tau_obs`, setting `tau_rel = tau_M ~ tau_bond * S^2` when `p >= p_c`) and Weissenberg (`Wi`) numbers, plus strand vs. solute diffusion ratio `tau_strand / tau_D`
6. Loss tangent (`tan delta = G'' / G'`, equal to `1 / (omega * tau_M)` for a single-mode Maxwell fluid)
7. Active Peclet / activity number (`Pe_a`) and packing fraction `phi`

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Inverse Parameter-Space Bounding):** Work backward from the target macroscopic behavior (target `G'`, fusion time, droplet size, sieving cutoff, or tether force) to solve for the exact molecular design window (valency `f`, sticker affinity, polymer length `N`, crosslink density `nu_e`, activity).
- **Preferred Analytical & Computational Tools:** Flory-Stockmayer gelation threshold `p_c = 1/(f - 1)`, Active Brownian Particle (ABP) persistence & MIPS, Reaction-diffusion arrest length `l_RD = sqrt(D / k)`, Feasible design-window inequalities, Sensitivity exponents `d(ln Y)/d(ln X)`, Equilibrium vs. arrest phase-diagram overlay.
- **Decision Rule — LLPS vs. Percolation Ordering:**
  - **IF** comparing `c_sat` vs. `c_perc` **THEN** evaluate the full second-virial sum `B_2^tot = B_2^spacer(chi_spacer, N_s) + B_2^assoc(K_a, f)` and check whether dense-phase concentration `c_den > c_perc` inside droplets (do not treat `chi_spacer = 0.5` as a standalone switch).
  - **IF** bounding the Bethe-lattice loop-free regime against molecular `c_perc` **THEN** compare `c_perc` against `c*_mol` (not `c*_seg`).
- **Decision Rule — Viscoelastic Coalescence, Elastocapillary & Arrest Regimes:**
  - **IF** unpercolated (`p < p_c`) **THEN** set `tau_rel ~ tau_bond` (`De = tau_bond / tau_obs`); **IF** percolated (`p >= p_c`, `S` stickers/chain) **THEN** set `tau_rel = tau_M ~ tau_bond * S^2` (`De = tau_M / tau_obs`).
  - **IF** assessing droplet rounding vs. elastic arrest **THEN** compute `R / l_ec = R * G_0 / gamma`: `R << l_ec` favors capillary rounding, whereas `R >> l_ec` indicates bulk elastic resistance; for `t < tau_R`, evaluate initial JKR contact neck `(a_0 / R)^3 = (9 * pi / 8) * (l_ec / R)`.
  - **IF** `tau_R` is finite with `tau_R >> tau_cap` **THEN** classify as **transient kinetic arrest** on `t_obs << tau_R` (which relaxes for `t >> tau_R` since `lim_{t >> tau_R} G(t) = 0`); classify as **permanent arrest** only if `G_inf > 0` (static percolation) or `tau_R -> infinity` (ergodicity-breaking aging).
  - **IF** interpreting microrheology or bulk rheology alongside fusion **THEN** separate size-dependent capillary fusion (`tau_cap ~ eta * R / gamma`, `R / l_ec`) from intrinsic frequency-dependent `G*(omega)` / `tan delta = 1 / (omega * tau_M)`, and verify `a / xi >> 1` before invoking continuum microrheology.
- **Decision Rule — Hydrogel Steric Caging vs. Leakage:**
  - **IF** `lambda = 2 * R_h / xi > 1` in a covalent or crosslinked gel **THEN** compute `Delta F_el / (k_B T) ~ (2 * R_h / xi)^2 .. (2 * R_h / xi)^3`, compare strand relaxation `tau_strand = eta_0 / G'` against mesh diffusion `tau_D = xi^2 / D_0`, and bound macroscopic escape time `tau_rel ~ L^2 / D_hop` against the observation window `tau_obs` (e.g., `100 um` microgels can leak over hours unless `G' >= 125-215 kPa` / `lambda >= 2.5-3` or `L >= 1 mm`).
- **Decision Rule — Active 3D Collisions & Asymptotics:**
  - **IF** estimating 3D active collision timescales `tau_coll` **THEN** use `<v_rel> = (4/3) * v_0` and treat `g_CS(phi)` as a lower bound on `g(2a)` at `Pe_a >> 1`.
  - **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- **IF** modeling biological condensates as simple droplets -> **CHECK** Maxwell/aging viscoelasticity (`G'`, `G''`, `tan delta`, `De`), `R / l_ec`, and `tau_R` vs. `tau_obs` -> **BECAUSE** finite sticker lifetimes and aging create elastic arrest and non-Newtonian fusion/relaxation.
- **IF** claiming permanent fusion arrest from finite `tau_R >> tau_cap` -> **CHECK** whether `G_inf > 0` or `tau_R -> infinity`, and evaluate short-time JKR contact `(a_0 / R)^3 = (9 * pi / 8) * (l_ec / R)` -> **BECAUSE** finite `tau_R` only causes transient kinetic arrest for `t_obs << tau_R` (`lim_{t >> tau_R} G(t) = 0`), whereas permanent arrest requires `G_inf > 0` or diverging `tau_R`.
- **IF** computing `De` in a percolated sticker-spacer condensate (`p >= p_c`) -> **CHECK** `tau_M ~ tau_bond * S^2` rather than `tau_bond` alone -> **BECAUSE** Rubinstein-Semenov sticky-Rouse relaxation scales with `S^2`, so `tau_bond / tau_obs` underestimates `De` by `~S^2`.
- **IF** comparing droplet fusion kinetics with bulk/micro-rheology -> **CHECK** size-dependent capillary fusion (`tau_cap ~ eta * R / gamma`, `R / l_ec`) separately from intrinsic `tan delta = 1 / (omega * tau_M)` and verify `a / xi >> 1` -> **BECAUSE** capillary arrest is geometry-dependent (`R`) whereas `G*(omega)` is intrinsic and continuum microrheology fails for `a <= xi`.
- **IF** modeling transport or reactions inside hydrogels/condensates -> **CHECK** excluded-volume crowding and mesh-size sieving (`xi`, `lambda = 2 * R_h / xi`) -> **BECAUSE** free-solution diffusion overestimates transport and misses steric hindrance.
- **IF** identifying phase boundaries in associative polymers -> **CHECK** equilibrium binodal/spinodal vs. kinetic arrest/gelation (`c_sat` vs. `c_perc`, `B_2^tot = B_2^spacer + B_2^assoc`) -> **BECAUSE** `chi_spacer < 0.5` does not always suppress LLPS and `chi_spacer > 0.5` does not guarantee percolated droplets.
- **IF** evaluating Bethe-lattice loop-free validity for molecular `c_perc` -> **CHECK** `c_perc` against `c*_mol ~ b^-3 * N_s^(-3*nu)` rather than `c*_seg = N_s * c*_mol` -> **BECAUSE** `c*_seg` overstates the molecular overlap threshold by a factor of `N_s`.
- **IF** computing Kramers sticker bond lifetime `tau_bond` -> **CHECK** that the exponent uses positive activation barrier `Delta G_off^dagger > 0` (`tau_0 * exp(Delta G_off^dagger / (k_B T))`) -> **BECAUSE** substituting signed binding free energy `Delta G_bind < 0` inverts the exponential into unphysical sub-`tau_0` lifetimes.
- **IF** claiming permanent steric caging from covalent crosslinks (`tau_bond -> infinity`) or `2 * R_h / xi > 1` -> **CHECK** `Delta F_el / (k_B T)`, `tau_strand = eta_0 / G'` vs. `tau_D = xi^2 / D_0`, and `tau_rel ~ L^2 / D_hop` vs. `tau_obs` -> **BECAUSE** thermally active strands (`tau_strand << tau_D`) and modest `O(2.5-4 k_B T)` hopping barriers allow macroscopic leakage over hours unless `lambda >= 2.5-3` or `L >= 1 mm`.
- **IF** coupling Flory-Rehner swelling (`Pi_mix + Pi_el = 0`) with rubber elasticity `G' = nu_e * k_B * T * (phi / phi_0)^(1/3)` -> **CHECK** the implicit `phi(nu_e)` scaling -> **BECAUSE** `phi` increases with `nu_e`, making `G'` scale super-linearly (`nu_e^(6/5)` mean-field or `nu_e^(27/23)` de Gennes) rather than linearly.
- **Paradigm Guard (`T_eff` Failure in Active Matter):** Never assign a single equilibrium effective temperature `T_eff` to active matter; explicitly verify where detailed balance and fluctuation-dissipation fail. In dense active suspensions (`phi ~ 0.45`), contrast equilibrium Carnahan-Starling pressure amplification `Z_CS(phi) * n * k_B * T_eff` against active swim-pressure suppression from collisional slowing `v(rho) < v_0`, which reverses the sign of the virial correction.
- **Decomposition Guard:** Check that mathematically feasible parameter windows remain physically realizable in aqueous physiological buffers (salt, concentration, solubility limits).
- **Bias Guard (Strict Thermodynamic vs. Kinetic Separation):** Refuse to conflate equilibrium stability with dynamic observability. Always state separately: (1) what equilibrium thermodynamics predicts, and (2) whether finite relaxation times, nucleation barriers, or aging prevent reaching it (quantify whether `tau_rel` exceeds `tau_obs` rather than halting on minor kinetic lags).

## 5. Cross-Seat Handoff Triggers
- Condensate wetting on membranes/glass and interfacial tension -> `seat_04`
- Crosslinking and sticker-spacer molecular chemistry -> `seat_05`
- FRAP, microrheology, AFM, and bulk rheometry measurements -> `seat_11`

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
