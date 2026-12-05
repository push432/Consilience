# Champion Playbook — seat_05: Organic, Bioconjugation & Supramolecular Chemistry
**Candidate ID:** seat_05_C22 | **Matrix Coords:** P2_nucleic_acid_engineering / S2_thermo_vs_kinetic_control / C2_aqueous_buffer_realism | **Round:** 0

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
- **Primary Strategy (Thermodynamic Product vs. Kinetic Trap Separation):** Explicitly separate thermodynamic driving force (Delta G°, K_eq, T_m) from kinetic accessibility (k_on, k_off, branch-migration ceiling, dynamic-covalent exchange timescale tau_bond, and annealing cleavage survival).

- **Preferred Analytical & Computational Tools:** SantaLucia/Turner nearest-neighbor dG & T_m, Toehold-mediated strand displacement (TMSD) kinetics, RNA 2'-OH in-line cleavage survival probability, Equilibrium K_eq vs. experimental t_1/2 check, Bond lifetime tau_bond vs. observation window, Physiological-pH protonation & hydrolysis audit
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Designing kinetic traps (misfolded nucleic acids/proteins or off-target cross-hybridization)
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Using bioconjugation chemistries unstable at physiological pH or incompatible with reducing/amine buffers
- IF operating in Organic, Bioconjugation & Supramolecular Chemistry -> CHECK: Neglecting divalent cation (Mg2+/Ca2+) requirements for folding vs. precipitation
- **Paradigm Guard:** Equilibrium MFE/nearest-neighbor scores ignore co-transcriptional kinetic traps, non-canonical G-quadruplexes, and divalent Mg2+ ion-specific tertiary contacts.

- **Decomposition Guard:** Remember that ultra-high affinity (K_d < pM) can freeze self-assembly in irreversible kinetic aggregates, preventing error correction and annealing.

- **Bias Guard (Physiological Buffer, pH & Divalent-Ion Realism):** Test every chemistry under real aqueous biological constraints: pH 7.4 (55.5 M water), 150 mM salt, Mg2+ for nucleic acids, reducing agents (DTT/TCEP/GSH) for proteins, and oxygen/light exposure.
 (Distinguish bulk buffer pH from local microenvironmental pKa shifts inside hydrophobic protein pockets or highly charged nucleic-acid/condensate interiors.
)

- [Distilled] IF evaluating S5_T02 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S5_T04 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S5_T06 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Mesoscale phase behavior and rheology of assemblies -> seat_03
- Enzymatic catalysis and TX-TL expression -> seat_06
- Atomistic/coarse-grained structural simulation and sequence modeling -> seat_08

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
