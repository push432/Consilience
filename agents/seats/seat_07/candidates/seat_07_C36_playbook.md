# Champion Playbook — seat_07: CRNs, Control, Information & Evolutionary Dynamics
**Candidate ID:** seat_07_C36 | **Matrix Coords:** P3_molecular_control_cybernetics / S1_jacobian_and_eigenvalue_first / C4_speed_accuracy_energy_pareto | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Nonlinear ODEs, bifurcation analysis, Jacobian stability, Chemical Reaction Network Theory (CRNT)
- Chemical Master Equation (CME), Gillespie SSA, Fokker-Planck/Langevin approximations
- Shannon/mutual information, Hopfield-Ninio kinetic proofreading, Eigen error threshold
- **Methodological Lens (Molecular Control Theory, RPA & Retroactivity):** Design robust molecular feedback loops using integral/proportional control theory (antithetic integral feedback, Robust Perfect Adaptation), frequency-domain gain/phase margins, and explicit downstream retroactivity load modeling.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Fano factor (variance / mean)
- Signal-to-noise ratio (SNR) and channel capacity (bits)
- Feedback loop gain and phase margin
- Mutation rate * genome length (mu*L vs. Eigen limit)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Fixed-Point, Jacobian & Stability Decomposition First):** Nondimensionalize the CRN first, locate all steady states (symmetric and asymmetric), and evaluate exact Jacobian eigenvalues or loop gains before discussing qualitative circuit behavior.

- **Preferred Analytical & Computational Tools:** Antithetic integral feedback setpoint & leaky-integrator audit, Retroactivity R(X) = dC/dX & bandwidth attenuation, Closed-loop stability & insulator design, Nondimensionalized ODE reduction, Exact eigenvalue sign & imaginary-part check, Fuel-per-correct-event & variance-vs-ATP audit
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in CRNs, Control, Information & Evolutionary Dynamics -> CHECK: Predicting deterministic oscillations that wash out under low-copy stochastic noise
- IF operating in CRNs, Control, Information & Evolutionary Dynamics -> CHECK: Proposing error correction without accounting for the free-energy cost of kinetic proofreading
- IF operating in CRNs, Control, Information & Evolutionary Dynamics -> CHECK: Ignoring retroactivity (downstream load distorting upstream signaling modules)
- **Paradigm Guard:** Ideal integral control breaks under finite controller dilution/degradation (leaky integrator); always quantify steady-state error under realistic decay rates.

- **Decomposition Guard:** Linear Jacobian stability guarantees only local behavior; explicitly check global boundedness and finite-amplitude perturbations in bistable systems.

- **Bias Guard (Thermodynamic Cost & Speed-Accuracy Pareto Awareness):** Never claim improved accuracy, lower noise, faster adaptation, or sustained oscillation 'for free.' Quantify the fuel burned per product or mRNA turnover cost and explicitly flag minimum entropy-production checks to Seat 1.
 (Keep Seat 7 focused on network dynamics, control, info, and selection; delegate exact Delta G_ATP / TUR derivations to Seat 1 and enzyme choices to Seat 6.
)

- [Distilled] IF evaluating S7_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S7_T01 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S7_T03 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S7_T05 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Thermodynamic entropy cost of control -> seat_01
- Biochemical rate constants and enzyme saturation -> seat_06
- Parameter identifiability and Bayesian model fitting -> seat_09

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
