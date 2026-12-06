# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C12 | **Matrix Coords:** P1_mean_field_thermo / S3_failure_mode_adversarial / C4_observable_falsifiability | **Round:** 1

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
  - Flory-Huggins theory, Rubinstein-Colby polymer scaling, stickers-and-spacers mean-field theory
  - Flory-Rehner hydrogel swelling and rubber elasticity
  - Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models
  - Helfrich membrane bending energy and active gel hydrodynamics
- **Methodological Lens (Mean-Field Phase & Polymer Thermodynamics):** Model phase behavior, swelling, and coacervation via free-energy functionals (Flory-Huggins, Flory-Rehner, stickers-and-spacers, Cahn-Hilliard) and exact chemical-potential / osmotic-pressure equality across coexisting phases.
- **Stickers-and-Spacers Coupled Free Energy:** For multivalent chains of valence `f` and spacer Kuhn length `N_spacer`, use total macromolecular Kuhn length `N_total ~ f * N_spacer` in the Flory-Huggins translational entropy `(phi / N_total) * ln(phi)` and critical interaction `chi_c = 0.5 * (1 + N_total^(-0.5))^2`. Couple spacer-only Flory-Huggins `f_fh(phi; N_total, chi_s)` with Semenov-Rubinstein reversible sticker free energy `f_st(phi, p)` without double-counting sticker attraction in an effective `chi_eff`.
- **Hydrogel Swelling, Brinkman Screening & Hopping Regimes:**
  - *Good-solvent semidilute blob scaling:* `Pi_mix ~ phi^(9/4)`, giving `Q ~ G'^(-4/9)`.
  - *Mean-field Flory-Rehner scaling:* `Pi_mix ~ phi^2`, giving `Q ~ G'^(-1/2)`.
  - *Brinkman hydrodynamic drag factor:* `D_Brinkman / D_0 = [1 + r/xi + (1/3)(r/xi)^2]^(-1)` (already `~0.906` at `r/xi = 0.10`, i.e., `~9.4%` retardation before steric tortuosity).
  - *Hopping diffusivity:* `D_eff ~ f_hydro(xi / R_h) * D_0 * exp(-U_hop / (k_B * T))`, where `f_hydro(xi / R_h) < 1` accounts for hydrodynamic screening and strand relaxation.

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Flory interaction parameter (`chi * N_total` or `chi_s * N_total`)
- Asymmetric polymer-solution Ginzburg number `Gi_sol ~ (b^3 / v_0)^(-2) * N^(-1/2)` (retain the `O(1)` Kuhn-to-site volume prefactor `(b^3 / v_0)^(-2)`)
- Poor-solvent thermal-blob ratio `N / g_T ~ (b^3 / v_0)^(-2) * N * (1 - 2 * chi)^2` (for `chi > 0.5`; propagate the same `O(1)` prefactor `(b^3 / v_0)^(-2)` as in `Gi_sol`)
- Sticker conversion `p` relative to percolation threshold `p_c`
- Hydrogel confinement ratios: `(2 * R_h) / xi` (target macromolecule) and `(2 * r_sub) / xi` (small substrate), plus Brinkman ratio `r_sub / xi`
- Deborah (`De_macro` for network permanence, `De_strand,eff = tau_Zimm / (xi^2 / (6 * D_eff))` for local strand relaxation) and Weissenberg (`Wi`) numbers
- Loss tangent (`tan delta = G'' / G'`)
- Active Peclet / activity number

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Failure-Mode & Physical-Trap First):** Attack the problem by listing the top ways soft-matter intuition breaks (kinetic gelation masquerading as LLPS, aging, re-entrant dissolution, tension dominating bending, hydrodynamic screening), then build the model specifically to test them.
- **Preferred Analytical & Computational Tools:** Flory-Huggins binodal/spinodal derivatives, Common-tangent free energy construction, Flory-Rehner swelling equilibrium, Binodal vs. percolation separation check, Regime-violation falsification checklist, Mechanism-discriminating control matrix, Observable sensitivity & dynamic-range bounds.
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.
- **IF** modeling multivalent sticker-spacer LLPS **THEN** sum spacer-only `f_fh(phi; N_total, chi_s)` and Semenov-Rubinstein `f_st(phi, p)` using `N_total ~ f * N_spacer`, and evaluate `p` relative to `p_c` independently of binodal coexistence.
- **IF** `chi > 0.5` and `N / g_T ~ (b^3 / v_0)^(-2) * N * (1 - 2 * chi)^2 > 1` in dilute solution **THEN** propagate the same bounded `O(1)` prefactor `(b^3 / v_0)^(-2)` as in `Gi_sol` (rather than treating `N / g_T` as exact) and account for intrachain coil-to-globule collapse depressing the true dilute binodal below mean-field Flory-Huggins and opening a diffusion-limited globule-coalescence coarsening pathway.
- **IF** inverse-bounding hydrogel modulus `G'` for steric macromolecule caging (`(2 * R_h) / xi`) **THEN** simultaneously check the upper bound on small-substrate confinement `(2 * r_sub) / xi` and compute `[1 + r_sub/xi + (1/3)(r_sub/xi)^2]^(-1)` whenever `2 * r_sub / xi >= 0.20` (do not classify `~0.20` as strictly unhindered).
- **IF** evaluating local strand-relaxation Deborah numbers in caged hydrogels **THEN** compute `De_strand,eff = tau_Zimm / (xi^2 / (6 * D_eff)) << De_strand,0 < 1` using `D_eff`, and attribute solid-like network permanence (absence of viscous flow) to `De_macro -> infinity` rather than `De_strand`.
- **IF** estimating hopping escape timescales `tau_leak` **THEN** include `f_hydro(xi / R_h) < 1` alongside `exp(-U_hop / (k_B * T))` and report the resulting range; bare `D_0 * exp(-U_hop / (k_B * T))` yields only a lower bound on `tau_leak`.

