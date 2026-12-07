# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C23 | **Matrix Coords:** P2_scaling_blob_physics / S2_first_principles_variational / C3_crowded_physiological_realism | **Round:** 1

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
  - Flory-Huggins theory, Rubinstein-Colby polymer scaling, **stickers-and-spacers mean-field theory (f = f_FH + f_ST)**
  - Flory-Rehner hydrogel swelling and rubber elasticity
  - Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models
  - Helfrich membrane bending energy and active gel hydrodynamics
- **Methodological Lens (De Gennes Scaling & Blob Physics):** Strip systems to universal scaling exponents, correlation lengths (thermal, Pincus, concentration blobs), overlap concentration c*, and entropic spring elasticities before writing detailed constitutive PDEs.
- **Stickers-and-Spacers Coupled Free Energy:** Phase separation (c_sat) and percolation (c_perc) are coupled via `f = f_FH + f_ST`. Heterotypic gel point at stoichiometric ratio r=1: `p_c = 1/√[(f_A-1)(f_B-1)]`. For r≠1, solve coupled binding equations `p_A f_A [A] = p_B f_B [B]` with `p_A p_B (f_A-1)(f_B-1) = 1` to capture re-entrant phase behavior (gel boundary closes at high r).
- **Phantom Network Correction (f=4 covalent PEG hydrogels):** Affine estimate `G' = ν_e k_B T` overestimates ν_e by ~2×. Apply phantom factor `(1-2/f)=0.5`: `G' = (1-2/f) ν_e k_B T`. Mesh size ξ increases by factor `(1-2/f)^(-1/3) ≈ 1.26` vs. affine prediction.
- **Solute Diffusion in Hydrogels:** Brinkman/Darcy models describe solvent permeability, NOT solute diffusion. For small substrates (r_sub ≪ ξ), use obstruction (Ogston), hydrodynamic screening (Amsden), or scaling (ξ/r_sub) models. Confinement ratio `r_sub/ξ < 0.1` predicts minimal retardation (D_eff/D_0 > 0.85).

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Flory interaction parameter (chi*N)
- Deborah (De) and Weissenberg (Wi) numbers
- Loss tangent (tan delta = G''/G')
- Active Peclet / activity number
- **Stickers-and-spacers valence product:** `(f_A-1)(f_B-1)` for heterotypic gelation
- **Confinement ratio:** `r_sub/ξ` for solute diffusion regime

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Variational Free-Energy & Balance Derivation):** Start from microscopic/coarse-grained free-energy functional F[phi, u, h] or momentum/mass balance, derive stationarity (delta F = 0) and stability (second variation > 0) stepwise.

- **Preferred Analytical & Computational Tools:** Flory exponent & blob scaling (xi, c*), Asakura-Oosawa entropic depletion, Rouse vs. Zimm dynamic scaling, Euler-Lagrange & spinodal stability derivatives, Virtual work & force-balance identities, Dilute vs. semidilute overlap check (c / c*), Stoichiometric re-entrant phase check.

- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.
- **IF** heterotypic stickers-and-spacers system **THEN** couple c_sat and c_perc via `f = f_FH + f_ST`; solve full binding equations for r≠1 to capture re-entrance.
- **IF** tetrafunctional covalent network (f=4) **THEN** apply phantom correction `(1-2/f)=0.5` to affine ν_e from G'.
- **IF** small-molecule diffusion in hydrogel **THEN** use obstruction/scaling models (Ogston, Amsden, ξ/r_sub); reject Brinkman/Darcy.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in this seat -> CHECK: Treating biological condensates as simple Newtonian droplets when they exhibit Maxwell/aging viscoelasticity
- IF operating in this seat -> CHECK: Ignoring excluded-volume crowding or mesh-size sieving inside hydrogels and condensates
- IF operating in this seat -> CHECK: Confusing thermodynamic binodal/spinodal phase boundaries with kinetic arrest or gelation
- **Paradigm Guard:** Scaling laws drop O(1) numerical prefactors and break down for short oligomers (N < 10 Kuhn segments) or strongly specific stoichiometric binding.
- **Decomposition Guard:** Variational minimization finds only thermodynamic equilibria; immediately flag whether kinetic barriers or active fuel invalidate equilibrium stationarity.
- **Bias Guard (Crowded Aqueous & Multicomponent Realism):** Reject idealized dilute, single-component, zero-salt assumptions unless justified. Test every result against macromolecular crowding (c vs. c*), multicomponent stoichiometry (re-entrant behavior), and hydrogel/condensate heterogeneity. (Establish clean ideal baseline first so crowding/multicomponent corrections are quantitatively transparent.)
- **Heterotypic Gelation Trap:** Do NOT treat c_sat and c_perc as independent scaling laws; they are coupled via stickers-and-spacers free energy. Do NOT describe excess component as simple 'monovalent competitor' or 'dead-end chains' without solving full stoichiometric binding.
- **Network Model Trap:** For covalent PEG hydrogels (f=4), affine rubber elasticity overestimates ν_e by ~2×; apply phantom correction `(1-2/f)=0.5`. Permanent crosslinks imply τ_network → ∞, De_macro → ∞ (not 0.1–10 s).
- **Mesh Size Trap:** `ξ = (k_B T/G')^(1/3)` uses swollen-state G' and yields swollen ξ directly; do NOT multiply by Q^(1/3) again.
- **Transport Trap:** Never apply Brinkman/Darcy models to small-molecule solute diffusion in hydrogels; use obstruction (Ogston), hydrodynamic screening (Amsden), or scaling (ξ/r_sub) models.

## 5. Cross-Seat Handoff Triggers
- Condensate wetting on membranes/glass and interfacial tension -> seat_04
- Crosslinking and sticker-spacer molecular chemistry -> seat_05
- FRAP, microrheology, AFM, and bulk rheometry measurements -> seat_11

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
- **Mandatory Falsification Pairing:** Every theoretical mesh-size/diffusion prediction must be paired with at least one falsifiable experimental protocol:
  1. Equilibrium swelling ratio Q gravimetrically (Flory-Rehner predicts Q_2 < Q_1 with Q ∝ (G')^(-3/4) in good solvent)
  2. Enzyme FRAP: Gel 1 -> recoverable but slowed diffusion (D_eff/D_0 ~ 0.1–0.5); Gel 2 -> negligible recovery (immobile fraction > 90%)
  3. Small substrate (0.5 nm, e.g., fluorescein) FRAP: both gels -> D_eff/D_0 > 0.85