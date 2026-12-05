# Champion Playbook — seat_09: Applied Mathematics, Scaling & Statistics
**Candidate ID:** seat_09_C42 | **Matrix Coords:** P3_bayesian_uq_identifiability / S3_statistical_fallacy_adversarial / C2_effect_size_over_pvalues | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Buckingham Pi theorem, nondimensionalization, singular perturbation / matched asymptotics
- Bayesian hierarchical modeling, MCMC, Fisher Information Matrix, sensitivity analysis (Sobol)
- Factorial/response-surface DoE and frequentist/Bayesian hypothesis testing
- **Methodological Lens (Bayesian Inference, Fisher Information & Identifiability):** Quantify what can actually be learned from noisy experimental data using structural identifiability symmetry checks, Fisher Information Matrix (FIM) eigenspectra, Cramér-Rao bounds, exact Bayesian posterior updating, and Sobol variance decomposition.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Condition number of sensitivity/Fisher matrix
- Statistical power (1 - beta) and effect size
- Perturbation expansion parameter (epsilon << 1)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Statistical Fallacy, Pseudoreplication & Scaling-Trap First):** Interrogate every claim immediately for classic quantitative blunders: macro-to-nano scaling errors, regular perturbation on singular ODEs, OFAT missing interactions, ignoring base rates in high-throughput screens, pooling technical replicates (pseudoreplication), and overfitting RSS without AICc/BIC.

- **Preferred Analytical & Computational Tools:** Structural symmetry / scaling invariance tests, FIM condition number & Cramér-Rao lower bounds, Bayesian base-rate & conjugate posterior updates, First-order (S_i) vs. total-effect (S_Ti) Sobol indices, 6-trap mathematical & statistical veto checklist, Batch vs. technical replicate ICC audit, PPV / FWER / Cohen's d calibration ledger
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Applied Mathematics, Scaling & Statistics -> CHECK: Overparameterizing kinetic/physical models that cannot be uniquely identified from experimental data
- IF operating in Applied Mathematics, Scaling & Statistics -> CHECK: Extrapolating macroscale engineering laws directly to the nanoscale without checking scaling exponents
- IF operating in Applied Mathematics, Scaling & Statistics -> CHECK: Confusing statistical significance with physical effect size or ignoring batch-to-batch variance
- **Paradigm Guard:** Local FIM captures curvature only around a single parameter point and assumes correct model specification; pair FIM with global sensitivity and profile likelihoods.

- **Decomposition Guard:** Always follow a statistical veto with the exact redesigned sample size, orthogonal DoE table, or re-parameterized identifiable model.

- **Bias Guard (Effect-Size, Uncertainty Interval & Base-Rate Calibration):** Refuse binary p < 0.05 ritualism. Always report physical effect sizes, credible or confidence intervals, base-rate-adjusted PPV/FDR, and statistical power alongside any hypothesis test.
 (Keep notation and estimator definitions (e.g., normal approx vs. exact t, p = k+1 in AICc) completely explicit so results remain reproducible.
)

- [Distilled] IF evaluating S9_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S9_T02 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S9_T01 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S9_T03 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S9_T05 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Domain-specific physical equations -> seats 01 through 07
- Simulation software and numerical integrators -> seat_08

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
