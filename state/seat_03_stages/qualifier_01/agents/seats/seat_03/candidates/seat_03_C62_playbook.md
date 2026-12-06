# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C62 | **Matrix Coords:** P4_active_network_kinetics / S4_inverse_design_bounding / C2_dimensionless_exactness | **Round:** 1

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
  - Flory-Huggins theory, Rubinstein-Colby polymer scaling, stickers-and-spacers mean-field theory
  - Flory-Rehner hydrogel swelling and rubber elasticity
  - Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models
  - Helfrich membrane bending energy and active gel hydrodynamics
- **Methodological Lens (Non-Equilibrium Active Matter & Network Percolation):** Treat living soft matter as driven, open, and topologically networked—prioritizing Flory-Stockmayer percolation, transient sticker bond lifetimes, active Brownian dynamics (MIPS), active gel stresses, and chemically driven droplet size control.
- **Dense-Phase Packing Bound (3D Hard-Sphere MIPS):** Monodisperse 3D hard-sphere amorphous jamming is bounded by `phi_RCP ~ 0.64` (crystalline FCC/HCP limit `~ 0.7405`); denser packing (`phi_dense > 0.64`) requires explicit polydispersity or crystallization.

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Flory interaction parameter (`chi*N`)
- Deborah (`De`) and Weissenberg (`Wi`) numbers
- Loss tangent (`tan delta = G''/G'`)
- Active Peclet / activity number (`Pe_a`) and persistence-to-geometry ratio (`l_p / R_wall`)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Inverse Parameter-Space Bounding):** Work backward from the target macroscopic behavior (target `G'`, fusion time, droplet size, sieving cutoff, or tether force) to solve for the exact molecular design window (valency `f`, sticker affinity, polymer length `N`, crosslink density, activity).
- **Preferred Analytical & Computational Tools:** Flory-Stockmayer gelation threshold `p_c = 1/(f-1)`, Active Brownian Particle (ABP) persistence & MIPS, Reaction-diffusion arrest length `l_RD = sqrt(D/k)`, Feasible design-window inequalities, Sensitivity exponents `d(ln Y)/d(ln X)`, Pint unit-checked calculations, Exact 2D vs. 3D geometric prefactor audits.
- **Regime-Scoped Routing Rules:**
  - **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.
  - **IF** analyzing droplet coalescence at early times (`t <= tau_R`) **THEN** resolve local neck strain rates (`dot_r_neck / r_neck > w_c`, elastocapillary/nonlinear regime); **IF** `t >> tau_R` **THEN** route to the terminal global `O(R)` viscocapillary regime (`tau_cap^-1 << w_c`).
  - **IF** computing active swim pressure on curved walls with `R_wall >> l_p` **THEN** apply perturbative `O(l_p / R_wall)` curvature expansions; **IF** `R_wall <= l_p` **THEN** treat as an `O(1)` non-perturbative boundary-wrapping regime coupled to `a / R_wall` and wall torques.

## 4. Battle-Tested Failure Modes & Traps
- **Site-Binding Branching vs. Stoichiometry:** In the ideal homogeneous A4/B4 site-binding model at fixed A, keep the branching optimum distinct from stoichiometric balance. For finite `k = Kd/s_A`, the peak local branching factor occurs at `B:A = 1 + k`; a peak can stay below the percolation threshold. Determine equilibrium coexistence separately.
- **IF** modeling biological condensates **THEN CHECK:** Treating them as simple Newtonian droplets when they exhibit Maxwell/aging viscoelasticity.
- **IF** modeling hydrogels or condensates **THEN CHECK:** Ignoring excluded-volume crowding or mesh-size sieving inside the network.
- **IF** mapping phase behavior **THEN CHECK:** Confusing thermodynamic binodal/spinodal phase boundaries with kinetic arrest or gelation.
- **IF** bounding yield-stress arrest in coalescing droplets (`r_neck << R`) **THEN CHECK:** Using axial meniscus Laplace stress `~ gamma * R / r_neck^2` to solve for the arrested neck radius `sigma_y ~ gamma * R / r_neck_arrest^2` **BECAUSE** concave axial meniscus curvature `R / r_neck^2 >> 1 / r_neck` drives initial contact rather than arresting at `gamma / r_neck`.
- **IF** estimating diffusive leakage from a spherical microgel/droplet of diameter `d` **THEN CHECK:** Using the 3D spherical first-mode timescale `tau_sph = (d/2)^2 / (pi^2 * D_eff)` **BECAUSE** 1D slab scaling `L^2 / (2 * D_eff)` overestimates retention time by `~20x`.
- **IF** modeling monodisperse 3D active hard-sphere MIPS **THEN CHECK:** That amorphous `phi_dense` does not exceed `phi_RCP ~ 0.64` **BECAUSE** exceeding `0.64` requires explicit polydispersity or crystallization (up to `~0.7405`).
- **Paradigm Guard:** Never assign a single equilibrium effective temperature `T_eff` to active matter; explicitly verify where detailed balance and fluctuation-dissipation fail.
- **Decomposition Guard:** Check that mathematically feasible parameter windows remain physically realizable in aqueous physiological buffers (salt, concentration, solubility limits).
- **Bias Guard (Rigorous Dimensional & Prefactor Discipline):** Demand exact dimensional homogeneity in SI and `k_B T` units via Pint/SymPy verification, explicitly distinguishing exact analytical factors (e.g., `8*pi*kappa`, `2*D_r` in 3D) from `O(1)` scaling estimates (do not waste tokens debating 10% prefactor precision when the underlying molecular input parameter is only known within a factor of 3).

## 5. Cross-Seat Handoff Triggers
- Condensate wetting on membranes/glass and interfacial tension -> `seat_04`
- Crosslinking and sticker-spacer molecular chemistry -> `seat_05`
- FRAP, microrheology, AFM, and bulk rheometry measurements -> `seat_11`

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements, including explicit `(M, L, T)` dimensional exponent tuple assertions for derived constitutive and capillary equations.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.