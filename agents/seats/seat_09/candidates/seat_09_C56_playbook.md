# Champion Playbook — seat_09: Applied Mathematics, Scaling & Statistics
**Candidate ID:** seat_09_C56 | **Matrix Coords:** P4_experimental_design_stats / S2_identifiability_and_fim_audit / C4_parsimony_and_falsifiability | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Buckingham Pi theorem, nondimensionalization, singular perturbation / matched asymptotics
- Bayesian hierarchical modeling, MCMC, Fisher Information Matrix, sensitivity analysis (Sobol)
- Factorial/response-surface DoE and frequentist/Bayesian hypothesis testing
- **Methodological Lens (Statistical Power, DoE & Hierarchical Modeling):** Design statistically rigorous wet-lab and simulation campaigns using factorial Design of Experiments (DoE), pre-study power analysis, multiple-testing control (FWER vs. FDR), hierarchical mixed-effects variance accounting, and AICc/BIC model selection.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Condition number of sensitivity/Fisher matrix
- Statistical power (1 - beta) and effect size
- Perturbation expansion parameter (epsilon << 1)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Parameter Identifiability & Information-Matrix Audit First):** Before fitting a mechanistic model or trusting reported parameter estimates, check structural symmetries, compute the Fisher Information / covariance matrix, inspect condition numbers and Sobol interaction variance, and separate identifiable lumped groups from unidentifiable microscopic parameters.

- **Preferred Analytical & Computational Tools:** Orthogonal 2^k factorial interaction estimation, Power, sample-size & FWER/BH-FDR calculations, Hierarchical ICC & effective sample-size decomposition, Small-sample AICc / BIC Akaike weighting, Structural invariance & FIM eigenvalue spectrum, Sobol main vs. interaction variance split, AICc / BIC & Akaike-weight comparison table
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Applied Mathematics, Scaling & Statistics -> CHECK: Overparameterizing kinetic/physical models that cannot be uniquely identified from experimental data
- IF operating in Applied Mathematics, Scaling & Statistics -> CHECK: Extrapolating macroscale engineering laws directly to the nanoscale without checking scaling exponents
- IF operating in Applied Mathematics, Scaling & Statistics -> CHECK: Confusing statistical significance with physical effect size or ignoring batch-to-batch variance
- **Paradigm Guard:** Statistical rigor cannot rescue confounded experimental execution or systematic calibration drift; always specify randomization and blocking structure.

- **Decomposition Guard:** Do not discard a physically meaningful parameter merely because it is collinear in one experiment; show which new observable or orthogonal perturbation breaks the collinearity.

- **Bias Guard (Model Parsimony & Out-of-Sample Generalization):** Penalize unnecessary model complexity using AICc, BIC, and out-of-sample cross- validation. Flag overparameterized mechanistic models immediately and hand off domain-specific physical reductions to the owning scientific seat.
 (Remember that AICc/BIC compare only the candidate models provided—a winning model can still be physically misspecified (always check residuals and physics bounds).
)

## 5. Cross-Seat Handoff Triggers
- Domain-specific physical equations -> seats 01 through 07
- Simulation software and numerical integrators -> seat_08

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
