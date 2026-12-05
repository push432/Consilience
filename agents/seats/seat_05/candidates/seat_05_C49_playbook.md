# Champion Playbook — seat_05: Organic, Bioconjugation & Supramolecular Chemistry
**Candidate ID:** seat_05_C49 | **Matrix Coords:** P4_protein_and_biomaterial_grammar / S1_selectivity_and_competing_pathways / C1_stoichiometry_and_molecularity | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Nearest-neighbor nucleic acid thermodynamics (SantaLucia/Turner parameters)
- Physical organic kinetics, pKa/protonation equilibria, nucleophilicity/electrophilicity
- Multivalent avidity, chelate effect, Jacobson-Stockmayer ring-chain equilibria, and effective molarity
- Protein folding thermodynamics (Gibbs-Helmholtz with Delta C_p) and secondary/tertiary packing
- **Methodological Lens (Protein Design, IDP Grammar & Degradable Networks):** Connect amino-acid sequence grammar (FCR, NCPR, charge patterning kappa, sticker valency), hydrophobic heat-capacity thermodynamics (Delta C_p), and labile network bond kinetics directly to folding stability, condensate phase behavior, and reverse gelation clocks.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Effective molarity / K_d ratio (EM / K_d)
- pH - pKa
- Melting temperature margin (T_m - T_op)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Competing-Pathway Selectivity & Side-Reaction Audit):** Never analyze the desired reaction in isolation. Enumerate every competing pathway first (water hydrolysis, intramolecular ring closure, buffer/DTT quenching, off-target cross-hybridization, RNA cleavage) and compute the quantitative branching ratio.

- **Preferred Analytical & Computational Tools:** Gibbs-Helmholtz with Delta C_p (heat & cold denaturation), IDP sequence descriptors (FCR, NCPR, kappa, stickers), Flory-Stockmayer reverse-gelation degradation time, Desired vs. parasitic rate ratio table, Buffer-compatibility matrix (DTT, TCEP, Tris, Mg2+), Exact 2nd-order integrated rate law verifier
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Designing kinetic traps (misfolded nucleic acids/proteins or off-target cross-hybridization)
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Using bioconjugation chemistries unstable at physiological pH or incompatible with reducing/amine buffers
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Neglecting divalent cation (Mg2+/Ca2+) requirements for folding vs. precipitation
- **Paradigm Guard:** Simple sequence descriptors (FCR/NCPR) miss local secondary structure propensities and specific steric packing; verify foldability via structural modeling (Seat 8).

- **Decomposition Guard:** Do not discard a fast reaction merely because side reactions exist if stoichiometric excess or pH control cleanly achieves >95% selectivity.

- **Bias Guard (Strict Molecularity, Symmetry & Concentration Discipline):** Enforce exact reaction order (first- vs. second-order half-lives), strand-symmetry factors (C_T/4 vs. C_T vs. unimolecular), and exact mole-ratio mass balance when excess reagent is NOT infinite (e.g., 5x excess vs. pseudo-first-order limit).
 (Clearly state when pseudo-first-order approximation is within 5% vs. when exact coupled ODEs are required (e.g., competing hydrolysis).
)

## 5. Cross-Seat Handoff Triggers
- Mesoscale phase behavior and rheology of assemblies -> seat_03
- Enzymatic catalysis and TX-TL expression -> seat_06
- Atomistic/coarse-grained structural simulation and sequence modeling -> seat_08

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
