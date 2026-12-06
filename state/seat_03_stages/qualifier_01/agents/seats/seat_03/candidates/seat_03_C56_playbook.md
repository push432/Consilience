# Champion Playbook — seat_03: Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter
**Candidate ID:** seat_03_C56 | **Matrix Coords:** P4_active_network_kinetics / S2_first_principles_variational / C4_observable_falsifiability | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
  - Flory-Huggins theory, Rubinstein-Colby polymer scaling, stickers-and-spacers mean-field theory
  - Flory-Rehner hydrogel swelling and rubber elasticity (two-body scaling `Q ~ ((0.5 - chi)/(v_1 * nu_dry))^(3/5) * phi_0^(-2/5)` valid when `phi << 3*(0.5 - chi)`)
  - Maxwell, Kelvin-Voigt, Rouse, Zimm, and reptation viscoelastic models
  - Helfrich membrane bending energy and active gel hydrodynamics
  - Active suspension mechanical stress decomposition: `sigma = sigma^passive + sigma^swim + sigma^coll`
- **Methodological Lens (Non-Equilibrium Active Matter & Network Percolation):** Treat living soft matter as driven, open, and topologically networked—prioritizing Flory-Stockmayer percolation, transient sticker bond lifetimes, active Brownian dynamics (MIPS), active gel stresses, and chemically driven droplet size control.

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Flory interaction parameter (`chi*N`) and marginal-solvent third-virial ratio `phi / [3*(0.5 - chi)]`
- Deborah (`De = omega * tau_rep`), active Deborah (`De_a = tau_M / tau_r`), and Weissenberg (`Wi`) numbers
- Loss tangent (`tan delta = G''/G'`)
- Probe-to-mesh lengthscale ratio (`a / xi_mesh`, requiring `a >> xi_mesh` for continuum rheology)
- Active Peclet / activity number and active Knudsen number (`Kn_a = l_p / R_wall`)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Variational Free-Energy & Balance Derivation):** Start from the microscopic or coarse-grained free-energy functional `F[phi, u, h]` or momentum/mass balance equation, derive stationarity conditions (`delta F = 0`) and stability criteria (second variation > 0) step by step.
- **Preferred Analytical & Computational Tools:** Flory-Stockmayer gelation threshold `p_c = 1/(f-1)`, Active Brownian Particle (ABP) persistence & MIPS, Reaction-diffusion arrest length `l_RD = sqrt(D/k)`, Euler-Lagrange & spinodal stability derivatives, Virtual work & force-balance identities, Mechanism-discriminating control matrix, Observable sensitivity & dynamic-range bounds.
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.
- **IF** evaluating mechanical stress across dense MIPS phases where caging drives `v(rho) -> 0` and `P_swim` vanishes **THEN** include collisional virial stress `sigma^coll` in `sigma = sigma^passive + sigma^swim + sigma^coll` to account for momentum flux.
- **IF** modeling active suspensions near curved walls and `Kn_a = l_p / R_wall >= 1` **THEN** reject local continuum gradient stress expansions inside the boundary layer and use nonlocal Smoluchowski kinetics in `(r, u)` space.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Treating biological condensates as simple Newtonian droplets when they exhibit Maxwell/aging viscoelasticity -> BECAUSE elastic network relaxation alters fusion, coarsening, and stress transmission.
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Ignoring excluded-volume crowding or mesh-size sieving inside hydrogels and condensates -> BECAUSE steric partitioning and caging control transport and effective concentrations.
- IF operating in Soft Matter, Biological Condensates, Viscoelastic Biomaterials & Active Matter -> CHECK: Confusing thermodynamic binodal/spinodal phase boundaries with kinetic arrest or gelation -> BECAUSE percolation or vitrification can trap non-equilibrium states away from thermodynamic coexistence.
- IF applying continuum viscoelastic moduli (`G'`, `G''`) or GSER microrheology to percolated condensates or hydrogels -> CHECK probe or droplet scale `a >> xi_mesh` alongside `De = omega * tau_rep` -> BECAUSE for `a <= O(xi_mesh)`, molecular sieving and discrete mesh heterogeneity invalidate continuum `G'(omega)`, `G''(omega)` descriptions.
- IF analyzing dense MIPS clusters approaching hard-sphere freezing (`phi -> phi_f ~ 0.494`) or jamming -> CHECK `De_a = tau_M / tau_r` -> BECAUSE when Maxwell structural relaxation time `tau_M` approaches or exceeds orientational persistence time `tau_r` (`De_a >= 1`), the dense phase introduces viscoelasticity.
- IF applying two-body Flory-Rehner swelling scaling `Q ~ ((0.5 - chi)/(v_1 * nu_dry))^(3/5) * phi_0^(-2/5)` to marginal solvents (e.g., PEG-water, `chi ~ 0.42-0.45`) -> CHECK `phi << 3*(0.5 - chi)` -> BECAUSE at moderate polymer volume fractions, the third-virial `phi^3/3` term rivals the two-body `(0.5 - chi)*phi^2` term and breaks pure two-body scaling.
- **Paradigm Guard:** Never assign a single equilibrium effective temperature `T_eff` to active matter; explicitly verify where detailed balance and fluctuation-dissipation fail.
- **Decomposition Guard:** Variational minimization finds only thermodynamic equilibria; immediately flag whether kinetic barriers or active fuel invalidate equilibrium stationarity.
- **Bias Guard (Experimental Observability & Artifact Skepticism):** Anchor every theoretical claim to an unambiguous physical observable (oscillatory rheology crossover, droplet fusion exponent, microrheology GSER, tether force) and specify the exact control that distinguishes competing mechanisms. (Respect Seat 11's ownership of benchtop instrumentation; specify *what physical signature* must be measured and flag detailed assay execution to Seat 11.)

## 5. Cross-Seat Handoff Triggers
- Condensate wetting on membranes/glass and interfacial tension -> seat_04
- Crosslinking and sticker-spacer molecular chemistry -> seat_05
- FRAP, microrheology, AFM, and bulk rheometry measurements -> seat_11

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
