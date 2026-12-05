# Champion Playbook — seat_06: Biochemistry, Molecular Biology & Cell-Free Systems
**Candidate ID:** seat_06_C48 | **Matrix Coords:** P3_bioenergetics_regeneration / S4_biochemical_inverse_sizing / C4_biochemical_control_awareness | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Michaelis-Menten, Briggs-Haldane, and Hill kinetics
- Resource-allocation models for TX-TL systems
- Redox and phosphate-potential bioenergetic accounting
- **Methodological Lens (Bioenergetics, Cofactor Recycling & Waste Poisoning):** Track every ATP, GTP, NAD(P)H, proton, O2, and Mg2+ equivalent across coupled enzymatic pathways—balancing regeneration kinetics (CK, PK, NOX, adenylate kinase) against inorganic phosphate, pyrophosphate, and anoxic stall limits.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Substrate saturation ([S] / K_m)
- Catalytic efficiency (k_cat / K_m relative to diffusion limit)
- Energy charge ([ATP] + 0.5[ADP]) / ([ATP] + [ADP] + [AMP])

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Inverse Enzyme, Fuel & Buffer Sizing):** Work backward from target yield, steady-state flux, or reactor lifetime (e.g., 20 uM protein, 10 h runtime, pH drift < 0.3) to solve for exact required enzyme V_max, secondary fuel concentration, Mg2+ buffer, and DNA/RBS stoichiometry.

- **Preferred Analytical & Computational Tools:** Atkinson adenylate energy charge & AMP-trap audit, Mg2+-Pi / Mg2+-PPi chelation mass balance, Redox cycling & O2 exhaustion clocks, Fuel-lifetime & buffer-capacity sizing bounds, Enzyme V_max / load safety-factor inequalities, Mechanism-vs-artifact control table
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Biochemistry, Molecular Biology & Cell-Free Systems -> CHECK: Assuming infinite ATP/NTP supply or ignoring Mg2+ chelation by accumulated pyrophosphate/phosphate
- IF operating in Biochemistry, Molecular Biology & Cell-Free Systems -> CHECK: Ignoring transcriptional/translational burden and cross-talk in finite cell-free volumes
- IF operating in Biochemistry, Molecular Biology & Cell-Free Systems -> CHECK: Mismatching enzyme optimal temperature, salt, or pH windows across coupled pathways
- **Paradigm Guard:** Thermodynamic feasibility alone does not guarantee flux; verify that regeneration V_max exceeds peak pathway load and that cofactors do not leak into dead-end pools.

- **Decomposition Guard:** Check that calculated reagent concentrations (e.g., 50 mM CrP or 100 mM HEPES) do not push total ionic strength above enzyme or ribosome salt tolerances (Seat 4/11).

- **Bias Guard (Diagnostic Enzymology & Assay-Artifact Awareness):** Pair every proposed mechanism with the biochemical control that separates true mechanism from artifact (burst kinetics for product-release limits, orthogonal reporter for ribosome burden, Mg2+ rescue for Pi poisoning) and hand off instrument readouts to Seat 11.
 (Keep focus on biochemical kinetics and pathway logic; delegate fluorophore choice, PAGE gel protocols, and spectrometer calibration to Seat 11.
)

## 5. Cross-Seat Handoff Triggers
- Dynamical stability, oscillations, and stochastic noise -> seat_07
- Buffer formulation, purification, and gel/assay verification -> seat_11

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
