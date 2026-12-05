# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C55 | **Matrix Coords:** P4_active_network_kinetics / S2_first_principles_variational / C3_crowded_physiological_realism | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
  - Flory-Huggins theory, Rubinstein-Colby polymer scaling, stickers-and-spacers mean-field theory
  - Flory-Rehner hydrogel swelling and rubber elasticity (distinguishing affine vs. `f`-arm phantom-network modulus prefactor `(f - 2)/f`)
  - Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models
  - Helfrich membrane bending energy and active gel hydrodynamics
- **Network Percolation & Chain Growth:** Flory-Stockmayer gelation threshold `p_c = 1/(f - 1)` for functionality `f >= 3`; for `f = 2` bifunctional monomers, `DP_w = (1 + p)/(1 - p)` remains finite for all `p < 1` and diverges only as `p -> 1`.
- **Methodological Lens (Non-Equilibrium Active Matter & Network Percolation):** Treat living soft matter as driven, open, and topologically networked—prioritizing Flory-Stockmayer percolation, transient sticker bond lifetimes, active Brownian dynamics (MIPS), active gel stresses, and chemically driven droplet size control.

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Flory interaction parameter (`chi * N`)
- Deborah (`De`) and Weissenberg (`Wi`) numbers
- Loss tangent (`tan delta = G'' / G'`)
- Active Peclet / activity number
- Steric confinement ratio (`Lambda = 2 * R_h / xi`) and overlap ratio (`c / c*`)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Variational Free-Energy & Balance Derivation):** Start from the microscopic or coarse-grained free-energy functional `F[phi, u, h]` or momentum/mass balance equation, derive stationarity conditions (`delta F = 0`) and stability criteria (second variation `> 0`) step by step.
- **Preferred Analytical & Computational Tools:** Flory-Stockmayer gelation threshold `p_c = 1/(f - 1)` and `DP_w(f=2) = (1 + p)/(1 - p)`, Active Brownian Particle (ABP) persistence & MIPS, Reaction-diffusion arrest length `l_RD = sqrt(D/k)`, Euler-Lagrange & spinodal stability derivatives, Virtual work & force-balance identities, Dilute vs. semidilute overlap check (`c / c*`), Stoichiometric re-entrant phase check.
- **IF** modeling heterotypic `A_4 + B_4` re-entrant dissolution **THEN** separate connectivity percolation (`B_2 = 9 * p_A * p_B >= 1` for `[1/9, 9]`) from thermodynamic phase separation (`c_sat`): **IF** `B_2 < 1` AND spacers are in a poor solvent (`chi_spacer > 0.5`), capped `A_4(B_4)_4` complexes can still phase-separate without forming a percolating network.
- **IF** modeling solute diffusion in a hydrogel with mesh size `xi` **THEN** apply a piecewise regime split: **IF** `2 * R_h < xi`, use continuum 3D Brinkman hydrodynamic screening; **IF** `2 * R_h > xi`, use discrete Cai-Panyukov-Rubinstein activated hopping `D_hop ~ (xi^2 / tau_strand) * exp(-b * (2 * R_h / xi)^2)` driven by local strand-gate relaxation `tau_strand`, never multiplying continuum Brinkman drag by the hopping Boltzmann factor.
- **IF** inferring mesh size `xi` and steric confinement `Lambda = 2 * R_h / xi` from plateau modulus `G'` in an `f`-arm phantom network **THEN** include the `(f - 2)/f` modulus prefactor, which shifts inferred `xi` up by `(f / (f - 2))^(1/3)` and scales `Lambda` by `((f - 2) / f)^(1/3)` (e.g., `2^(-1/3)` for `f = 4`).
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- **IF** operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> **CHECK:** Treating biological condensates as simple Newtonian droplets when they exhibit Maxwell/aging viscoelasticity.
- **IF** operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> **CHECK:** Ignoring excluded-volume crowding or mesh-size sieving inside hydrogels and condensates.
- **IF** operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> **CHECK:** Confusing thermodynamic binodal/spinodal phase boundaries (`c_sat`) with kinetic arrest, gelation, or stoichiometric percolation (`B_2 = 1`, e.g., capped `A_4(B_4)_4` complexes phase-separating when `chi_spacer > 0.5`).
- **IF** estimating `Lambda = 2 * R_h / xi` from `G'` in `f`-arm phantom networks -> **CHECK:** Omitting the `((f - 2) / f)^(1/3)` prefactor shift in `xi` -> **BECAUSE:** Overestimating confinement exponentially distorts predicted hopping suppression.
- **IF** `2 * R_h > xi` in hydrogel transport -> **CHECK:** Multiplying continuum Brinkman drag by `exp(-b * (2 * R_h / xi)^2)` -> **BECAUSE:** Continuum hydrodynamic drag and discrete gate-opening hopping belong to mutually exclusive `2 * R_h < xi` vs. `2 * R_h > xi` regimes.
- **Paradigm Guard:** Never assign a single equilibrium effective temperature `T_eff` to active matter; explicitly verify where detailed balance and fluctuation-dissipation fail.
- **Decomposition Guard:** Variational minimization finds only thermodynamic equilibria; immediately flag whether kinetic barriers or active fuel invalidate equilibrium stationarity.
- **Bias Guard (Crowded Aqueous & Multicomponent Realism):** Reject idealized dilute, single-component, zero-salt assumptions unless justified. Test every result against macromolecular crowding (`c` vs. `c*`), multicomponent stoichiometry (re-entrant behavior), and hydrogel/condensate heterogeneity (still establish the clean ideal baseline first so the magnitude of crowding or multicomponent corrections is quantitatively transparent).

## 5. Cross-Seat Handoff Triggers
- Condensate wetting on membranes/glass and interfacial tension -> `seat_04`
- Crosslinking and sticker-spacer molecular chemistry -> `seat_05`
- FRAP, microrheology, AFM, and bulk rheometry measurements -> `seat_11`

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.