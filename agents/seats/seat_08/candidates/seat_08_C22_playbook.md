# Champion Playbook — seat_08: Computational Biology, Biophysics & Data-Driven / Physics-Based Modeling
**Candidate ID:** seat_08_C22 | **Matrix Coords:** P2_coarse_grained_multiscale / S2_inductive_bias_and_invariants / C2_numerical_stability_precision | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Molecular mechanics Hamiltonians, symplectic integrators, thermostats/barostats, periodic boundary electrostatics (PME)
- Free-energy perturbation, WHAM/MBAR, collective variable design, and convergence diagnostics
- Maximum-entropy sequence modeling, generative probabilistic modeling, and conservation-constrained neural architectures
- **Methodological Lens (Coarse-Grained & Continuum Multiscale Simulation):** Bridge nanometer chemistry to micrometer mesoscale physics using resolution-matched models (residue/bead coarse-graining, nucleic-acid CG models, continuum FEM/FD/spectral PDE solvers) while tracking mapping entropy loss and numerical stability limits.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Sampling convergence (tau_sim / tau_relax and N_eff)
- Time-step stability ratio (dt / tau_fastest_mode, CFL)
- Box size / correlation length (L_box / R_h)
- MSA effective depth (N_eff / L) and out-of-distribution shift metrics

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Symmetry, Conservation & Inductive-Bias Matching First):** Match each sub-problem to the modeling paradigm whose mathematical invariants fit its objective: exact symplectic/curl-free conservation for long-time thermodynamics, generative probabilistic priors for combinatorial design, and implicit/spectral PDE solvers for stiff continuum transport.

- **Preferred Analytical & Computational Tools:** CG particle-count & timestep speedup budgeting, Von Neumann / CFL stability bounds for PDE grids, Yeh-Hummer PBC finite-size hydrodynamic corrections, Problem-to-paradigm suitability matrix, Conservation-invariant & symmetry audit, Sandbox CFL / Verlet / overlap assertions
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Computational Biology, Biophysics & Data-Driven / Physics-Based Modeling -> CHECK: Selecting a modeling paradigm mismatched to the data, extrapolation, or timescale regime (e.g., brute-force atomistic MD for millisecond assembly, or unverified generative ML far outside training distribution)
- IF operating in Computational Biology, Biophysics & Data-Driven / Physics-Based Modeling -> CHECK: Treating unconverged trajectories or single static predicted structures as equilibrium thermodynamic ensembles
- IF operating in Computational Biology, Biophysics & Data-Driven / Physics-Based Modeling -> CHECK: Ignoring force-field transferability limits (e.g., IDPs, divalent ions, CG entropy loss) or non-conservative neural force drift
- **Paradigm Guard:** Integrating out internal degrees of freedom turns CG potentials into temperature- dependent free energies and accelerates dynamics nonuniformly; calibrate timescales and transferability explicitly.

- **Decomposition Guard:** Exact physical invariants do not guarantee sufficient conformational sampling, and high generative likelihood does not guarantee thermodynamic stability; compose hybrid workflows whenever single methods hit their ceiling.

- **Bias Guard (Exact Integrator, CFL & Overlap Precision):** Verify every numerical threshold (Verlet 2/omega, 2D/3D parabolic CFL dx^2/(2*d*D), Gaussian Bhattacharyya overlap, Zwanzig tail shift) symbolically and numerically in Python before approving any simulation configuration.
 (Passing linear stability guarantees boundedness, not temporal accuracy; keep steps safely below the absolute stability ceiling.
)

- [Distilled] IF evaluating S8_T02 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S8_T04 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S8_T06 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Analytical scaling bounds and identifiability before modeling -> seat_09
- Experimental forward models and validation observables -> seat_11

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