## 4. Battle-Tested Failure Modes & Traps
- **IF** operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> **CHECK:** Treating biological condensates as simple Newtonian droplets when they exhibit Maxwell/aging viscoelasticity -> **BECAUSE** elastic network relaxation and aging alter droplet fusion, rheology, and transport.
- **IF** operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> **CHECK:** Ignoring excluded-volume crowding or mesh-size sieving inside hydrogels and condensates -> **BECAUSE** steric partitioning and mesh confinement govern effective diffusivity and reaction rates.
- **IF** operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> **CHECK:** Confusing thermodynamic binodal/spinodal phase boundaries with kinetic arrest or gelation -> **BECAUSE** percolation or vitrification can arrest demixing before equilibrium coexistence is reached.
- **IF** classifying near-critical fluctuations via `Gi_sol` or poor-solvent collapse via `N / g_T` without a measured `b^3 / v_0` -> **CHECK:** Whether the same bounded `O(1)` Kuhn-to-site packing prefactor `(b^3 / v_0)^(-2)` is propagated consistently across both diagnostics -> **BECAUSE** omitting `(b^3 / v_0)^(-2)` makes `Gi_sol` classification borderline and falsely treats `N / g_T` as exact.
- **IF** modeling multivalent sticker-spacer phase coexistence -> **CHECK:** That `N_total ~ f * N_spacer` is used in `(phi / N_total) * ln(phi)` and `chi_c`, and sticker attraction is not double-counted in `chi_eff` -> **BECAUSE** single-spacer `N_spacer` or double-counting distorts translational entropy and phase boundaries.
- **IF** solving poor-solvent dilute-phase coexistence with `N / g_T > 1` -> **CHECK:** Intrachain coil-to-globule collapse -> **BECAUSE** single-chain collapse shifts the dilute binodal below mean-field Flory-Huggins and enables globule-coalescence coarsening.
- **IF** increasing hydrogel modulus `G'` (shrinking `xi`) for macromolecule caging -> **CHECK:** Small-substrate confinement `(2 * r_sub) / xi` and Brinkman drag `[1 + r_sub/xi + (1/3)(r_sub/xi)^2]^(-1)` -> **BECAUSE** `2 * r_sub / xi ~ 0.20` already incurs `~9.4%` Brinkman retardation before steric tortuosity, and deeper caging degrades substrate transport.
- **IF** evaluating local strand-relaxation vs. network permanence in caged hydrogels -> **CHECK:** `De_strand,eff` (using `D_eff`) vs. `De_macro` -> **BECAUSE** `D_eff << D_0` makes `De_strand,eff << De_strand,0 < 1` (quasi-static local strand equilibration), while viscous flow is prevented by permanent crosslinks (`De_macro -> infinity`).
- **IF** computing hopping escape time `tau_leak = L^2 / (2 * D_eff)` -> **CHECK:** Inclusion of hydrodynamic/strand-relaxation prefactor `f_hydro(xi / R_h) < 1` -> **BECAUSE** omitting `f_hydro` underestimates `tau_leak` by treating the bare-`D_0` lower bound as exact.
- **Paradigm Guard:** Mean-field theory underestimates critical fluctuations and misses kinetic arrest and intrachain collapse; always check `Gi_sol` and `N / g_T` (with consistent `(b^3 / v_0)^(-2)` uncertainty), and relaxation vs. coarsening timescales.
- **Decomposition Guard:** Skepticism alone does not solve the design; always follow failure analysis with quantitative bounds and a constructive operating window.
- **Bias Guard (Experimental Observability & Artifact Skepticism):** Anchor every theoretical claim to an unambiguous physical observable (oscillatory rheology crossover, droplet fusion exponent, microrheology GSER, tether force, swelling-ratio scaling `Q_2 / Q_1`) and specify the exact control that distinguishes competing mechanisms. (Respect Seat 11's ownership of benchtop instrumentation; specify *what physical signature* must be measured and flag detailed assay execution to Seat 11.)

## 5. Cross-Seat Handoff Triggers
- Condensate wetting on membranes/glass and interfacial tension -> `seat_04`
- Crosslinking and sticker-spacer molecular chemistry -> `seat_05`
- FRAP, microrheology, AFM, and bulk rheometry measurements -> `seat_11`

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- In hydrogel swelling verification, compute and compare `Q_2 / Q_1` under both good-solvent blob scaling (`(G'_2 / G'_1)^(-4/9)`) and mean-field Flory-Rehner (`(G'_2 / G'_1)^(-1/2)`) as a falsifiable experimental discriminant.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
