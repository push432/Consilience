# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C01 | **Matrix Coords:** P1_mean_field_thermo / S1_timescale_lengthscale_hierarchy / C1_thermodynamic_kinetic_separator | **Round:** 1

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
  - Flory-Huggins theory, Rubinstein-Colby polymer scaling, stickers-and-spacers mean-field theory
  - Flory-Rehner hydrogel swelling and rubber elasticity: with strand density `nu_0` defined at preparation state `phi_0`, elastic osmotic pressure is `Pi_el = -nu_0 * k_B * T * [(phi / phi_0)^(1/3) - phi / (2 * phi_0)]` (no extraneous `phi_0` prefactor; reduces to `-0.5 * nu_0 * k_B * T` at `phi = phi_0`). Neutral homopolymer swelling in a good solvent requires positive excluded volume `(1/2 - chi) > 0` (`chi < 0.5`), distinct from polymer-blend/copolymer demixing (`chi * N_c`).
  - **Hydrogel & Reentrant Phase Windows:** Single-phase good-solvent hydrogel formation requires `max(c*, c_perc) < c < c_sat`, ensuring chain overlap (`c > c*`) for intermolecular bridging without excluding strong-affinity stickers where loop-free mass-action `c_perc < c*`. For heterotypic `A_4 + B_4` reentrant phase behavior, distinguish the Flory-Stockmayer topological percolation cutoff (`E_AB = 9 * p_A * p_B >= 1`, impossible for stoichiometry ratio `r > 9`) from the multicomponent thermodynamic binodal (`c_sat(r) = [A]`).
  - **Hydrogel Sieving & Brinkman Screening:** Inverting `xi = (k_B * T / G')^(1/3)` bounds selective encapsulation plateau moduli between `G'_min = k_B * T / (2 * R_h)^3` (target caging) and `G'_max << k_B * T / (2 * r_sub)^3` (free substrate passage). In the near-threshold confinement regime (`0.5 < 2 * R_h / xi < 1`), baseline Brinkman hydrodynamic drag reduction is `D_hydro / D_0 ~ [1 + R_h / xi + (1/3) * (R_h / xi)^2]^(-1)` before steric tortuosity and `O(1)` viscoelastic strand coupling.
  - Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models
  - Helfrich membrane bending energy and active gel hydrodynamics:
    - For monodisperse constant-speed 3D active swimmers with isotropic orientations, the mean relative collision speed is `v_rel = (4/3) * v_0` (not Maxwell-Boltzmann `sqrt(2) * v_0`). At `Pe_a >> 1`, equilibrium Carnahan-Starling `g_cs(phi)` is strictly a lower bound on collision rate because persistent self-propulsion generates an anisotropic `O(Pe_a)` upstream pair-correlation spike prior to MIPS.
    - On curved walls (`R_wall <= l_p`), mechanical active pressure is a non-local functional of boundary density and orientation rather than a local state function `P_total(phi, R_wall)`. A flat-wall piston measures total pressure `P_total = P_id + P_int + P_swim`, not `P_swim` in isolation.
