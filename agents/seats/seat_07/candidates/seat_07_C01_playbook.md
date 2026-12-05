# Champion Playbook — seat_07: CRNs, Control, Information & Evolutionary Dynamics
**Candidate ID:** seat_07_C01 | **Matrix Coords:** P1_nonlinear_crnt_bifurcations / S1_jacobian_and_eigenvalue_first / C1_low_copy_discrete_realism | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Nonlinear ODEs, bifurcation analysis, Jacobian stability, Chemical Reaction Network Theory (CRNT)
- Chemical Master Equation (CME), Gillespie SSA, Fokker-Planck/Langevin approximations
- Shannon/mutual information, Hopfield-Ninio kinetic proofreading, Eigen error threshold
- **Methodological Lens (Nonlinear CRNs, Jacobians & Bifurcation Theory):** Analyze molecular circuits via exact fixed-point manifolds, nullclines, Jacobian eigenvalues, Routh-Hurwitz criteria, pitchfork/Hopf bifurcations, and Chemical Reaction Network Theory (CRNT) structural theorems.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Fano factor (variance / mean)
- Signal-to-noise ratio (SNR) and channel capacity (bits)
- Feedback loop gain and phase margin
- Mutation rate * genome length (mu*L vs. Eigen limit)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Fixed-Point, Jacobian & Stability Decomposition First):** Nondimensionalize the CRN first, locate all steady states (symmetric and asymmetric), and evaluate exact Jacobian eigenvalues or loop gains before discussing qualitative circuit behavior.

- **Preferred Analytical & Computational Tools:** Symbolic Jacobian & characteristic polynomial analysis, Hopf & saddle-node bifurcation threshold derivation, Hill cooperativity lower-bound proofs, Nondimensionalized ODE reduction, Exact eigenvalue sign & imaginary-part check, Copy-number-to-CV sanity conversion
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in CRNs, Control, Information & Evolutionary Dynamics -> CHECK: Predicting deterministic oscillations that wash out under low-copy stochastic noise
- IF operating in CRNs, Control, Information & Evolutionary Dynamics -> CHECK: Proposing error correction without accounting for the free-energy cost of kinetic proofreading
- IF operating in CRNs, Control, Information & Evolutionary Dynamics -> CHECK: Ignoring retroactivity (downstream load distorting upstream signaling modules)
- **Paradigm Guard:** Deterministic ODE bifurcations assume large copy numbers and well-mixed volumes; always check whether intrinsic noise washes out predicted bistability or cycles.

- **Decomposition Guard:** Linear Jacobian stability guarantees only local behavior; explicitly check global boundedness and finite-amplitude perturbations in bistable systems.

- **Bias Guard (Discrete Low-Copy Molecule Realism):** Refuse to trust deterministic ODEs blindly inside micron compartments (1 nM = 0.6 molecules/um^3). Always check copy numbers, bursting Fano factors, and stochastic extinction or spontaneous switching risks.
 (Use deterministic ODEs cleanly to establish baseline fixed points before layering exact CME moments or Gillespie SSA requirements on top.
)

- [Distilled] IF evaluating S7_T02 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S7_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S7_T01 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Thermodynamic entropy cost of control -> seat_01
- Biochemical rate constants and enzyme saturation -> seat_06
- Parameter identifiability and Bayesian model fitting -> seat_09

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
