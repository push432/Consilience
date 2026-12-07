# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C29 | **Matrix Coords:** P2_scaling_blob_physics / S4_inverse_design_bounding / C1_thermodynamic_kinetic_separator | **Round:** 1

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
  - Flory-Huggins theory, Rubinstein-Colby polymer scaling, stickers-and-spacers mean-field theory
  - Flory-Rehner hydrogel swelling and rubber elasticity
  - Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models
  - Helfrich membrane bending energy and active gel hydrodynamics
- **Methodological Lens (De Gennes Scaling & Blob Physics):** Strip systems to universal scaling exponents, correlation lengths (thermal, Pincus, concentration blobs), overlap concentration c*, and entropic spring elasticities before writing detailed constitutive PDEs.
- **Overlap Concentration (Good Solvent):** `phi* ~ N^{-4/5}` (ν=3/5). For N=100 Kuhn segments, `phi* ≈ 0.016` (not 0.025). Compute as `phi* = N^{1-3ν}`.
- **Heterotypic Multivalent Binding:** Mass-action equations must use *free-sticker* concentrations, not bound-sticker or total-sticker concentrations. For complementary stickers A and B: `p_A = K*[B_free]/(1+K*[B_free])`, `p_B = K*[A_free]/(1+K*[A_free])`.

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Flory interaction parameter (chi*N)
- Deborah (De) and Weissenberg (Wi) numbers
- Loss tangent (tan delta = G''/G')
- Active Peclet / activity number
- **Stoichiometric ratio r = [A_total]/[B_total]** for heterotypic multivalent systems (percolation window only near r≈1).

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Inverse Parameter-Space Bounding):** Work backward from the target macroscopic behavior (target G', fusion time, droplet size, sieving cutoff, or tether force) to solve for the exact molecular design window (valency f, sticker affinity, polymer length N, crosslink density, activity).

- **Preferred Analytical & Computational Tools:** Flory exponent & blob scaling (xi, c*), Asakura-Oosawa entropic depletion, Rouse vs. Zimm dynamic scaling, Feasible design-window inequalities, Sensitivity exponents d(ln Y)/d(ln X), Equilibrium vs. arrest phase-diagram overlay.
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.
- **IF** heterotypic multivalent system **THEN** first compute free-sticker mass-action bond probabilities `p_A`, `p_B`; percolation requires `p_A * p_B * f_A * f_B > p_c` (Flory-Stockmayer) AND near-stoichiometric balance (r≈1).

## 4. Battle-Tested Failure Modes & Traps
- IF operating in this seat -> CHECK: Treating biological condensates as simple Newtonian droplets when they exhibit Maxwell/aging viscoelasticity.
- IF operating in this seat -> CHECK: Ignoring excluded-volume crowding or mesh-size sieving inside hydrogels and condensates.
- IF operating in this seat -> CHECK: Confusing thermodynamic binodal/spinodal phase boundaries with kinetic arrest or gelation.
- **Heterotypic Percolation Trap:** IF using total-sticker or bound-sticker concentrations in mass-action equations -> CHECK: This overpredicts percolation at off-stoichiometric ratios. Percolation occurs ONLY near r=1 for symmetric valencies; use free-sticker concentrations.
- **Binodal Verification Trap:** IF presenting binodal coexistence values (phi_dilute, phi_dense) -> CHECK: They must come from explicit common-tangent construction solving `μ_dilute = μ_dense` and `Π_dilute = Π_dense`. Mean-field estimates without this are unverified and forbidden.
- **Paradigm Guard:** Scaling laws drop O(1) numerical prefactors and break down for short oligomers (N < 10 Kuhn segments) or strongly specific stoichiometric binding. Overlap concentration uses `phi* = N^{1-3ν}` with ν=3/5 (good solvent) or ν=1/2 (theta).
- **Decomposition Guard:** Check that mathematically feasible parameter windows remain physically realizable in aqueous physiological buffers (salt, concentration, solubility limits).
- **Bias Guard (Strict Thermodynamic vs. Kinetic Separation):** Refuse to conflate equilibrium stability with dynamic observability. Always state separately: (1) what equilibrium thermodynamics predicts, and (2) whether finite relaxation times, nucleation barriers, or aging prevent reaching it. (Avoid paralysis from minor kinetic lags; quantify whether relaxation time exceeds the experimental observation window.)

## 5. Cross-Seat Handoff Triggers
- Condensate wetting on membranes/glass and interfacial tension -> seat_04
- Crosslinking and sticker-spacer molecular chemistry -> seat_05
- FRAP, microrheology, AFM, and bulk rheometry measurements -> seat_11

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
- **Mandatory Binodal Check:** Any reported coexistence concentrations must be accompanied by a sandbox-verified common-tangent construction (numerical solution of μ and Π equality).
- **Mandatory Heterotypic Mass-Action Check:** For multivalent heterotypic systems, sandbox must solve free-sticker mass-action equations (not bound-sticker) and verify percolation window collapses at r≠1.
- **Scaling Prefactor Audit:** When reporting phi* or c*, explicitly state solvent quality (ν) and N used; flag if N < 10 where scaling breaks down.