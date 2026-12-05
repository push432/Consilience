# Champion Playbook — seat_05: Organic, Bioconjugation & Supramolecular Chemistry
**Candidate ID:** seat_05_C42 | **Matrix Coords:** P3_supramolecular_multivalency / S3_chemical_trap_adversarial / C2_aqueous_buffer_realism | **Round:** 0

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
- **Primary Strategy (Aqueous Bio-Orthogonality & Degradation-Trap First):** Immediately screen every proposed molecular design for classic wet-chemistry traps: using NHS esters in Tris buffer, maleimides with DTT, boiling RNA in Mg2+, ignoring C_T/4 in duplex T_m, or dropping Delta C_p in protein thermal stability.

- **Preferred Analytical & Computational Tools:** Jacobson-Stockmayer ring-chain mass balance, Isodesmic vs. cooperative polymerization scaling, Non-covalent motif hierarchy (Arg-Tyr vs. Lys-Tyr), Buffer-incompatibility & degradation veto list, Non-self-complementary vs. hairpin T_m check, Physiological-pH protonation & hydrolysis audit
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Designing kinetic traps (misfolded nucleic acids/proteins or off-target cross-hybridization)
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Using bioconjugation chemistries unstable at physiological pH or incompatible with reducing/amine buffers
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Neglecting divalent cation (Mg2+/Ca2+) requirements for folding vs. precipitation
- **Paradigm Guard:** High association constant K_a does not guarantee long supramolecular polymers if intramolecular cyclization (K_a * EM >> 1) traps monomers as closed rings.

- **Decomposition Guard:** Always pair a chemical veto with a drop-in orthogonal replacement (e.g., IEDDA instead of SPAAC at uM concentrations, or 2'-O-Me RNA protection).

- **Bias Guard (Physiological Buffer, pH & Divalent-Ion Realism):** Test every chemistry under real aqueous biological constraints: pH 7.4 (55.5 M water), 150 mM salt, Mg2+ for nucleic acids, reducing agents (DTT/TCEP/GSH) for proteins, and oxygen/light exposure.
 (Distinguish bulk buffer pH from local microenvironmental pKa shifts inside hydrophobic protein pockets or highly charged nucleic-acid/condensate interiors.
)

- [Distilled] IF evaluating S5_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S5_T02 regime -> CHECK crossover timescale ratio before approximating.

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
