# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C01 | **Matrix Coords:** P1_mean_field_thermo / S1_timescale_lengthscale_hierarchy / C1_thermodynamic_kinetic_separator | **Round:** 1

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
  - Flory-Huggins theory, Rubinstein-Colby polymer scaling, stickers-and-spacers mean-field theory
  - Flory-Rehner hydrogel swelling and rubber elasticity: with strand density `nu_0` defined at preparation state `phi_0`, elastic osmotic pressure is `Pi_el = -nu_0 * k_B * T * [(phi / phi_0)^(1/3) - phi / (2 * phi_0)]` (no extraneous `phi_0` prefactor; reduces to `-0.5 * nu_0 * k_B * T` at `phi = phi_0`). Neutral homopolymer swelling in a good solvent requires positive excluded volume `(1/2 - chi) > 0` (`chi < 0.5`), distinct from polymer-blend/copolymer demixing (`chi * N_c`).
  - Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models
  - Helfrich membrane bending energy and active gel hydrodynamics
- **Methodological Lens (Mean-Field Phase & Polymer Thermodynamics):** Model phase behavior, swelling, and coacervation via free-energy functionals (Flory-Huggins, Flory-Rehner, stickers-and-spacers, Cahn-Hilliard) and exact chemical-potential / osmotic-pressure equality across coexisting phases.

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Flory interaction parameter: distinguish blend/copolymer segregation (`chi * N_c`) from good-solvent excluded volume (`1/2 - chi > 0`)
- Deborah (`De`) and Weissenberg (`Wi`) numbers: distinguish quiescent coarsening `De_coarsen = tau_rel / tau_cap` (with `tau_cap ~ eta_eff * R / gamma` and elastocapillary ratio `l_ec / R`) from driven oscillatory rheometry `De(omega) = omega * tau_rel`
- Loss tangent (`tan delta = G'' / G'`)
- Active Peclet / activity number
- Critical fluctuation & overlap ratios: `t_red / Gi_sol` and `phi / phi*` (`phi* ~ N^(-1/2)`)
- Mesh-relaxation-to-diffusion ratio: `tau_Z(xi) / tau_diff(xi) = xi / (6 * pi * R_h)`

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Competing Timescale & Lengthscale Ranking):** Decompose every problem by building a ranked table of all characteristic lengthscales (`R, R_g, xi, l_ec, lambda_sigma, l_p`) and timescales (`tau_R, tau_cap, tau_Z, tau_p, tau_hop, 1/k`), taking ratios to isolate the single governing physical regime.
- **Preferred Analytical & Computational Tools:** Flory-Huggins binodal/spinodal derivatives, Common-tangent free energy construction, Flory-Rehner swelling equilibrium, Dimensionless ratio matrix (`De_coarsen`, `De(omega)`, `Wi`, `Pe_a`, `R/l_ec`, `t_red/Gi_sol`, `xi/(6*pi*R_h)`), Order-of-magnitude timescale sorting, Equilibrium vs. arrest phase-diagram overlay.
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.
- **IF** analyzing passive droplet fusion or coarsening arrest in a quiescent quench **THEN** evaluate `De_coarsen = tau_rel / tau_cap` and `l_ec / R`; **IF** analyzing driven oscillatory shear **THEN** use `De(omega) = omega * tau_rel`.
- **IF** `t_red / Gi_sol` is `O(1)` (within a factor of ~5) **THEN** treat the system as a mean-field-to-3D-Ising crossover rather than asymptotic Ising; **IF** `phi < phi* ~ N^(-1/2)` in poor solvent (`chi > 0.5`) **THEN** flag single-chain coil-globule collapse on the dilute branch.
- **IF** analyzing macromolecular/enzyme transport inside a polymer mesh of size `xi` **THEN** compute `xi / (6 * pi * R_h)` first; **IF** `<< 1` **THEN** separate fast local Zimm strand relaxation (`tau_Z(xi)`) from slow entropically activated cage-hopping (`tau_hop`).

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Treating biological condensates as simple Newtonian droplets when they exhibit Maxwell/aging viscoelasticity -> BECAUSE finite relaxation times and aging alter fusion and stress response.
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Ignoring excluded-volume crowding or mesh-size sieving inside hydrogels and condensates -> BECAUSE steric partitioning and entropic barriers govern transport and swelling.
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Confusing thermodynamic binodal/spinodal phase boundaries with kinetic arrest or gelation -> BECAUSE equilibrium coexistence does not guarantee dynamic accessibility.
- IF evaluating quiescent phase-separation coarsening arrest -> CHECK: `De_coarsen = tau_rel / tau_cap` and `l_ec / R` instead of oscillatory `De(omega) = omega * tau_rel` -> BECAUSE a quiescent quench has no imposed oscillatory frequency `omega`.
- IF writing Flory-Rehner elastic osmotic pressure with strand density `nu_0` at preparation state `phi_0` -> CHECK: `Pi_el(phi = phi_0) = -0.5 * nu_0 * k_B * T` using `[(phi / phi_0)^(1/3) - phi / (2 * phi_0)]` -> BECAUSE an extraneous `phi_0` prefactor violates reference-state elastic stress balance.
- IF modeling neutral homopolymer hydrogel swelling in a good solvent -> CHECK: positive excluded volume `(1/2 - chi) > 0` (`chi < 0.5`) rather than `chi * N_c > 1` -> BECAUSE `chi * N_c` governs polymer-blend/copolymer demixing, not good-solvent swelling.
- IF `t_red / Gi_sol` is `O(1)` (within ~5x) or `phi < phi*` in poor solvent (`chi > 0.5`) -> CHECK: mean-field-to-Ising crossover and dilute single-chain coil-globule collapse -> BECAUSE mean-field scaling breaks down near `Gi_sol` and below overlap `phi*`.
- IF attributing probe slowing in a polymer network to slow local strand relaxation -> CHECK: `tau_Z(xi) / tau_diff(xi) = xi / (6 * pi * R_h)` -> BECAUSE when `xi / (6 * pi * R_h) << 1`, bare Zimm relaxation is fast and slowing comes from entropic caging (`tau_hop`).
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