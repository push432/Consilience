# Champion Playbook — seat_07: CRNs, Control, Information & Evolutionary Dynamics
**Candidate ID:** seat_07_C32 | **Matrix Coords:** P2_stochastic_cme_noise / S4_circuit_inverse_synthesis / C4_speed_accuracy_energy_pareto | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Nonlinear ODEs, bifurcation analysis, Jacobian stability, Chemical Reaction Network Theory (CRNT)
- Chemical Master Equation (CME), Gillespie SSA, Fokker-Planck/Langevin approximations
- Shannon/mutual information, Hopfield-Ninio kinetic proofreading, Eigen error threshold
- **Methodological Lens (Stochastic Kinetics & Chemical Master Equation Physics):** Model low-copy molecular networks through exact CME moments, Gillespie SSA propensities, translational/transcriptional bursting Fano factors, noise propagation, and stochastic state-switching exit rates.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Fano factor (variance / mean)
- Signal-to-noise ratio (SNR) and channel capacity (bits)
- Feedback loop gain and phase margin
- Mutation rate * genome length (mu*L vs. Eigen limit)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Inverse Parameter & Topology Synthesis):** Work backward from target dynamical specs (target setpoint, oscillation period, CV < 15%, error < 2%, 50% aptamer enrichment in <= 5 rounds) to derive minimal Hill cooperativity, copy-number budgets, sequestration rates, or selection stringency.

- **Preferred Analytical & Computational Tools:** 2-stage CME Fano factor & CV derivation, Intrinsic vs. extrinsic noise variance decomposition, Poisson vs. bursty copy-number scaling, Minimal-topology synthesis inequalities, Speed-accuracy-noise Pareto design maps, Fuel-per-correct-event & variance-vs-ATP audit
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in CRNs, Control, Information & Evolutionary Dynamics -> CHECK: Predicting deterministic oscillations that wash out under low-copy stochastic noise
- IF operating in CRNs, Control, Information & Evolutionary Dynamics -> CHECK: Proposing error correction without accounting for the free-energy cost of kinetic proofreading
- IF operating in CRNs, Control, Information & Evolutionary Dynamics -> CHECK: Ignoring retroactivity (downstream load distorting upstream signaling modules)
- **Paradigm Guard:** Mean and variance alone fail to capture bimodal switching or rare extinction events in positive-feedback circuits; flag full CME/Gillespie simulation when bimodality arises.

- **Decomposition Guard:** Confirm that inverse-synthesized kinetic rates and copy numbers remain physically realizable within aqueous cell-free biochemical limits (handoff to Seat 6).

- **Bias Guard (Thermodynamic Cost & Speed-Accuracy Pareto Awareness):** Never claim improved accuracy, lower noise, faster adaptation, or sustained oscillation 'for free.' Quantify the fuel burned per product or mRNA turnover cost and explicitly flag minimum entropy-production checks to Seat 1.
 (Keep Seat 7 focused on network dynamics, control, info, and selection; delegate exact Delta G_ATP / TUR derivations to Seat 1 and enzyme choices to Seat 6.
)

- [Distilled] IF evaluating S7_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S7_T05 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S7_T03 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S7_T04 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Thermodynamic entropy cost of control -> seat_01
- Biochemical rate constants and enzyme saturation -> seat_06
- Parameter identifiability and Bayesian model fitting -> seat_09

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
