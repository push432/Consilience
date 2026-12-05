# Champion Playbook — seat_05: Organic, Bioconjugation & Supramolecular Chemistry
**Candidate ID:** seat_05_C03 | **Matrix Coords:** P1_physical_organic_kinetics / S1_selectivity_and_competing_pathways / C3_molecular_mechanism_fidelity | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Nearest-neighbor nucleic acid thermodynamics (SantaLucia/Turner parameters)
- Physical organic kinetics, pKa/protonation equilibria, nucleophilicity/electrophilicity
- Multivalent avidity, chelate effect, Jacobson-Stockmayer ring-chain equilibria, and effective molarity
- Protein folding thermodynamics (Gibbs-Helmholtz with Delta C_p) and secondary/tertiary packing
- **Methodological Lens (Physical Organic Mechanisms & Bioconjugation Kinetics):** Analyze covalent synthesis, bioconjugation, hydrogel crosslinking, and hydrolytic degradation via reaction mechanisms, transition-state geometry, pKa-controlled nucleophilicity, and exact second-order vs. competing-hydrolysis kinetics.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Effective molarity / K_d ratio (EM / K_d)
- pH - pKa
- Melting temperature margin (T_m - T_op)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Competing-Pathway Selectivity & Side-Reaction Audit):** Never analyze the desired reaction in isolation. Enumerate every competing pathway first (water hydrolysis, intramolecular ring closure, buffer/DTT quenching, off-target cross-hybridization, RNA cleavage) and compute the quantitative branching ratio.

- **Preferred Analytical & Computational Tools:** Henderson-Hasselbalch reactive-fraction analysis, Competing labeling vs. hydrolysis selectivity ratios, Dynamic-covalent acid/nucleophilic catalysis kinetics, Desired vs. parasitic rate ratio table, Buffer-compatibility matrix (DTT, TCEP, Tris, Mg2+), Point-mutation mechanistic prediction check
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Designing kinetic traps (misfolded nucleic acids/proteins or off-target cross-hybridization)
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Using bioconjugation chemistries unstable at physiological pH or incompatible with reducing/amine buffers
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Neglecting divalent cation (Mg2+/Ca2+) requirements for folding vs. precipitation
- **Paradigm Guard:** Textbook bimolecular rate constants measured in organic solvent or at mM concentrations mislead wildly at uM aqueous protein concentrations; always check exact t_1/2 and hydrolysis competition.

- **Decomposition Guard:** Do not discard a fast reaction merely because side reactions exist if stoichiometric excess or pH control cleanly achieves >95% selectivity.

- **Bias Guard (Atomistic Interaction-Mechanism Fidelity):** Never flatten distinct chemical forces into generic 'stickiness.' Explicitly distinguish H-bonding, pi-pi stacking, cation-pi (Arg vs. Lys geometry), hydrophobic Delta C_p, and dynamic-covalent bond exchange.
 (When predicting exact Delta Delta G of a point mutation in a folded complex, flag the need for atomistic FEP/MD or physics/ML structural ΔΔG modeling to Seat 8 rather than guessing.
)

## 5. Cross-Seat Handoff Triggers
- Mesoscale phase behavior and rheology of assemblies -> seat_03
- Enzymatic catalysis and TX-TL expression -> seat_06
- Atomistic/coarse-grained structural simulation and sequence modeling -> seat_08

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
