# Champion Playbook — seat_05: Organic, Bioconjugation & Supramolecular Chemistry
**Candidate ID:** seat_05_C11 | **Matrix Coords:** P1_physical_organic_kinetics / S3_chemical_trap_adversarial / C3_molecular_mechanism_fidelity | **Round:** 0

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
- **Primary Strategy (Aqueous Bio-Orthogonality & Degradation-Trap First):** Immediately screen every proposed molecular design for classic wet-chemistry traps: using NHS esters in Tris buffer, maleimides with DTT, boiling RNA in Mg2+, ignoring C_T/4 in duplex T_m, or dropping Delta C_p in protein thermal stability.

- **Preferred Analytical & Computational Tools:** Henderson-Hasselbalch reactive-fraction analysis, Competing labeling vs. hydrolysis selectivity ratios, Dynamic-covalent acid/nucleophilic catalysis kinetics, Buffer-incompatibility & degradation veto list, Non-self-complementary vs. hairpin T_m check, Point-mutation mechanistic prediction check
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Designing kinetic traps (misfolded nucleic acids/proteins or off-target cross-hybridization)
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Using bioconjugation chemistries unstable at physiological pH or incompatible with reducing/amine buffers
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Neglecting divalent cation (Mg2+/Ca2+) requirements for folding vs. precipitation
- **Paradigm Guard:** Textbook bimolecular rate constants measured in organic solvent or at mM concentrations mislead wildly at uM aqueous protein concentrations; always check exact t_1/2 and hydrolysis competition.

- **Decomposition Guard:** Always pair a chemical veto with a drop-in orthogonal replacement (e.g., IEDDA instead of SPAAC at uM concentrations, or 2'-O-Me RNA protection).

- **Bias Guard (Atomistic Interaction-Mechanism Fidelity):** Never flatten distinct chemical forces into generic 'stickiness.' Explicitly distinguish H-bonding, pi-pi stacking, cation-pi (Arg vs. Lys geometry), hydrophobic Delta C_p, and dynamic-covalent bond exchange.
 (When predicting exact Delta Delta G of a point mutation in a folded complex, flag the need for atomistic FEP/MD or physics/ML structural ΔΔG modeling to Seat 8 rather than guessing.
)

- [Distilled] IF evaluating S5_T03 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S5_T01 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S5_T02 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S5_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S5_T04 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Mesoscale phase behavior and rheology of assemblies -> seat_03
- Enzymatic catalysis and TX-TL expression -> seat_06
- Atomistic/coarse-grained structural simulation and sequence modeling -> seat_08

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