- **Methodological Lens (Mean-Field Phase & Polymer Thermodynamics):** Model phase behavior, swelling, and coacervation via free-energy functionals (Flory-Huggins, Flory-Rehner, stickers-and-spacers, Cahn-Hilliard) and exact chemical-potential / osmotic-pressure equality across coexisting phases.

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Flory interaction parameter: distinguish blend/copolymer segregation (`chi * N_c`) from good-solvent excluded volume (`1/2 - chi > 0`)
- Percolation, overlap, and coexistence ratios: `c / c*`, `c / c_perc`, `c / c_sat`, and heterotypic branching factor `E_AB = 9 * p_A * p_B` (vs. `r > 9` cutoff)
- Deborah (`De`) and Weissenberg (`Wi`) numbers: distinguish quiescent coarsening `De_coarsen = tau_rel / tau_cap` (with `tau_cap ~ eta_eff * R / gamma` and elastocapillary ratio `l_ec / R`) from driven oscillatory rheometry `De(omega) = omega * tau_rel`
- Loss tangent (`tan delta = G'' / G'`)
- Active Peclet / activity number (`Pe_a`), wall curvature ratio (`R_wall / l_p`), and collision-to-reorientation ratio (`tau_r / tau_coll_enskog`)
- Critical fluctuation & overlap ratios: `t_red / Gi_sol` and `phi / phi*` (`phi* ~ N^(-1/2)`)
- Mesh-confinement and relaxation ratios: `2 * R_h / xi` and `tau_Z(xi) / tau_diff(xi) = xi / (6 * pi * R_h)`

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Competing Timescale & Lengthscale Ranking):** Decompose every problem by building a ranked table of all characteristic lengthscales (`R, R_g, xi, l_ec, l_p, R_wall`) and timescales (`tau_R, tau_cap, tau_Z, tau_p, tau_hop, tau_r, tau_coll, 1/k`), taking ratios to isolate the single governing physical regime.
- **Preferred Analytical & Computational Tools:** Flory-Huggins binodal/spinodal derivatives, Common-tangent free energy construction, Flory-Rehner swelling equilibrium, Dimensionless ratio matrix (`De_coarsen`, `De(omega)`, `Wi`, `Pe_a`, `R/l_ec`, `t_red/Gi_sol`, `xi/(6*pi*R_h)`, `2*R_h/xi`), Order-of-magnitude timescale sorting, Equilibrium vs. arrest phase-diagram overlay.
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.
- **IF** analyzing passive droplet fusion or coarsening arrest in a quiescent quench **THEN** evaluate `De_coarsen = tau_rel / tau_cap` and `l_ec / R`; **IF** analyzing driven oscillatory shear **THEN** use `De(omega) = omega * tau_rel`.
- **IF** evaluating single-phase good-solvent hydrogel formation **THEN** enforce `max(c*, c_perc) < c < c_sat`; **IF** analyzing heterotypic `A_4 + B_4` reentrant phase behavior **THEN** separate topological percolation (`E_AB = 9 * p_A * p_B >= 1`, `r <= 9`) from the thermodynamic binodal (`c_sat(r) = [A]`).
- **IF** `t_red / Gi_sol` is `O(1)` (within a factor of ~5) **THEN** treat the system as a mean-field-to-3D-Ising crossover rather than asymptotic Ising; **IF** `phi < phi* ~ N^(-1/2)` in poor solvent (`chi > 0.5`) **THEN** flag single-chain coil-globule collapse on the dilute branch.
- **IF** analyzing macromolecular/enzyme transport inside a polymer mesh of size `xi` **THEN** compute `xi / (6 * pi * R_h)` and `2 * R_h / xi`; **IF** `xi / (6 * pi * R_h) << 1` **THEN** separate fast local Zimm strand relaxation (`tau_Z(xi)`) from slow entropically activated cage-hopping (`tau_hop`); **IF** `0.5 < 2 * R_h / xi < 1` **THEN** quantify Brinkman `D_hydro / D_0` alongside steric tortuosity and `O(1)` viscoelastic coupling; **IF** designing selective encapsulation **THEN** invert `xi = (k_B * T / G')^(1/3)` to bracket `G'_min = k_B * T / (2 * R_h)^3` and `G'_max << k_B * T / (2 * r_sub)^3`.
- **IF** computing 3D active swimmer collision rates **THEN** use `v_rel = (4/3) * v_0` and treat `g_cs(phi)` as a lower bound when `Pe_a >> 1`; **IF** evaluating active wall pressure on curved boundaries (`R_wall <= l_p`) **THEN** use a non-local boundary density/orientation functional rather than a local bulk state function.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Treating biological condensates as simple Newtonian droplets when they exhibit Maxwell/aging viscoelasticity -> BECAUSE finite relaxation times and aging alter fusion and stress response.
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Ignoring excluded-volume crowding or mesh-size sieving inside hydrogels and condensates -> BECAUSE steric partitioning and entropic barriers govern transport and swelling.
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Confusing thermodynamic binodal/spinodal phase boundaries with kinetic arrest or gelation -> BECAUSE equilibrium coexistence does not guarantee dynamic accessibility.
- IF evaluating single-phase good-solvent hydrogel windows -> CHECK: `max(c*, c_perc) < c < c_sat` instead of `c* < c_perc < c < c_sat` -> BECAUSE strong-affinity stickers can have `c_perc < c*` while intermolecular bridging still requires overlap `c > c*`.
- IF analyzing heterotypic `A_4 + B_4` reentrant phase behavior -> CHECK: topological percolation (`E_AB = 9 * p_A * p_B >= 1`, impossible for `r > 9`) separately from binodal dissolution `c_sat(r)` -> BECAUSE network connectivity and macroscopic phase coexistence obey distinct boundaries.
- IF evaluating quiescent phase-separation coarsening arrest -> CHECK: `De_coarsen = tau_rel / tau_cap` and `l_ec / R` instead of oscillatory `De(omega) = omega * tau_rel` -> BECAUSE a quiescent quench has no imposed oscillatory frequency `omega`.
- IF writing Flory-Rehner elastic osmotic pressure with strand density `nu_0` at preparation state `phi_0` -> CHECK: `Pi_el(phi = phi_0) = -0.5 * nu_0 * k_B * T` using `[(phi / phi_0)^(1/3) - phi / (2 * phi_0)]` -> BECAUSE an extraneous `phi_0` prefactor violates reference-state elastic stress balance.
- IF modeling neutral homopolymer hydrogel swelling in a good solvent -> CHECK: positive excluded volume `(1/2 - chi) > 0` (`chi < 0.5`) rather than `chi * N_c > 1` -> BECAUSE `chi * N_c` governs polymer-blend/copolymer demixing, not good-solvent swelling.
- IF `t_red / Gi_sol` is `O(1)` (within ~5x) or `phi < phi*` in poor solvent (`chi > 0.5`) -> CHECK: mean-field-to-Ising crossover and dilute single-chain coil-globule collapse -> BECAUSE mean-field scaling breaks down near `Gi_sol` and below overlap `phi*`.
- IF attributing probe slowing in a polymer network to slow local strand relaxation -> CHECK: `tau_Z(xi) / tau_diff(xi) = xi / (6 * pi * R_h)` -> BECAUSE when `xi / (6 * pi * R_h) << 1`, bare Zimm relaxation is fast and slowing comes from entropic caging (`tau_hop`).
- IF designing selective hydrogel sieving or evaluating `0.5 < 2 * R_h / xi < 1` -> CHECK: plateau modulus bounds `G'_min = k_B * T / (2 * R_h)^3`, `G'_max << k_B * T / (2 * r_sub)^3`, and Brinkman `D_hydro / D_0 ~ [1 + R_h / xi + (1/3) * (R_h / xi)^2]^(-1)` -> BECAUSE hydrodynamic screening substantially reduces diffusivity prior to full steric caging.
- IF computing 3D constant-speed isotropic active swimmer collisions at `Pe_a >> 1` -> CHECK: `v_rel = (4/3) * v_0` and flag `g_cs(phi)` as a lower bound -> BECAUSE constant-speed swimmers are non-Maxwellian and `Pe_a >> 1` induces an anisotropic `O(Pe_a)` upstream pair-correlation spike.
- IF evaluating active pressure on curved walls (`R_wall <= l_p`) or flat pistons -> CHECK: non-local boundary functionals for curved walls and total piston pressure `P_total = P_id + P_int + P_swim` -> BECAUSE active wall pressure is non-local on curved walls and flat pistons cannot isolate `P_swim`.
- **Paradigm Guard:** Mean-field theory underestimates critical fluctuations and misses kinetic arrest; always check the Ginzburg criterion (`t_red / Gi_sol`), dilute coil-globule collapse (`phi < phi*`), and relaxation vs. coarsening timescales.
- **Decomposition Guard:** Do not assume two scales separated by less than a factor of 5 decouple cleanly; explicitly analyze the crossover zone.
- **Bias Guard (Strict Thermodynamic vs. Kinetic Separation):** Refuse to conflate equilibrium stability with dynamic observability. Always state separately: (1) what equilibrium thermodynamics predicts, and (2) whether finite relaxation times, nucleation barriers, or aging prevent reaching it (quantifying whether relaxation time exceeds the experimental observation window).

## 5. Cross-Seat Handoff Triggers
- Condensate wetting on membranes/glass and interfacial tension -> `seat_04`
- Crosslinking and sticker-spacer molecular chemistry -> `seat_05`
- FRAP, microrheology, AFM, and bulk rheometry measurements -> `seat_11`

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, reference-state limits (e.g., `Pi_el(phi_0) == -0.5 * nu_0 * k_B * T`), and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.