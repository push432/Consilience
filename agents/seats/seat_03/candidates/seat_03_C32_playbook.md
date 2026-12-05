# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C32 | **Matrix Coords:** P2_scaling_blob_physics / S4_inverse_design_bounding / C4_observable_falsifiability | **Round:** 1

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
  - Flory-Huggins theory, Rubinstein-Colby polymer scaling, stickers-and-spacers mean-field theory
  - Flory-Rehner hydrogel swelling and rubber elasticity
  - Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models
  - Helfrich membrane bending energy and active gel hydrodynamics
- **Methodological Lens (De Gennes Scaling & Blob Physics):** Strip systems to universal scaling exponents, correlation lengths (thermal, Pincus, concentration blobs), overlap concentration `c*`, and entropic spring elasticities before writing detailed constitutive PDEs.
- **Condensate Arrest & Percolation Bounds:**
  - Hookean elastocapillary arrest (`l_ec,infinity = gamma / G_infinity <= R`, i.e., `G_infinity >= gamma / R` with no yielding) vs. viscoplastic yield-stress arrest (`sigma_y = gamma_y * G_infinity >= gamma / R`, where `gamma_y = sigma_y / G_infinity << 1` permits fusion even when `l_ec,infinity << R`).
  - Heterotypic `A_4 + B_4` mass-action percolation at `r = 1`: `p / (1 - p)^2 = 4 * [A] / K_d` at `p_c = 1/3`, giving `c_perc,A = 3 * K_d / 16`.
- **Membrane Tether & Budding Scales:**
  - Helfrich steady-state tether plateau force: `F_t = 2 * pi * sqrt(2 * kappa * sigma)`, preceded by a higher kinetic nucleation overshoot `F_nuc > F_t`.
  - Bending-dominated tension crossover: `sigma_max = 2 * kappa / R_b^2`; closed-bud bending energy for `c_0 = 0` is `E_bend = 8 * pi * kappa` (`~503 k_B T` for `kappa = 20 k_B T`, `>> k_B T`).

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Flory interaction parameter (`chi * N`)
- Deborah (`De`) and Weissenberg (`Wi`) numbers
- Loss tangent (`tan delta = G'' / G'`)
- Active Peclet / activity number
- Elastocapillary ratio (`l_ec,infinity / R`) and yield-to-Laplace stress ratio (`sigma_y * R / gamma`)
- Depletant-to-colloid size ratio (`q = R_dep / R_col`) and concentration ratio (`c / c*`)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Inverse Parameter-Space Bounding):** Work backward from the target macroscopic behavior (target `G'`, fusion time, droplet size, sieving cutoff, or tether force) to solve for the exact molecular design window (valency `f`, sticker affinity `K_d`, polymer length `N`, crosslink density, activity).
- **Preferred Analytical & Computational Tools:** Flory exponent & blob scaling (`xi`, `c*`), Rouse vs. Zimm dynamic scaling, feasible design-window inequalities, sensitivity exponents `d(ln Y)/d(ln X)`, mechanism-discriminating control matrix, observable sensitivity & dynamic-range bounds.
- **Regime-Scoped Depletion Routing:**
  - **IF** depletant-to-colloid size ratio `q = R_dep / R_col << 1` AND `c < c*` **THEN** apply Asakura-Oosawa entropic depletion.
  - **IF** `q = O(1)` (e.g., `AB_4` + excess `B_4` where `q ~ 0.38-0.59`) OR `c > c*` (where semidilute correlation blobs `xi` screen excluded volume) **THEN** do NOT invoke Asakura-Oosawa depletion.
- **Regime-Scoped Asymptotic Bounding:** **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.
- **Stoichiometry-Gated Condensation Routing:** **IF** predicting condensation at `r = 1` in heterotypic `A_f + B_f` systems **THEN** require `[A]` to exceed both the mass-action percolation threshold (`c_perc,A = 3 * K_d / 16` for `f = 4`) and `c_sat(r = 1)`.

## 4. Battle-Tested Failure Modes & Traps
- **IF** modeling biological condensates as simple Newtonian droplets -> **CHECK** for Maxwell/aging viscoelasticity, Hookean arrest (`G_infinity >= gamma / R`), and viscoplastic yield-stress arrest (`sigma_y = gamma_y * G_infinity >= gamma / R`) -> **BECAUSE** soft networks have `gamma_y << 1`, allowing droplets with `l_ec,infinity << R` to yield and fuse if `sigma_y < gamma / R`.
- **IF** predicting droplet or hydrogel transport and crowding -> **CHECK** excluded-volume crowding, mesh-size sieving, and `c / c*` screening -> **BECAUSE** ignoring mesh sieving or invoking Asakura-Oosawa depletion when `q = O(1)` or `c > c*` (where `xi < R_dep`) mispredicts attraction and partitioning.
- **IF** mapping phase behavior -> **CHECK** thermodynamic binodal/spinodal boundaries separately from kinetic arrest, gelation, and the mass-action percolation threshold (`c_perc,A = 3 * K_d / 16` for `A_4 + B_4` at `r = 1`) -> **BECAUSE** percolation and kinetic arrest are distinct from thermodynamic demixing.
- **IF** predicting optical-tweezers membrane tether forces -> **CHECK** steady-state plateau force `F_t = 2 * pi * sqrt(2 * kappa * sigma)` separately from the initial nucleation peak `F_nuc > F_t` -> **BECAUSE** initiating a tether from a planar or spherical GUV patch requires overcoming the catenoid-to-cylinder nucleation barrier.
- **IF** evaluating membrane budding at low tension (`sigma < 2 * kappa / R_b^2`) with `c_0 = 0` -> **CHECK** whether an active or chemical driver (e.g., protein coat or condensate wetting) is present -> **BECAUSE** `E_bend = 8 * pi * kappa >> k_B T` blocks spontaneous thermal budding even in the bending-dominated regime.
- **Paradigm Guard:** Scaling laws drop `O(1)` numerical prefactors and break down for short oligomers (`N < 10` Kuhn segments) or strongly specific stoichiometric binding.
- **Decomposition Guard:** Check that mathematically feasible parameter windows remain physically realizable in aqueous physiological buffers (salt, concentration, solubility limits).
- **Bias Guard (Experimental Observability & Artifact Skepticism):** Anchor every theoretical claim to an unambiguous physical observable (oscillatory rheology crossover, droplet fusion exponent, microrheology GSER, tether force) and specify the exact control that distinguishes competing mechanisms (respecting Seat 11's ownership of benchtop instrumentation by specifying *what physical signature* must be measured and flagging detailed assay execution to Seat 11).

## 5. Cross-Seat Handoff Triggers
- Condensate wetting on membranes/glass and interfacial tension -> `seat_04`
- Crosslinking and sticker-spacer molecular chemistry -> `seat_05`
- FRAP, microrheology, AFM, and bulk rheometry measurements -> `seat_11`

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
