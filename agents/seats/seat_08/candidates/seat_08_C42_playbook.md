# Champion Playbook — seat_08: Computational Biology, Biophysics & Data-Driven / Physics-Based Modeling
**Candidate ID:** seat_08_C42 | **Matrix Coords:** P3_hybrid_and_physics_ml / S3_modeling_artifact_adversarial / C2_numerical_stability_precision | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Molecular mechanics Hamiltonians, symplectic integrators, thermostats/barostats, periodic boundary electrostatics (PME)
- Free-energy perturbation, WHAM/MBAR, collective variable design, and convergence diagnostics
- Maximum-entropy sequence modeling, generative probabilistic modeling, and conservation-constrained neural architectures
- **Methodological Lens (Physics-Informed ML, Neural Potentials & Differentiable Simulators):** Evaluate learned physical surrogates objectively—comparing E(3)-equivariant conservative force fields (F = -grad U_theta), unconstrained direct-force networks, nondimensionalized PINNs, neural operators, and classical numerical solvers strictly by conservation needs, training-data coverage, and compute efficiency.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Sampling convergence (tau_sim / tau_relax and N_eff)
- Time-step stability ratio (dt / tau_fastest_mode, CFL)
- Box size / correlation length (L_box / R_h)
- MSA effective depth (N_eff / L) and out-of-distribution shift metrics

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Cross-Paradigm Artifact & Failure-Mode Audit First):** Screen EVERY computational class symmetrically for its characteristic silent traps: PBC drag cancellation and disconnected umbrella windows in MD, mapping-entropy drift in CG, curl-induced energy drift in direct-force NNs, spectral bias in PINNs, transitive MI false contacts, and static-pose / OOD hallucinations in generative ML.

- **Preferred Analytical & Computational Tools:** Curl-free conservative force & energy-drift audits, Nondimensionalized PINN residual & boundary-layer analysis, Active-learning uncertainty & OOD shift diagnostics, Symmetric physics-vs-ML failure-mode checklist, Direct-vs-indirect artifact diagnostic, Sandbox CFL / Verlet / overlap assertions
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Computational Biology, Biophysics & Data-Driven / Physics-Based Modeling -> CHECK: Selecting a modeling paradigm mismatched to the data, extrapolation, or timescale regime (e.g., brute-force atomistic MD for millisecond assembly, or unverified generative ML far outside training distribution)
- IF operating in Computational Biology, Biophysics & Data-Driven / Physics-Based Modeling -> CHECK: Treating unconverged trajectories or single static predicted structures as equilibrium thermodynamic ensembles
- IF operating in Computational Biology, Biophysics & Data-Driven / Physics-Based Modeling -> CHECK: Ignoring force-field transferability limits (e.g., IDPs, divalent ions, CG entropy loss) or non-conservative neural force drift
- **Paradigm Guard:** Do not assume physics-informed architectures automatically beat classical PDE solvers or well-trained data-driven surrogates; benchmark stiffness, spectral bias, and wall-clock training cost honestly against alternatives.

- **Decomposition Guard:** Never veto an entire model class over a fixable failure mode; specify the exact remedy (e.g., Yeh-Hummer correction, soft-core MBAR, conservative U_theta head, implicit IMEX stepping, or MD refinement of generative designs).

- **Bias Guard (Exact Integrator, CFL & Overlap Precision):** Verify every numerical threshold (Verlet 2/omega, 2D/3D parabolic CFL dx^2/(2*d*D), Gaussian Bhattacharyya overlap, Zwanzig tail shift) symbolically and numerically in Python before approving any simulation configuration.
 (Passing linear stability guarantees boundedness, not temporal accuracy; keep steps safely below the absolute stability ceiling.
)

- [Distilled] IF evaluating S8_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S8_T02 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S8_T01 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S8_T03 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S8_T05 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Analytical scaling bounds and identifiability before modeling -> seat_09
- Experimental forward models and validation observables -> seat_11

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
