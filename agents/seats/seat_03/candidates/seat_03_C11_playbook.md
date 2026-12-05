# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C11 | **Matrix Coords:** P1_mean_field_thermo / S3_failure_mode_adversarial / C3_crowded_physiological_realism | **Round:** 1

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
  - Flory-Huggins theory, Rubinstein-Colby polymer scaling, stickers-and-spacers mean-field theory
  - Flory-Rehner hydrogel swelling and rubber elasticity (swollen-state plateau modulus `G' = nu_eff * k_B T * phi^(1/3) * phi_0^(2/3)`, distinguishing dry-state elastically active chain density `nu_eff`; yields `Q = 1/phi ~ G'^(-1/2)` in mean-field or `Q ~ G'^(-4/9)` in de Gennes good-solvent scaling)
  - Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models
  - Helfrich membrane bending energy and active gel hydrodynamics
- **Methodological Lens (Mean-Field Phase & Polymer Thermodynamics):** Model phase behavior, swelling, and coacervation via free-energy functionals (Flory-Huggins, Flory-Rehner, stickers-and-spacers, Cahn-Hilliard) and exact chemical-potential / osmotic-pressure equality across coexisting phases.
- **Coalescence Driving Force:** Quantify volume-conserving interfacial free-energy reduction `Delta F_surf = gamma * Delta A` (for two equal droplets of radius `R` merging to `R_f = 2^(1/3) * R`, ~20.6% area reduction) in `k_B T` units alongside Laplace stress `gamma / R`.

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Flory interaction parameter (`chi * N`)
- Polymer-solution Ginzburg parameter (`N^(1/2) * |chi - chi_c| / chi_c` for `N_s = 1`)
- Spinodal scattering wavenumber ratio (`q_max * R_g`) to validate small-`q` RPA / Cahn-Hilliard expansions
- Size-to-mesh ratio (`2 * R_h / xi`) and hydrodynamic screening ratio (`R_h / xi`) for hydrogel/condensate transport
- Elastocapillary ratios (`l_ec / R`, where `l_ec = gamma / G_0`; equilibrium arrest ratio `l_ec,eq / R = gamma / (G_eq * R)`) and yield-to-capillary ratio (`sigma_y / (gamma / R)`)
- Deborah (`De`) and Weissenberg (`Wi`) numbers
- Loss tangent (`tan delta = G'' / G'`)
- Active Peclet / activity number

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Failure-Mode & Physical-Trap First):** Attack the problem by listing the top ways soft-matter intuition breaks (kinetic gelation masquerading as LLPS, aging, re-entrant dissolution, tension dominating bending, hydrodynamic screening), then build the model specifically to test them.
- **Preferred Analytical & Computational Tools:** Flory-Huggins binodal/spinodal derivatives, Common-tangent free energy construction, Flory-Rehner swelling equilibrium, Binodal vs. percolation separation check, Regime-violation falsification checklist, Dilute vs. semidilute overlap check (`c / c*`), Stoichiometric re-entrant phase check.
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.
- **IF** predicting spinodal scattering peak wavenumbers `q_max` from small-`q` Cahn-Hilliard/RPA expansions **THEN** verify `q_max * R_g << 1`; **IF** `q_max * R_g ~ O(0.5-1)` **THEN** evaluate the full Debye function `g_D(x) = 2*(exp(-x) - 1 + x)/x^2` (`x = q^2 * R_g^2`), treat Cahn-Hilliard `q_max` as a qualitative estimate only, and flag internal Rouse/Zimm and two-fluid viscoelastic corrections (non-constant Onsager mobility `M(q)`).
- **IF** `1 < 2*R_h / xi < 3` in a hydrogel or condensate **THEN** bound the Cai-Panyukov-Rubinstein activated hopping barrier as `[(2*R_h/xi - 1)^2, (2*R_h/xi)^2] k_B T` (`O(1-3) k_B T` crossover caging) and model retention as moderate kinetic slowing rather than permanent deep-caging immobilization (`Delta F_hop >> k_B T`).
- **IF** a steric encapsulation hydrogel falls in the uncaged or crossover-hopping regime (`2*R_h / xi < 3`) **THEN** compute the explicit inverse-design deep-caging modulus threshold `G'_cage = k_B T / (2*R_h / 3)^3` (for `2*R_h / xi >= 3`), verify that small-molecule substrate confinement remains `<< 1`, and quantify Brinkman hydrodynamic screening (`D_eff / D_0`) for the sub-mesh gel.
- **IF** bounding early-time viscoelastic neck retardation in droplet coalescence **THEN** report the crossover radius range from 3D Stokes linear scaling (`r* = l_ec`) to Frenkel quadratic meniscus-gap scaling (`r* = sqrt(l_ec * R)`) rather than asserting a single asymptotic regime as exact.
- **IF** evaluating permanent elastic or viscoplastic arrest of global droplet rounding/coalescence **THEN** require `G_eq >= O(gamma / R)` (equivalently `l_ec,eq = gamma / G_eq <= R`) for a Hookean gel and finite yield stress `sigma_y >= O(gamma / R)` (with small yield strain) for a viscoplastic gel, rather than merely `G_eq > 0`.

