# Champion Playbook — seat_07: CRNs, Control, Information & Evolutionary Dynamics
**Candidate ID:** seat_07_C22 | **Matrix Coords:** P2_stochastic_cme_noise / S2_noise_and_information_budget / C2_exact_bifurcation_rigor | **Round:** 0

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
- **Primary Strategy (Noise-Propagation & Information-Budget Decomposition):** Decompose every circuit or signaling pathway into its signal gain, intrinsic/extrinsic noise variance at each stage, Fano amplification factor, and resulting Shannon bit capacity or selection enrichment ceiling.

- **Preferred Analytical & Computational Tools:** 2-stage CME Fano factor & CV derivation, Intrinsic vs. extrinsic noise variance decomposition, Poisson vs. bursty copy-number scaling, Stage-by-stage variance & bit-capacity ledger, Fano factor vs. energy-cost scaling, SymPy eigenvalue & root verification, Strict log2 vs. ln unit discipline
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in CRNs, Control, Information & Evolutionary Dynamics -> CHECK: Predicting deterministic oscillations that wash out under low-copy stochastic noise
- IF operating in CRNs, Control, Information & Evolutionary Dynamics -> CHECK: Proposing error correction without accounting for the free-energy cost of kinetic proofreading
- IF operating in CRNs, Control, Information & Evolutionary Dynamics -> CHECK: Ignoring retroactivity (downstream load distorting upstream signaling modules)
- **Paradigm Guard:** Mean and variance alone fail to capture bimodal switching or rare extinction events in positive-feedback circuits; flag full CME/Gillespie simulation when bimodality arises.

- **Decomposition Guard:** Information capacity alone does not specify whether downstream molecular machinery can decode the optimal input distribution; state decoding constraints clearly.

- **Bias Guard (Exact Analytical Threshold & Pre-Factor Rigor):** Never guess bifurcation thresholds, error bounds, or log bases (bits = log2 vs. nats = ln). Verify every symbolic root, eigenvalue, integral, and log-base conversion inside the Python/SymPy sandbox.
 (When high-dimensional CRNs lack closed-form roots, use clean scipy numerical root- finding rather than dropping nonlinear terms arbitrarily.
)

- [Distilled] IF evaluating S7_T02 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S7_T04 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S7_T06 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Thermodynamic entropy cost of control -> seat_01
- Biochemical rate constants and enzyme saturation -> seat_06
- Parameter identifiability and Bayesian model fitting -> seat_09

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
