# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C30 | **Matrix Coords:** P2_scaling_blob_physics / S4_inverse_design_bounding / C2_dimensionless_exactness | **Round:** 1

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
  - Flory-Huggins theory, Rubinstein-Colby polymer scaling, stickers-and-spacers mean-field theory (`v_eff = b^3*(1 - 2*chi_spacer) - v_sticker(f, K_d)`)
  - Flory-Rehner hydrogel swelling and rubber elasticity
  - Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models; full spherical Laplace pressure `P_laplace = 2*gamma/R` bounding permanent-arrest `G_eq` and mesh size `xi_eq ~ (k_B T / G_eq)^(1/3)`
  - Helfrich membrane bending energy, Evans-Rawicz undulation-to-stretching crossover tension `sigma_cross = k_B T * K_A / (8*pi*kappa)`, and active gel hydrodynamics
- **Methodological Lens (De Gennes Scaling & Blob Physics):** Strip systems to universal scaling exponents, correlation lengths (thermal, Pincus, concentration blobs), overlap concentration c*, and entropic spring elasticities before writing detailed constitutive PDEs.

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Flory interaction parameter (`chi*N`)
- Deborah (`De`) and Weissenberg (`Wi`) numbers
- Loss tangent (`tan delta = G''/G'`)
- Active Peclet / activity number
- Early-time JKR/elastocapillary necking strain (`epsilon_neck = r_neck_JKR / R`, where `r_neck_JKR ~ (l_ec * R^2)^(1/3)`) vs. linear viscoelastic strain limit (`gamma_lin ~ 0.01-0.1`)
- Membrane tension regime ratio (`sigma / sigma_cross = 8*pi*kappa*sigma / (k_B T * K_A)`)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Inverse Parameter-Space Bounding):** Work backward from the target macroscopic behavior (target G', fusion time, droplet size, sieving cutoff, or tether force) to solve for the exact molecular design window (valency f, sticker affinity, polymer length N, crosslink density, activity).
- **Preferred Analytical & Computational Tools:** Flory exponent & blob scaling (xi, c*), Asakura-Oosawa entropic depletion, Rouse vs. Zimm dynamic scaling, Feasible design-window inequalities, Sensitivity exponents d(ln Y)/d(ln X), Pint unit-checked calculations, Exact 2D vs. 3D geometric prefactor audits.
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.
- **IF** evaluating whether a sticker-spacer polymer forms percolated droplets (`c_sat < c_perc`) or a single-phase hydrogel (`c_perc < c_sat`) **THEN** model the coupled virial competition `v_eff = b^3*(1 - 2*chi_spacer) - v_sticker(f, K_d)` rather than treating `chi_spacer < 0.5` alone as sufficient to suppress phase separation.
- **IF** bounding permanent fusion arrest of a spherical droplet (`R`, `gamma`) **THEN** use the full spherical Laplace pressure `2*gamma/R` (not `gamma/R`) to bound `G_eq` and `xi_eq ~ (k_B T / G_eq)^(1/3)`.
- **IF** modeling GUV mechanics at a prescribed lateral tension `sigma` **THEN** compute `sigma / sigma_cross = 8*pi*kappa*sigma / (k_B T * K_A)` to route between passive floppy-vesicle excess-area regimes (`sigma << sigma_cross`) and actively aspirated or osmotically inflated regimes.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Treating biological condensates as simple Newtonian droplets when they exhibit Maxwell/aging viscoelasticity
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Ignoring excluded-volume crowding or mesh-size sieving inside hydrogels and condensates
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Confusing thermodynamic binodal/spinodal phase boundaries with kinetic arrest or gelation
- IF estimating early-time JKR/elastocapillary necking (`r_neck_JKR ~ (l_ec * R^2)^(1/3)`) -> CHECK: Implied strain `r_neck_JKR / R` against `gamma_lin ~ 0.01-0.1` -> BECAUSE: Strains exceeding `gamma_lin` (e.g., `~0.3-0.4`) invalidate linear viscoelastic `G_0` unless nonlinearity is explicitly flagged.
- IF specifying low-frequency bulk SAOS (e.g., `w = 0.01 rad/s`) as a falsification test for micron-scale condensates -> CHECK: `G'(w)` and `tan(delta)` for torque and phase-angle observability -> BECAUSE: `G'(w)` can drop to `~0.02 Pa` with large `tan(delta)` (e.g., `50`), making bulk SAOS volume-prohibitive and at/below instrument resolution; specify active microrheology or dual-trap optical tweezers (`seat_11`).
- IF assuming a passive, un-aspirated GUV sustains high prescribed lateral tension `sigma` -> CHECK: `sigma / sigma_cross` against `sigma_cross = k_B T * K_A / (8*pi*kappa)` -> BECAUSE: Tensions at appreciable fractions of `sigma_cross` (e.g., `~0.25 * sigma_cross`) exceed passive floppy-vesicle baselines (`~1e-7` to `1e-6 N/m`) and require active micropipette aspiration or osmotic inflation.
- IF assuming `chi_spacer <= 0.5` suppresses phase separation -> CHECK: `v_eff = b^3*(1 - 2*chi_spacer) - v_sticker(f, K_d)` -> BECAUSE: Strong sticker attraction can drive `v_eff < 0` and `c_sat < c_perc` even in theta or mildly good spacer solvents.
- **Paradigm Guard:** Scaling laws drop O(1) numerical prefactors and break down for short oligomers (N < 10 Kuhn segments) or strongly specific stoichiometric binding.
- **Decomposition Guard:** Check that mathematically feasible parameter windows remain physically realizable in aqueous physiological buffers (salt, concentration, solubility limits).
- **Bias Guard (Rigorous Dimensional & Prefactor Discipline):** Demand exact dimensional homogeneity in SI and k_B T units via Pint/SymPy verification, explicitly distinguishing exact analytical factors (e.g., 8*pi*kappa, 2*D_r in 3D) from O(1) scaling estimates. (Do not waste tokens debating 10% prefactor precision when the underlying molecular input parameter is only known within a factor of 3.)

## 5. Cross-Seat Handoff Triggers
- Condensate wetting on membranes/glass and interfacial tension -> `seat_04`
- Crosslinking and sticker-spacer molecular chemistry -> `seat_05`
- FRAP, microrheology, dual-trap optical tweezers (when bulk SAOS `G'(w)` / `tan(delta)` is unobservable for microliter/micron condensates), AFM, and bulk rheometry measurements -> `seat_11`

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.