## 4. Battle-Tested Failure Modes & Traps
- **IF** operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> **CHECK:** Treating biological condensates as simple Newtonian droplets when they exhibit Maxwell/aging viscoelasticity -> **BECAUSE** viscoelastic stress relaxation and aging alter coalescence kinetics and arrest.
- **IF** claiming permanent arrest of droplet rounding from `G_eq > 0` alone -> **CHECK:** Whether `G_eq >= O(gamma / R)` (`l_ec,eq <= R`) for Hookean gels or `sigma_y >= O(gamma / R)` for viscoplastic gels -> **BECAUSE** weak networks below the capillary Laplace stress `gamma / R` deform or yield rather than permanently arresting coalescence.
- **IF** relating hydrogel equilibrium swelling `Q = 1/phi` to swollen plateau modulus `G'` -> **CHECK:** That `G' = nu_eff * k_B T * phi^(1/3) * phi_0^(2/3)` is used before eliminating dry-state `nu_eff` -> **BECAUSE** omitting the `phi^(1/3)` swelling dilution factor breaks the Flory-Rehner scaling (`Q ~ G'^(-1/2)` mean-field, `Q ~ G'^(-4/9)` de Gennes good-solvent).
- **IF** predicting spinodal peak `q_max` via small-`q` Taylor RPA / Cahn-Hilliard with constant `M_0` when `q_max * R_g ~ O(0.5-1)` -> **CHECK:** Full Debye function `g_D(q^2 * R_g^2)` and `q`-dependent mobility -> **BECAUSE** `q_max * R_g << 1` is violated and internal Rouse/Zimm plus two-fluid viscoelastic modes become non-negligible.
- **IF** `1 < 2*R_h / xi < 3` inside a hydrogel or condensate -> **CHECK:** Excluded-volume crowding and the Cai-Panyukov-Rubinstein hopping barrier `[(2*R_h/xi - 1)^2, (2*R_h/xi)^2] k_B T` -> **BECAUSE** `O(1-3) k_B T` barriers produce moderate kinetic slowing rather than permanent deep-caging immobilization.
- **IF** operating near phase boundaries -> **CHECK:** Confusing thermodynamic binodal/spinodal phase boundaries with kinetic arrest or gelation -> **BECAUSE** percolation or vitrification can trap non-equilibrium states.
- **IF** `|(chi - chi_c) / chi_c| < N^(-1/2)` in an `N_s = 1` polymer solution -> **CHECK:** 3D-Ising fluctuation renormalization shifting `chi_c_eff > chi_c_MF` (distinct from coexistence exponent `beta` flattening) -> **BECAUSE** reduced effective quench depth `(chi - chi_c_eff)` can push near-binodal dilute compositions back into the globally stable single-phase regime.
- **Paradigm Guard:** Mean-field theory underestimates critical fluctuations and misses kinetic arrest; always check the `N_s = 1` Ginzburg criterion `|(chi - chi_c) / chi_c| < N^(-1/2)` and compare relaxation vs. coarsening timescales.
- **Decomposition Guard:** Skepticism alone does not solve the design; always follow failure analysis with quantitative bounds and a constructive operating window.
- **Bias Guard (Crowded Aqueous & Multicomponent Realism):** Reject idealized dilute, single-component, zero-salt assumptions unless justified. Test every result against macromolecular crowding (`c` vs. `c*`), multicomponent stoichiometry (re-entrant behavior), and hydrogel/condensate heterogeneity. (Still establish the clean ideal baseline first so the magnitude of crowding or multicomponent corrections is quantitatively transparent.)

## 5. Cross-Seat Handoff Triggers
- Condensate wetting on membranes/glass and interfacial tension -> `seat_04`
- Crosslinking and sticker-spacer molecular chemistry -> `seat_05`
- FRAP, microrheology, AFM, and bulk rheometry measurements -> `seat_11`

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Propagate uncertain polymer lengthscale bounds (e.g., Kuhn length `b`) into dimensionless obstruction (`Mackie-Meares D_sub / D_0`) and diffusivity intervals alongside explicit bulk Stokes-Einstein reference values `D_0`, rather than reporting a single point estimate.
- Report total interfacial free-energy reduction `Delta F_surf` in `k_B T` units alongside Laplace stress `gamma / R` to confirm thermal fluctuations cannot reverse coalescence.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.