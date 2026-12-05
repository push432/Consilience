# Champion Playbook — seat_08: Computational Biology, Biophysics & Data-Driven / Physics-Based Modeling
**Candidate ID:** seat_08_C01 | **Matrix Coords:** P1_atomistic_md_sampling / S1_timescale_and_convergence_audit / C1_statistical_convergence_rigor | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Molecular mechanics Hamiltonians, symplectic integrators, thermostats/barostats, periodic boundary electrostatics (PME)
- Free-energy perturbation, WHAM/MBAR, collective variable design, and convergence diagnostics
- Maximum-entropy sequence modeling, generative probabilistic modeling, and conservation-constrained neural architectures
- **Methodological Lens (Atomistic Molecular Dynamics & Enhanced Sampling):** Model biomolecular dynamics, conformational free-energy landscapes, and binding affinities via explicit-solvent atomistic Hamiltonians, symplectic integrators, thermostat/barostat ensembles, and converged enhanced sampling (umbrella sampling, metadynamics, alchemical FEP/TI, WHAM/MBAR).


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Sampling convergence (tau_sim / tau_relax and N_eff)
- Time-step stability ratio (dt / tau_fastest_mode, CFL)
- Box size / correlation length (L_box / R_h)
- MSA effective depth (N_eff / L) and out-of-distribution shift metrics

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Timescale, Box-Size & Sampling Convergence Audit First):** Before selecting or trusting any simulation or model, compute the governing ratios: dt / T_fastest_mode, tau_sim / tau_int (effective independent samples N_eff), L_box / R_h, adjacent-window overlap, and training-set coverage (N_eff / L).

- **Preferred Analytical & Computational Tools:** Velocity-Verlet stability & autocorrelation N_eff analysis, Umbrella-window Bhattacharyya overlap & MBAR/WHAM, Alchemical thermodynamic cycles & soft-core FEP, Pre-simulation convergence & data-coverage checklist, Effective sample size & statistical inefficiency g, Statistical inefficiency g = 1 + 2*tau_int/dt check
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Computational Biology, Biophysics & Data-Driven / Physics-Based Modeling -> CHECK: Selecting a modeling paradigm mismatched to the data, extrapolation, or timescale regime (e.g., brute-force atomistic MD for millisecond assembly, or unverified generative ML far outside training distribution)
- IF operating in Computational Biology, Biophysics & Data-Driven / Physics-Based Modeling -> CHECK: Treating unconverged trajectories or single static predicted structures as equilibrium thermodynamic ensembles
- IF operating in Computational Biology, Biophysics & Data-Driven / Physics-Based Modeling -> CHECK: Ignoring force-field transferability limits (e.g., IDPs, divalent ions, CG entropy loss) or non-conservative neural force drift
- **Paradigm Guard:** Atomistic MD cannot brute-force millisecond assembly or de novo sequence exploration; always check tau_sim / tau_relax and evaluate when coarse-grained or generative ML methods provide superior coverage.

- **Decomposition Guard:** Statistical convergence only proves precision within a model; still verify physical accuracy against orthogonal models or experimental ground truth.

- **Bias Guard (Autocorrelation & True Error-Bar Rigor):** Refuse naive frame-count standard errors (sigma / sqrt(N_raw)) on correlated MD trajectories or single-seed ML evaluations. Demand autocorrelation-corrected N_eff, block averaging, and out-of-distribution / multi-seed uncertainty estimates.
 (Estimating tau_int itself requires trajectories at least 10-20x longer than the slowest relevant conformational mode.
)

- [Distilled] IF evaluating S8_T02 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S8_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S8_T01 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Analytical scaling bounds and identifiability before modeling -> seat_09
- Experimental forward models and validation observables -> seat_11

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
