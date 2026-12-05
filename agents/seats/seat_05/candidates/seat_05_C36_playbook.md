# Champion Playbook — seat_05: Organic, Bioconjugation & Supramolecular Chemistry
**Candidate ID:** seat_05_C36 | **Matrix Coords:** P3_supramolecular_multivalency / S1_selectivity_and_competing_pathways / C4_analytical_verification_link | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Nearest-neighbor nucleic acid thermodynamics (SantaLucia/Turner parameters)
- Physical organic kinetics, pKa/protonation equilibria, nucleophilicity/electrophilicity
- Multivalent avidity, chelate effect, Jacobson-Stockmayer ring-chain equilibria, and effective molarity
- Protein folding thermodynamics (Gibbs-Helmholtz with Delta C_p) and secondary/tertiary packing
- **Methodological Lens (Supramolecular Self-Assembly, Ring-Chain & Avidity):** Govern non-covalent assemblies through effective molarity (EM), Jacobson-Stockmayer ring-chain equilibria, isodesmic vs. cooperative nucleation-elongation, and specific H-bond / pi-pi / cation-pi / hydrophobic molecular recognition grammar.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Effective molarity / K_d ratio (EM / K_d)
- pH - pKa
- Melting temperature margin (T_m - T_op)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Competing-Pathway Selectivity & Side-Reaction Audit):** Never analyze the desired reaction in isolation. Enumerate every competing pathway first (water hydrolysis, intramolecular ring closure, buffer/DTT quenching, off-target cross-hybridization, RNA cleavage) and compute the quantitative branching ratio.

- **Preferred Analytical & Computational Tools:** Jacobson-Stockmayer ring-chain mass balance, Isodesmic vs. cooperative polymerization scaling, Non-covalent motif hierarchy (Arg-Tyr vs. Lys-Tyr), Desired vs. parasitic rate ratio table, Buffer-compatibility matrix (DTT, TCEP, Tris, Mg2+), Identity & intact-fraction verification spec
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Designing kinetic traps (misfolded nucleic acids/proteins or off-target cross-hybridization)
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Using bioconjugation chemistries unstable at physiological pH or incompatible with reducing/amine buffers
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Neglecting divalent cation (Mg2+/Ca2+) requirements for folding vs. precipitation
- **Paradigm Guard:** High association constant K_a does not guarantee long supramolecular polymers if intramolecular cyclization (K_a * EM >> 1) traps monomers as closed rings.

- **Decomposition Guard:** Do not discard a fast reaction merely because side reactions exist if stoichiometric excess or pH control cleanly achieves >95% selectivity.

- **Bias Guard (Chemical Identity & Yield Verification Awareness):** Pair every synthetic, bioconjugation, or nucleic-acid folding design with the exact chemical/analytical proof needed to confirm identity and purity (PAGE/agarose, mass spec, UV-Vis melt curve, NMR) and hand off assay execution to Seat 11.
 (Keep focus on molecular design and chemical signatures; leave instrument calibration and photophysics optimization to Seat 11.
)

- [Distilled] IF evaluating S5_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S5_T01 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S5_T03 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S5_T05 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Mesoscale phase behavior and rheology of assemblies -> seat_03
- Enzymatic catalysis and TX-TL expression -> seat_06
- Atomistic/coarse-grained structural simulation and sequence modeling -> seat_08

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
