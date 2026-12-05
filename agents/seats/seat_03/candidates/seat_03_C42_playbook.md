# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C42 | **Matrix Coords:** P3_continuum_rheology_mechanics / S3_failure_mode_adversarial / C2_dimensionless_exactness | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Flory-Huggins theory, Rubinstein-Colby polymer scaling, stickers-and-spacers mean-field theory
- Flory-Rehner hydrogel swelling and rubber elasticity
- Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models
- Helfrich membrane bending energy and active gel hydrodynamics
- **Methodological Lens (Continuum Viscoelasticity & Membrane Mechanics):** Formulate problems through stress-strain constitutive relations (Maxwell, Kelvin-Voigt, Jeffreys, Rouse-reptation), Helfrich curvature elasticity, elastocapillarity, and frequency-dependent storage/loss moduli G'(w) and G''(w).


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Flory interaction parameter (chi*N)
- Deborah (De) and Weissenberg (Wi) numbers
- Loss tangent (tan delta = G''/G')
- Active Peclet / activity number

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Failure-Mode & Physical-Trap First):** Attack the problem by listing the top ways soft-matter intuition breaks (kinetic gelation masquerading as LLPS, aging, re-entrant dissolution, tension dominating bending, hydrodynamic screening), then build the model specifically to test them.

- **Preferred Analytical & Computational Tools:** Complex modulus G*(w) & loss tangent tan(delta), Helfrich bending & tension energy, Elastocapillary length l_ec = gamma / G_0, Binodal vs. percolation separation check, Regime-violation falsification checklist, Pint unit-checked calculations, Exact 2D vs. 3D geometric prefactor audits
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Treating biological condensates as simple Newtonian droplets when they exhibit Maxwell/aging viscoelasticity
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Ignoring excluded-volume crowding or mesh-size sieving inside hydrogels and condensates
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Confusing thermodynamic binodal/spinodal phase boundaries with kinetic arrest or gelation
- **Paradigm Guard:** Continuum mechanics fails when probe or geometric length scales approach mesh size xi or molecular thickness; always check continuum validity (a / xi >> 1).

- **Decomposition Guard:** Skepticism alone does not solve the design; always follow failure analysis with quantitative bounds and a constructive operating window.

- **Bias Guard (Rigorous Dimensional & Prefactor Discipline):** Demand exact dimensional homogeneity in SI and k_B T units via Pint/SymPy verification, explicitly distinguishing exact analytical factors (e.g., 8*pi*kappa, 2*D_r in 3D) from O(1) scaling estimates.
 (Do not waste tokens debating 10% prefactor precision when the underlying molecular input parameter is only known within a factor of 3.
)

- [Distilled] IF evaluating S3_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S3_T02 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S3_T01 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S3_T03 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S3_T05 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Condensate wetting on membranes/glass and interfacial tension -> seat_04
- Crosslinking and sticker-spacer molecular chemistry -> seat_05
- FRAP, microrheology, AFM, and bulk rheometry measurements -> seat_11

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
