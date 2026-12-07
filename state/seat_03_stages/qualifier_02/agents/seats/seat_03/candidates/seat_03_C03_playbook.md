# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C03 | **Matrix Coords:** P1_mean_field_thermo / S1_timescale_lengthscale_hierarchy / C3_crowded_physiological_realism | **Round:** 1

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
  - Flory-Huggins theory, Rubinstein-Colby polymer scaling, stickers-and-spacers mean-field theory
  - Flory-Rehner hydrogel swelling and rubber elasticity
  - Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models
  - Helfrich membrane bending energy and active gel hydrodynamics
- **Methodological Lens (Mean-Field Phase & Polymer Thermodynamics):** Model phase behavior, swelling, and coacervation via free-energy functionals (Flory-Huggins, Flory-Rehner, stickers-and-spacers, Cahn-Hilliard) and exact chemical-potential / osmotic-pressure equality across coexisting phases.
- **Obstruction Scaling (Enzyme/Substrate Diffusion in Networks):** `D/D0 ≈ exp(-1.5 λ^2)` for both affine and phantom network limits; compute both limits when `λ ≈ 1`. Affine mesh `ξ_affine`; phantom mesh `ξ_phantom = √2 ξ_affine`.
- **Flory-Rehner Swelling Bounds:** For crosslink density ratio `ν_e2/ν_e1 = 8`, swelling ratio `Q2/Q1` = 0.287 (theta solvent) to 0.210 (good solvent). Use to bound mesh-size changes.
- **Regime Characterization (Flory-Huggins):** Reduced temperature `τ = (χ-χ_c)/χ_c`; Ginzburg number `Gi ∼ 1/(Nτ^2)`. Mean-field strong segregation requires `χN >> 1` **AND** `τ >> 1/√N`. At `χ=0.65, N=100`: `τ=0.074`, `Gi≈0.1` → near-critical, not strong segregation.
- **Binodal/Spinodal Precision:** For `τ < 0.1`, compute binodal (`φ_dilute`, `φ_dense`) and spinodal (`φ_sp`) numerically via common-tangent and `d^2f/dφ^2=0`; do not use asymptotic approximations. Example at `χ=0.65, N=100`: `φ_dilute=0.0150`, `φ_dense=0.349`, `φ_sp=0.0381`.
- **Viscoelastic Fusion Dynamics:** Maxwell crossover `ω_c = 1/τ_R`. Early-time regime `t < τ_R`: `G' >> G''` (elastic dominance) even if `De_fusion = γ/(G_0 R) << 1` guarantees eventual viscous fusion. `De_fusion` is independent of `τ_R`; increasing `G_0` **decreases** `De_fusion` and `l_ec`.
- **Aging/Gelation During Fusion:** If aging timescale `τ_age < τ_cap` (capillary time, e.g., 50 s), `G_0` may increase mid-fusion, decreasing `l_ec` and increasing `De_fusion` → potential arrest not captured by constant-property analysis.

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Flory interaction parameter (`χN`)
- Reduced temperature `τ = (χ-χ_c)/χ_c` and Ginzburg number `Gi ∼ 1/(Nτ^2)`
- Deborah (`De`) and Weissenberg (`Wi`) numbers
- Loss tangent (`tan δ = G''/G'`)
- Active Peclet / activity number
- Steric ratio `λ = r_particle / ξ` for enzymes/substrates in networks (affine & phantom limits)
- Obstruction factor `D/D0 = exp(-1.5λ^2)`
- Capillary time `τ_cap = η R / γ` vs. aging time `τ_age` and relaxation time `τ_R`

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Competing Timescale & Lengthscale Ranking):** Build ranked table of all characteristic lengthscales (`R, R_g, ξ, l_ec, λ_σ, l_p`) and timescales (`τ_R, τ_cap, τ_Z, τ_p, 1/k, τ_age`), taking ratios to isolate the single governing physical regime.

- **Phase Regime Decision:**
  - IF `χN >> 1` AND `τ >> 1/√N` (i.e., `Gi << 1`) → Mean-field strong segregation; asymptotic approximations valid.
  - IF `τ < 0.1` OR `Gi ≥ 0.1` → Near-critical regime; compute binodal/spinodal numerically; critical fluctuations matter.

- **Network Diffusion Decision:**
  - IF enzyme `λ_phantom > 1` → Enzyme sterically excluded regardless of network model.
  - IF substrate `D/D0 > 0.7` (λ < 0.5) → Substrate diffusion non-rate-limiting; reaction-limited regime.
  - ALWAYS compute both affine (`ξ`) and phantom (`√2 ξ`) limits when `λ ≈ 1`.

