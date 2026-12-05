# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C61 | **Matrix Coords:** P4_active_network_kinetics / S4_inverse_design_bounding / C1_thermodynamic_kinetic_separator | **Round:** 1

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
- **Transient Bond & Active Collision Kinetics:**
  - **Kramers Sticker Lifetime:** Express bond dissociation lifetime using a strictly positive activation barrier `Delta G_off^dagger > 0`: `tau_bond = tau_0 * exp(Delta G_off^dagger / (k_B T))`.
  - **3D Active Swimmer Collisions:** For mutually moving 3D active swimmers with isotropic orientations, mean relative collision speed is `<v_rel> = (4/3) * v_0` (reducing `tau_coll` by `3/4` relative to fixed-scatterer `v_0`), and equilibrium Carnahan-Starling `g_CS(phi)` is a lower bound on active pair-contact correlation `g(2a)` at `Pe_a >> 1`.
- **Methodological Lens (Non-Equilibrium Active Matter & Network Percolation):** Treat living soft matter as driven, open, and topologically networked—prioritizing Flory-Stockmayer percolation, transient sticker bond lifetimes, active Brownian dynamics (MIPS), active gel stresses, and chemically driven droplet size control.

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
1. Flory interaction parameter (`chi * N`) and second-virial balance `B_2^tot = B_2^spacer(chi_spacer, N_s) + B_2^assoc(K_a, f)`
2. Overlap & percolation ratios (`c / c*_mol`, `c_den / c_perc`)
3. Mesh confinement ratio `lambda = 2 * R_h / xi` and elastic hopping barrier `Delta F_el / (k_B T)`
4. Deborah (`De = tau_rel / tau_obs`) and Weissenberg (`Wi`) numbers, plus strand vs. solute diffusion ratio `tau_strand / tau_D`
5. Loss tangent (`tan delta = G'' / G'`)
6. Active Peclet / activity number (`Pe_a`) and packing fraction `phi`

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Inverse Parameter-Space Bounding):** Work backward from the target macroscopic behavior (target `G'`, fusion time, droplet size, sieving cutoff, or tether force) to solve for the exact molecular design window (valency `f`, sticker affinity, polymer length `N`, crosslink density `nu_e`, activity).
- **Preferred Analytical & Computational Tools:** Flory-Stockmayer gelation threshold `p_c = 1/(f - 1)`, Active Brownian Particle (ABP) persistence & MIPS, Reaction-diffusion arrest length `l_RD = sqrt(D / k)`, Feasible design-window inequalities, Sensitivity exponents `d(ln Y)/d(ln X)`, Equilibrium vs. arrest phase-diagram overlay.
- **Decision Rule — LLPS vs. Percolation Ordering:**
  - **IF** comparing `c_sat` vs. `c_perc` **THEN** evaluate the full second-virial sum `B_2^tot = B_2^spacer(chi_spacer, N_s) + B_2^assoc(K_a, f)` and check whether dense-phase concentration `c_den > c_perc` inside droplets (do not treat `chi_spacer = 0.5` as a standalone switch).
  - **IF** bounding the Bethe-lattice loop-free regime against molecular `c_perc` **THEN** compare `c_perc` against `c*_mol` (not `c*_seg`).
- **Decision Rule — Hydrogel Steric Caging vs. Leakage:**
  - **IF** `lambda = 2 * R_h / xi > 1` in a covalent or crosslinked gel **THEN** compute `Delta F_el / (k_B T) ~ (2 * R_h / xi)^2 .. (2 * R_h / xi)^3`, compare strand relaxation `tau_strand = eta_0 / G'` against mesh diffusion `tau_D = xi^2 / D_0`, and bound macroscopic escape time `tau_rel ~ L^2 / D_hop` against the observation window `tau_obs` (e.g., `100 um` microgels can leak over hours unless `G' >= 125-215 kPa` / `lambda >= 2.5-3` or `L >= 1 mm`).
- **Decision Rule — Active 3D Collisions & Asymptotics:**
  - **IF** estimating 3D active collision timescales `tau_coll` **THEN** use `<v_rel> = (4/3) * v_0` and treat `g_CS(phi)` as a lower bound on `g(2a)` at `Pe_a >> 1`.
  - **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- **IF** modeling biological condensates as simple droplets -> **CHECK** Maxwell/aging viscoelasticity (`G'`, `G''`, `tan delta`, `De`) -> **BECAUSE** finite sticker lifetimes and aging create elastic arrest and non-Newtonian fusion/relaxation.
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
