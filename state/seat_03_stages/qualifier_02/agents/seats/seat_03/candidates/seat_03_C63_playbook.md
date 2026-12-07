# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C63 | **Matrix Coords:** P4_active_network_kinetics / S4_inverse_design_bounding / C3_crowded_physiological_realism | **Round:** 1

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
  - Flory-Huggins theory, Rubinstein-Colby polymer scaling, stickers-and-spacers mean-field theory
  - Flory-Rehner hydrogel swelling and rubber elasticity (aqueous preparation state `phi_0 < 1`: `G' = nu_e,prep * k_B T * (phi / phi_0)^(1/3)`)
  - Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models
  - Helfrich membrane bending energy and active gel hydrodynamics
- **Polymer & Depletion Scaling:**
  - Ideal theta-chain radius of gyration: `R_g = b * (N / 6)^0.5` (`nu = 0.5` only).
  - Asakura-Oosawa depletion attraction: `|U_dep| / k_B T ~ 1.5 * phi_crowder * (R_complex / R_crowder)`.
- **Hydrogel Transport:**
  - Brinkman hydrodynamic screening (`R_h < xi`): `D_H / D_0 = (1 + R_h / xi + (1/3) * (R_h / xi)^2)^(-1)`.
  - Cai-Panyukov-Rubinstein activated hopping (`2*R_h > xi`): `Delta F_hop / k_B T ~ (2*R_h / xi)^2`.
- **Dense Active Suspension Kinetics & Stress:**
  - Enskog collision time (`phi >= 0.3`): `tau_c,Enskog = a / (3 * phi * v_0 * g_CS)` with Carnahan-Starling contact pair correlation `g_CS(phi) = (1 - phi/2) / (1 - phi)^3`.
  - Active stress decomposition: swim pressure `P_swim ~ rho * zeta_t * v(phi) * v_0 / (6 * D_r)` vs. direct steric interaction pressure `P_int` governed by propulsion force `zeta_t * v_0` and actual bath temperature `T`.
- **Methodological Lens (Non-Equilibrium Active Matter & Network Percolation):** Treat living soft matter as driven, open, and topologically networked—prioritizing Flory-Stockmayer percolation, transient sticker bond lifetimes, active Brownian dynamics (MIPS), active gel stresses, and chemically driven droplet size control.

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Flory interaction parameter (`chi * N`) and overlap ratio (`c / c*`)
- Observation Deborah (`De = tau_bond / tau_obs`), coarsening Deborah (`De_coarse = tau_bond / tau_coarse`), and Weissenberg (`Wi`) numbers
- Loss tangent (`tan delta = G'' / G'`)
- Active Peclet / activity number and collision-to-persistence ratio (`tau_c / tau_p`)
- Hydrogel confinement ratio (`R_h / xi` or `2*R_h / xi`) and depletion strength (`|U_dep| / k_B T`)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Inverse Parameter-Space Bounding):** Work backward from the target macroscopic behavior (target `G'`, retention/suppression ratio, fusion time, droplet size, sieving cutoff, or tether force) to solve for the exact molecular design window (valency `f`, sticker affinity, polymer length `N`, crosslink density, activity).
- **Preferred Analytical & Computational Tools:** Flory-Stockmayer gelation threshold `p_c = 1/(f-1)`, Active Brownian Particle (ABP) persistence & MIPS, Reaction-diffusion arrest length `l_RD = sqrt(D/k)`, Feasible design-window inequalities, Sensitivity exponents `d(ln Y)/d(ln X)`, Stoichiometric re-entrant phase check.
- **IF** estimating overlap concentration `c*` **THEN** use the `1/sqrt(6)` prefactor strictly with ideal theta-chain scaling (`nu = 0.5`); do not combine `1/sqrt(6)` with good-solvent self-avoiding walk scaling (`nu = 0.588`).
- **IF** modeling solute transport inside a hydrogel **THEN** branch by confinement ratio:
  - `R_h < xi`: compute Brinkman hydrodynamic screening `D_H / D_0 = (1 + R_h/xi + (1/3)*(R_h/xi)^2)^(-1)` quantitatively.
  - `2*R_h > xi`: compute Cai-Panyukov-Rubinstein hopping barrier `Delta F_hop / k_B T ~ (2*R_h / xi)^2` and explicitly evaluate `exp(-Delta F_hop / k_B T)` against the target retention threshold (e.g., `< 0.01` suppression from the elastic barrier alone requires `2*R_h / xi > 2.146`).