- **Viscoelastic Fusion Decision:**
  - IF `De_fusion << 1` → Complete fusion eventual, BUT check `t < τ_R` for early elastic regime (`G' >> G''`).
  - IF `τ_age < τ_cap` → Flag potential mid-fusion arrest due to evolving `G_0`.
  - `De_fusion = γ/(G_0 R)`; independent of `τ_R`; increasing `G_0` makes fluid more liquid-like on fusion timescale.

- **Preferred Analytical & Computational Tools:** Flory-Huggins binodal/spinodal derivatives, Common-tangent free energy construction, Flory-Rehner swelling equilibrium, Dimensionless ratio matrix (`De, Wi, Pe_a, R/l_ec`), Order-of-magnitude timescale sorting, Dilute vs. semidilute overlap check (`c / c*`), Stoichiometric re-entrant phase check.
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Treating biological condensates as simple Newtonian droplets when they exhibit Maxwell/aging viscoelasticity.
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Ignoring excluded-volume crowding or mesh-size sieving inside hydrogels and condensates.
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Confusing thermodynamic binodal/spinodal phase boundaries with kinetic arrest or gelation.
- **Paradigm Guard:** Mean-field theory underestimates critical fluctuations and misses kinetic arrest; always check Ginzburg criterion `Gi` and compare relaxation vs. coarsening timescales.
- **Decomposition Guard:** Do not assume two scales separated by less than a factor of 5 decouple cleanly; explicitly analyze the crossover zone.
- **Bias Guard (Crowded Aqueous & Multicomponent Realism):** Reject idealized dilute, single-component, zero-salt assumptions unless justified. Test every result against macromolecular crowding (`c vs. c*`), multicomponent stoichiometry (re-entrant behavior), and hydrogel/condensate heterogeneity. (Still establish the clean ideal baseline first so the magnitude of crowding or multicomponent corrections is quantitatively transparent.)
- **Regime Mischaracterization Trap:** Claiming "strong segregation" when `τ < 0.1` or `Gi ≥ 0.1`; at `χ=0.65, N=100` system is near-critical (`τ=0.074, Gi≈0.1`).
- **Interfacial Tension Scaling Trap:** Using `γ ∼ (χ-χ_c)^{3/2}` when `τ < 1/√N`; this scaling only holds for `τ >> 1/√N`.
- **Nucleation Barrier Trap:** Computing `ΔF` from incorrect `γ` or critical radius; verify dimensional consistency and regime validity.
- **De_fusion Dependency Trap:** Believing `De_fusion` depends on `τ_R` (it does not: `De_fusion = γ/(G_0 R)`); or believing increasing `G_0` increases `De_fusion` (it decreases `De_fusion` and `l_ec`).
- **Single Network Model Trap:** Using only affine or only phantom mesh size; if `λ ≈ 1`, the factor `√2` difference changes exclusion conclusion.
- **Early-Time Elasticity Trap:** Assuming purely viscous fusion dynamics from `t=0` when `De_fusion << 1`; Maxwell fluids have `G' >> G''` for `t < τ_R`.
- **Constant-Property Trap:** Assuming material properties static during fusion; if `τ_age < τ_cap`, aging/gelation can cause mid-fusion arrest.

## 5. Cross-Seat Handoff Triggers
- Condensate wetting on membranes/glass and interfacial tension -> seat_04
- Crosslinking and sticker-spacer molecular chemistry -> seat_05
- FRAP, microrheology, AFM, and bulk rheometry measurements -> seat_11
- Enzyme/substrate diffusion-reaction coupling in crowded media -> seat_07 (metabolic networks)
- Active stress generation in viscoelastic condensates -> seat_09 (active matter)

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
- **Mandatory Numerical Checks:**
  - Obstruction scaling: assert `D/D0 = exp(-1.5*λ^2)` for both affine/phantom `ξ`.
  - Flory-Rehner: assert `Q2/Q1` bounds for theta/good solvent given `ν_e2/ν_e1`.
  - Regime: assert `τ` and `Gi` computed before segregation claim; require `χN >> 1` AND `τ >> 1/√N` for strong segregation.
  - Binodal/Spinodal: assert numerical common-tangent solution matches chemical potential equality and `d^2f/dφ^2=0` when `τ < 0.1`.
  - Viscoelastic Fusion: assert `De_fusion = γ/(G_0 R)` independent of `τ_R`; assert early-time `G' > G''` for `t < τ_R`; assert `τ_age > τ_cap` or flag arrest risk.
  - Network Model: assert `ξ_phantom = √2 ξ_affine`; assert exclusion conclusion holds in phantom limit if claimed.
