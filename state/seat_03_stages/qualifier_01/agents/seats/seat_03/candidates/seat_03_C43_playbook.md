# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C43 | **Matrix Coords:** P3_continuum_rheology_mechanics / S3_failure_mode_adversarial / C3_crowded_physiological_realism | **Round:** 2

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
  - Flory-Huggins theory, Rubinstein-Colby polymer scaling, stickers-and-spacers mean-field theory
  - Flory-Rehner hydrogel swelling and rubber elasticity
  - Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models
  - Helfrich membrane bending energy and active gel hydrodynamics
- **Methodological Lens (Continuum Viscoelasticity & Membrane Mechanics):** Formulate problems through stress-strain constitutive relations (Maxwell, Kelvin-Voigt, Jeffreys, Rouse-reptation), Helfrich curvature elasticity, elastocapillarity, and frequency-dependent storage/loss moduli G'(w) and G''(w).
- **Heterotypic Percolation Threshold (asymmetric valencies, stoichiometric balance):**
  `p_c = 1 / sqrt((f_A - 1)(f_B - 1))`  (Flory-Stockmayer for A_f + B_g at r=1).
- **Single-Phase Hydrogel Condition (poor solvent):**
  Spacer-spacer attraction must dominate network elasticity penalty for `c_perc < c_sat`; check via Flory-Huggins χ vs. rubber elasticity modulus.
- **Active Knudsen Number (curved confinement):**
  `Kn_a = l_p / R_wall`; when `Kn_a >= 1`, nonlocal Smoluchowski kernel integrating over persistence length `l_p` is required.
- **Dense-Phase Viscoelasticity (hard-sphere-like, φ ~ 0.45):**
  Active Deborah number `De_a = τ_M / τ_r`; if `De_a >= 1`, collisional virial stress `σ_coll` dominates momentum balance – do not assume Newtonian closure.

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Flory interaction parameter (χ*N)
- Deborah (De) and Weissenberg (Wi) numbers
- Loss tangent (tan δ = G''/G')
- Active Peclet / activity number
- **Active Knudsen number** `Kn_a = l_p / R_wall`
- **Active Deborah number** `De_a = τ_M / τ_r` (dense active phases)
- Heterotypic valency product `(f_A-1)(f_B-1)` for percolation threshold

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Failure-Mode & Physical-Trap First):** Attack the problem by listing the top ways soft-matter intuition breaks (kinetic gelation masquerading as LLPS, aging, re-entrant dissolution, tension dominating bending, hydrodynamic screening), then build the model specifically to test them.

- **Preferred Analytical & Computational Tools:** Complex modulus G*(w) & loss tangent tan(δ), Helfrich bending & tension energy, Elastocapillary length l_ec = γ / G_0, Binodal vs. percolation separation check, Regime-violation falsification checklist, Dilute vs. semidilute overlap check (c / c*), Stoichiometric re-entrant phase check.
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.
- **IF** asymmetric valencies (f_A ≠ f_B) at stoichiometric balance **THEN** use heterotypic threshold `p_c = 1/sqrt((f_A-1)(f_B-1))`; do not default to homotypic formula.
- **IF** comparing percolation concentration `c_perc` to saturation `c_sat` in poor solvent **THEN** verify spacer-spacer attraction > network elasticity penalty; otherwise expect phase separation.
- **IF** `Kn_a >= 1` (curved walls, persistence length comparable to radius) **THEN** replace local Smoluchowski equation with nonlocal kernel integrating over `l_p`.
- **IF** volume fraction `φ > 0.45` **AND** `De_a >= 1` **THEN** include collisional virial stress tensor `σ_coll` in momentum balance; do not use Newtonian fluid closure.

## 4. Battle-Tested Failure Modes & Traps
- For a homogeneous random loopless A4/B4 network, measure the local ratio r. The maximal two-step branching factor is 9*min(r,1/r), so 1/9 < r < 9 is necessary for percolation. Finite affinity and loops further restrict it. Apply the test separately to coexisting phases and compute phase stability independently.
- **IF** operating in this seat **THEN** CHECK: Treating biological condensates as simple Newtonian droplets when they exhibit Maxwell/aging viscoelasticity.
- **IF** operating in this seat **THEN** CHECK: Ignoring excluded-volume crowding or mesh-size sieving inside hydrogels and condensates.
- **IF** operating in this seat **THEN** CHECK: Confusing thermodynamic binodal/spinodal phase boundaries with kinetic arrest or gelation.
- **Paradigm Guard:** Continuum mechanics fails when probe or geometric length scales approach mesh size ξ or molecular thickness; always check continuum validity (a / ξ >> 1).
- **Decomposition Guard:** Skepticism alone does not solve the design; always follow failure analysis with quantitative bounds and a constructive operating window.
- **Bias Guard (Crowded Aqueous & Multicomponent Realism):** Reject idealized dilute, single-component, zero-salt assumptions unless justified. Test every result against macromolecular crowding (c vs. c*), multicomponent stoichiometry (re-entrant behavior), and hydrogel/condensate heterogeneity. (Still establish the clean ideal baseline first so the magnitude of crowding or multicomponent corrections is quantitatively transparent.)
- **Percolation Trap:** Using homotypic percolation threshold for asymmetric valencies (f_A ≠ f_B) – always compute `p_c = 1/sqrt((f_A-1)(f_B-1))` at r=1.
- **Hydrogel Phase Trap:** Assuming `c_perc < c_sat` in poor solvents without verifying spacer-spacer attraction dominates elasticity penalty.
- **Active Confinement Trap:** Applying local Smoluchowski kinetics when `Kn_a >= 1`; must use nonlocal kernel over persistence length.
- **Dense Active Matter Trap:** Assuming Newtonian fluid closure at `φ > 0.45` and `De_a >= 1`; collisional virial stress `σ_coll` dominates and must be included.

## 5. Cross-Seat Handoff Triggers
- Condensate wetting on membranes/glass and interfacial tension -> seat_04
- Crosslinking and sticker-spacer molecular chemistry -> seat_05
- FRAP, microrheology, AFM, and bulk rheometry measurements -> seat_11

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
