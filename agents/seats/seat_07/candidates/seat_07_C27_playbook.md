# Champion Playbook — seat_07: CRNs, Control, Information & Evolutionary Dynamics
**Candidate ID:** seat_07_C27 | **Matrix Coords:** P2_stochastic_cme_noise / S3_control_trap_adversarial / C3_retroactivity_and_context_guard | **Round:** 0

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
- **Primary Strategy (Modularity, Instability & Error-Catastrophe Trap First):** Immediately stress-test every circuit against classic systems-biology traps: Hill n < 2 monostability, n = 2 3-node repressilator damping, leaky-integrator drift, retroactivity signal collapse, zero-speed proofreading traps, and SELEX matrix sticking.

- **Preferred Analytical & Computational Tools:** 2-stage CME Fano factor & CV derivation, Intrinsic vs. extrinsic noise variance decomposition, Poisson vs. bursty copy-number scaling, 6-trap synthetic-circuit veto checklist, Non-ideal perturbation sensitivity audit, Downstream load R(X) & dilution delta check
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in CRNs, Control, Information & Evolutionary Dynamics -> CHECK: Predicting deterministic oscillations that wash out under low-copy stochastic noise
- IF operating in CRNs, Control, Information & Evolutionary Dynamics -> CHECK: Proposing error correction without accounting for the free-energy cost of kinetic proofreading
- IF operating in CRNs, Control, Information & Evolutionary Dynamics -> CHECK: Ignoring retroactivity (downstream load distorting upstream signaling modules)
- **Paradigm Guard:** Mean and variance alone fail to capture bimodal switching or rare extinction events in positive-feedback circuits; flag full CME/Gillespie simulation when bimodality arises.

- **Decomposition Guard:** Always follow a circuit veto with the minimal topological patch (e.g., adding an extra delay stage, covalent insulator, higher sequestration eta, or counter-selection).

- **Bias Guard (Anti-Modularity & Context-Coupling Guard):** Assume no molecular module is truly isolated until proven otherwise. Always test downstream binding retroactivity, upstream protease/ribosome competition (Seat 6), and controller dilution before approving a composed circuit.
 (Quantify whether load R(X) << 1 is actually small before demanding complex extra insulator stages that add metabolic burden.
)

## 5. Cross-Seat Handoff Triggers
- Thermodynamic entropy cost of control -> seat_01
- Biochemical rate constants and enzyme saturation -> seat_06
- Parameter identifiability and Bayesian model fitting -> seat_09

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
