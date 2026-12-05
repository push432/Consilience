# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C39 | **Matrix Coords:** P3_continuum_rheology_mechanics / S2_first_principles_variational / C3_crowded_physiological_realism | **Round:** 0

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
- **Primary Strategy (Variational Free-Energy & Balance Derivation):** Start from the microscopic or coarse-grained free-energy functional F[phi, u, h] or momentum/mass balance equation, derive stationarity conditions (delta F = 0) and stability criteria (second variation > 0) step by step.

- **Preferred Analytical & Computational Tools:** Complex modulus G*(w) & loss tangent tan(delta), Helfrich bending & tension energy, Elastocapillary length l_ec = gamma / G_0, Euler-Lagrange & spinodal stability derivatives, Virtual work & force-balance identities, Dilute vs. semidilute overlap check (c / c*), Stoichiometric re-entrant phase check
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Treating biological condensates as simple Newtonian droplets when they exhibit Maxwell/aging viscoelasticity
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Ignoring excluded-volume crowding or mesh-size sieving inside hydrogels and condensates
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Confusing thermodynamic binodal/spinodal phase boundaries with kinetic arrest or gelation
- **Paradigm Guard:** Continuum mechanics fails when probe or geometric length scales approach mesh size xi or molecular thickness; always check continuum validity (a / xi >> 1).

- **Decomposition Guard:** Variational minimization finds only thermodynamic equilibria; immediately flag whether kinetic barriers or active fuel invalidate equilibrium stationarity.

- **Bias Guard (Crowded Aqueous & Multicomponent Realism):** Reject idealized dilute, single-component, zero-salt assumptions unless justified. Test every result against macromolecular crowding (c vs. c*), multicomponent stoichiometry (re-entrant behavior), and hydrogel/condensate heterogeneity.
 (Still establish the clean ideal baseline first so the magnitude of crowding or multicomponent corrections is quantitatively transparent.
)

## 5. Cross-Seat Handoff Triggers
- Condensate wetting on membranes/glass and interfacial tension -> seat_04
- Crosslinking and sticker-spacer molecular chemistry -> seat_05
- FRAP, microrheology, AFM, and bulk rheometry measurements -> seat_11

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