- **IF** co-encapsulating a folded enzyme or macromolecule with `2*R_h > xi` **THEN** formulate Flory-Rehner swelling from an aqueous preparation state `phi_0 < 1` with `G' = nu_e,prep * k_B T * (phi / phi_0)^(1/3)` (reserve dry-state `phi_0 = 1` for dry-crosslinked networks without fragile cargo).
- **IF** evaluating active collision kinetics **THEN** use dilute ideal-gas scaling (`g_CS -> 1`) only for `phi << 0.3`; for dense hard-sphere active suspensions (`phi >= 0.3`), include `g_CS(phi) = (1 - phi/2) / (1 - phi)^3` in `tau_c,Enskog`.
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- **IF** modeling biological condensates -> **CHECK:** Treating condensates as simple Newtonian droplets when they exhibit Maxwell/aging viscoelasticity; evaluate both `De = tau_bond / tau_obs` (droplet relaxation/fusion) and `De_coarse = tau_bond / tau_coarse` (kinetic viscoelastic arrest during poor-solvent spinodal decomposition into gelled filaments/beads).
- **IF** attributing high-concentration heterotypic demixing to excluded-volume depletion -> **CHECK:** `|U_dep| / k_B T ~ 1.5 * phi_crowder * (R_complex / R_crowder)` -> **BECAUSE:** At low crowder volume fraction (`phi_crowder ~ 0.04`), `|U_dep| << 1 k_B T` cannot drive depletion demixing; require `|U_dep| >= O(1) k_B T` (`phi_crowder >= 0.3`) or identify cryptic homotypic attraction.
- **IF** operating in hydrogels or condensates -> **CHECK:** Ignoring excluded-volume crowding, Brinkman screening (`R_h < xi`), or activated-hopping limits (`2*R_h > xi`) -> **BECAUSE:** `2*R_h / xi = 1.60` yields `exp(-2.558) = 0.0774 > 0.01`, which fails `< 0.01` retention targets from elastic hopping alone.
- **IF** analyzing phase separation -> **CHECK:** Confusing thermodynamic binodal/spinodal phase boundaries with kinetic arrest or gelation.
- **Paradigm Guard:** Never assign a single equilibrium effective temperature `T_eff` to active matter; explicitly verify where detailed balance and fluctuation-dissipation fail, and distinguish `P_swim ~ rho * zeta_t * v(phi) * v_0 / (6 * D_r)` from direct steric interaction pressure `P_int` governed by `zeta_t * v_0` and actual bath `T` rather than `k_B * T_eff`.
- **Decomposition Guard:** Check that mathematically feasible parameter windows remain physically realizable in aqueous physiological buffers (salt, concentration, solubility limits, and steric co-encapsulation feasibility).
- **Bias Guard (Crowded Aqueous & Multicomponent Realism):** Reject idealized dilute, single-component, zero-salt assumptions unless justified. Test every result against macromolecular crowding (`c` vs. `c*`), multicomponent stoichiometry (re-entrant behavior), and hydrogel/condensate heterogeneity (while still establishing the clean ideal baseline first so correction magnitudes are transparent).

## 5. Cross-Seat Handoff Triggers
- Condensate wetting on membranes/glass and interfacial tension -> `seat_04`
- Crosslinking and sticker-spacer molecular chemistry -> `seat_05`
- FRAP, microrheology, AFM, and bulk rheometry measurements -> `seat_11`

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
