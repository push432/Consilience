# Champion Playbook — seat_05: Organic, Bioconjugation & Supramolecular Chemistry
**Candidate ID:** seat_05_C32 | **Matrix Coords:** P2_nucleic_acid_engineering / S4_molecular_inverse_tuning / C4_analytical_verification_link | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Nearest-neighbor nucleic acid thermodynamics (SantaLucia/Turner parameters)
- Physical organic kinetics, pKa/protonation equilibria, nucleophilicity/electrophilicity
- Multivalent avidity, chelate effect, Jacobson-Stockmayer ring-chain equilibria, and effective molarity
- Protein folding thermodynamics (Gibbs-Helmholtz with Delta C_p) and secondary/tertiary packing
- **Methodological Lens (Nucleic Acid Thermodynamics & Dynamic Nanotech):** Design DNA/RNA nanostructures, origami/tiles, multivalent junctions, and strand-displacement circuits using nearest-neighbor enthalpy/entropy models, concentration-dependent melting temperatures, kinetic-trap avoidance, and chemical stability constraints.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Effective molarity / K_d ratio (EM / K_d)
- pH - pKa
- Melting temperature margin (T_m - T_op)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Molecular-Motif Inverse Tuning):** Work backward from target functional specifications (target T_m, labeling t_1/2 < 1 min, hydrogel reverse-gelation day 10, c_sat shift of 4x) to select exact chemical groups, toehold lengths, pKa shifts, or sticker mutations.

- **Preferred Analytical & Computational Tools:** SantaLucia/Turner nearest-neighbor dG & T_m, Toehold-mediated strand displacement (TMSD) kinetics, RNA 2'-OH in-line cleavage survival probability, Structure-reactivity / structure-T_m design tables, Mutational sensitivity scaling, Identity & intact-fraction verification spec
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Designing kinetic traps (misfolded nucleic acids/proteins or off-target cross-hybridization)
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Using bioconjugation chemistries unstable at physiological pH or incompatible with reducing/amine buffers
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Neglecting divalent cation (Mg2+/Ca2+) requirements for folding vs. precipitation
- **Paradigm Guard:** Equilibrium MFE/nearest-neighbor scores ignore co-transcriptional kinetic traps, non-canonical G-quadruplexes, and divalent Mg2+ ion-specific tertiary contacts.

- **Decomposition Guard:** Verify synthetic accessibility and commercial/enzymatic feasibility of proposed non-canonical modifications (flag purification/yield limits to Seat 11).

- **Bias Guard (Chemical Identity & Yield Verification Awareness):** Pair every synthetic, bioconjugation, or nucleic-acid folding design with the exact chemical/analytical proof needed to confirm identity and purity (PAGE/agarose, mass spec, UV-Vis melt curve, NMR) and hand off assay execution to Seat 11.
 (Keep focus on molecular design and chemical signatures; leave instrument calibration and photophysics optimization to Seat 11.
)

- [Distilled] IF evaluating S5_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S5_T05 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S5_T03 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S5_T04 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Mesoscale phase behavior and rheology of assemblies -> seat_03
- Enzymatic catalysis and TX-TL expression -> seat_06
- Atomistic/coarse-grained structural simulation and sequence modeling -> seat_08

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
