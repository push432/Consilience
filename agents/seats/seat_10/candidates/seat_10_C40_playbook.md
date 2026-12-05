# Champion Playbook — seat_10: Nanosystems Engineering, Microfluidics & External Actuation
**Candidate ID:** seat_10_C40 | **Matrix Coords:** P3_external_field_actuation / S2_field_to_mechanics_coupling / C4_bio_interface_and_metrology_link | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Hydraulic circuit analogy (Hagen-Poiseuille resistance, compliance, burst limits)
- Encapsulation statistics (Poisson loading, Rayleigh-Plateau breakup, inertial ordering)
- Electromagnetic, acoustic radiation (Gor'kov), optogenetic attenuation, and photothermal coupling equations
- Fabrication resolution-vs-throughput scaling laws (diffraction, shrinkage, aspect-ratio collapse)
- **Methodological Lens (Magnetic, Acoustic, Optical & Electrokinetic Actuation):** Compare and couple external physical fields to micro/nanoscale payloads via exact magnetic torque/step-out dynamics, Gor'kov acoustic radiation vs. Rayleigh streaming bounds, optical tweezers stiffness/corner-frequency mechanics, and dielectrophoretic scaling—choosing the field modality that best fits payload size, medium, and safety.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Capillary number (Ca) for droplet breakup
- Feature-size-to-wavelength ratio and voxel/feature aspect ratio
- Collective photothermal Delta T and acoustic streaming crossover (a / a_crit)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Exact Field-to-Force & Energy-Transfer Coupling):** Decompose actuated nanosystems sequentially from external generator (coil/laser/ transducer/electrodes) -> local field inside aqueous/turbid media -> force, torque, or heat on the payload -> resulting motion or biochemical switching state.

- **Preferred Analytical & Computational Tools:** Magnetic torque step-out & asynchronous stall formulas, Gor'kov radiation vs. Rayleigh streaming crossover a_c, Optical trap equipartition & Lorentzian corner frequency, End-to-end energy & force transduction chain, Synchronous vs. asynchronous dynamics check, Actuation-vs-viability compatibility check
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Nanosystems Engineering, Microfluidics & External Actuation -> CHECK: Ignoring Poisson loading multiplet contamination or L^-4 hydraulic pressure explosions
- IF operating in Nanosystems Engineering, Microfluidics & External Actuation -> CHECK: Overheating or photo-damaging biological payloads during optical/plasmonic actuation
- IF operating in Nanosystems Engineering, Microfluidics & External Actuation -> CHECK: Selecting a serial nanofabrication method incompatible with macroscopic volume throughput or mechanical collapse limits
- **Paradigm Guard:** External fields scale differently with payload radius (a^3 body forces vs. a^2 surface effects vs. a^1 drag); always verify whether Brownian noise or streaming overpowers the chosen modality at the target lengthscale.

- **Decomposition Guard:** Account for coupling losses at interfaces (acoustic impedance, refractive index, optical scattering, electrical double-layer screening) before assuming nominal generator specs reach the target.

- **Bias Guard (Biological Compatibility & In-Situ Readout Awareness):** Audit every fabricated device or external field for downstream biological damage (shear lysis, phototoxicity, heat denaturation, leachable photoinitiators) and flag surface fouling to Seat 4 and optical/rheological calibration to Seat 11.
 (Keep Seat 10 focused on physical device engineering, fabrication, and field coupling; delegate assay biochemistry to Seat 6 and fluorescence metrology to Seat 11.
)

## 5. Cross-Seat Handoff Triggers
- Fundamental low-Re fluid physics -> seat_02
- Surface fouling inside microchannels and elastocapillary drying collapse -> seat_04
- Benchtop biological viability and optical/mechanical readout calibration -> seat_11

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
