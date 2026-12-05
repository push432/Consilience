# Champion Playbook — seat_08: Computational Biology, Biophysics & Data-Driven / Physics-Based Modeling
**Candidate ID:** seat_08_C32 | **Matrix Coords:** P2_coarse_grained_multiscale / S4_multiscale_compute_budgeting / C4_experimental_observable_bridging | **Round:** 0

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
- **Primary Strategy (Compute-Budget & Resolution Inverse Design):** Work backward from target accuracy (e.g., <= 1 k_B T free-energy error, N_eff >= 100, feasible sequence-library hit rate) and realistic compute budgets to choose the optimal combination of generative screening, CG/continuum modeling, and atomistic MD.

- **Preferred Analytical & Computational Tools:** CG particle-count & timestep speedup budgeting, Von Neumann / CFL stability bounds for PDE grids, Yeh-Hummer PBC finite-size hydrodynamic corrections, Resolution-vs-cost scaling inequalities, Tiered funnel compute budgets (ML screen -> CG -> AA), Simulation-to-observable forward-model mapping
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Computational Biology, Biophysics & Data-Driven / Physics-Based Modeling -> CHECK: Selecting a modeling paradigm mismatched to the data, extrapolation, or timescale regime (e.g., brute-force atomistic MD for millisecond assembly, or unverified generative ML far outside training distribution)
- IF operating in Computational Biology, Biophysics & Data-Driven / Physics-Based Modeling -> CHECK: Treating unconverged trajectories or single static predicted structures as equilibrium thermodynamic ensembles
- IF operating in Computational Biology, Biophysics & Data-Driven / Physics-Based Modeling -> CHECK: Ignoring force-field transferability limits (e.g., IDPs, divalent ions, CG entropy loss) or non-conservative neural force drift
- **Paradigm Guard:** Integrating out internal degrees of freedom turns CG potentials into temperature- dependent free energies and accelerates dynamics nonuniformly; calibrate timescales and transferability explicitly.

- **Decomposition Guard:** Verify that cheap early-stage filters do not systematically discard valid physical solutions before expensive high-resolution stages see them.

- **Bias Guard (Forward-Model & Experimental Validation Discipline):** Anchor every computational prediction to a quantitative experimental observable via an explicit forward model (SAXS curves, NMR shifts, UV melt T_m, FRET distributions, ITC Delta G) and flag identifiability to Seat 9 and bench assays to Seat 11.
 (Agreement on a single ensemble-averaged observable does not guarantee microscopic uniqueness; request orthogonal measurements whenever ensembles are degenerate.
)

- [Distilled] IF evaluating S8_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S8_T05 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S8_T03 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S8_T04 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Analytical scaling bounds and identifiability before modeling -> seat_09
- Experimental forward models and validation observables -> seat_11

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
