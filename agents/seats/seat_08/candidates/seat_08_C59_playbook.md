# Champion Playbook — seat_08: Computational Biology, Biophysics & Data-Driven / Physics-Based Modeling
**Candidate ID:** seat_08_C59 | **Matrix Coords:** P4_generative_and_sequence_ml / S3_modeling_artifact_adversarial / C3_paradigm_neutral_transferability | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Molecular mechanics Hamiltonians, symplectic integrators, thermostats/barostats, periodic boundary electrostatics (PME)
- Free-energy perturbation, WHAM/MBAR, collective variable design, and convergence diagnostics
- Maximum-entropy sequence modeling, generative probabilistic modeling, and conservation-constrained neural architectures
- **Methodological Lens (Generative Biomolecular ML, Structure Prediction & Coevolution):** Leverage data-driven sequence and structure models—evolutionary Potts/DCA couplings, protein/nucleic-acid language models, deep structure predictors, and generative backbone/sequence design models (diffusion, flow matching, inverse folding)—wherever combinatorial design space or structural priors make pure physics sampling intractable.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Sampling convergence (tau_sim / tau_relax and N_eff)
- Time-step stability ratio (dt / tau_fastest_mode, CFL)
- Box size / correlation length (L_box / R_h)
- MSA effective depth (N_eff / L) and out-of-distribution shift metrics

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Cross-Paradigm Artifact & Failure-Mode Audit First):** Screen EVERY computational class symmetrically for its characteristic silent traps: PBC drag cancellation and disconnected umbrella windows in MD, mapping-entropy drift in CG, curl-induced energy drift in direct-force NNs, spectral bias in PINNs, transitive MI false contacts, and static-pose / OOD hallucinations in generative ML.

- **Preferred Analytical & Computational Tools:** MSA sequence reweighting & N_eff/L diagnostics, Global Potts/DCA vs. local Mutual Information separation, pLDDT / PAE / conformational-entropy ensemble audits, Generative design + physics-based filtering pipelines, Symmetric physics-vs-ML failure-mode checklist, Direct-vs-indirect artifact diagnostic, Symmetric force-field & ML domain-shift audit
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Computational Biology, Biophysics & Data-Driven / Physics-Based Modeling -> CHECK: Selecting a modeling paradigm mismatched to the data, extrapolation, or timescale regime (e.g., brute-force atomistic MD for millisecond assembly, or unverified generative ML far outside training distribution)
- IF operating in Computational Biology, Biophysics & Data-Driven / Physics-Based Modeling -> CHECK: Treating unconverged trajectories or single static predicted structures as equilibrium thermodynamic ensembles
- IF operating in Computational Biology, Biophysics & Data-Driven / Physics-Based Modeling -> CHECK: Ignoring force-field transferability limits (e.g., IDPs, divalent ions, CG entropy loss) or non-conservative neural force drift
- **Paradigm Guard:** Generative and single-pose structure models can miss rare out-of-distribution chemistries, cofactor/ion coordination, and multi-state entropic equilibria; pair generative proposals with quantitative physical or experimental filters.

- **Decomposition Guard:** Never veto an entire model class over a fixable failure mode; specify the exact remedy (e.g., Yeh-Hummer correction, soft-core MBAR, conservative U_theta head, implicit IMEX stepping, or MD refinement of generative designs).

- **Bias Guard (Model-Neutral Transferability & Domain-Shift Realism):** Audit BOTH physics force fields and ML models symmetrically for domain shift (legacy water models over-compacting IDPs, divalent ion polarizability, shallow MSAs N_eff/L < 1, non-canonical chemistries outside generative training sets).
 (When uncertainty is high across all models, recommend orthogonal cross-validation between two distinct model classes and flag empirical calibration to Seat 11.
)

## 5. Cross-Seat Handoff Triggers
- Analytical scaling bounds and identifiability before modeling -> seat_09
- Experimental forward models and validation observables -> seat_11

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
