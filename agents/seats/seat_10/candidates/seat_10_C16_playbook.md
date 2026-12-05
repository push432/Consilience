# Champion Playbook — seat_10: Nanosystems Engineering, Microfluidics & External Actuation
**Candidate ID:** seat_10_C16 | **Matrix Coords:** P1_microfluidic_circuits_encapsulation / S4_fabrication_inverse_sizing / C4_bio_interface_and_metrology_link | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Hydraulic circuit analogy (Hagen-Poiseuille resistance, compliance, burst limits)
- Encapsulation statistics (Poisson loading, Rayleigh-Plateau breakup, inertial ordering)
- Electromagnetic, acoustic radiation (Gor'kov), optogenetic attenuation, and photothermal coupling equations
- Fabrication resolution-vs-throughput scaling laws (diffraction, shrinkage, aspect-ratio collapse)
- **Methodological Lens (Microfluidic Circuits, Droplet Breakup & Encapsulation):** Engineer microscale reactors, GUV/droplet generators, and perfusion chips using hydraulic resistance networks (Hagen-Poiseuille), Capillary-number breakup maps (squeezing/dripping/jetting), substrate pressure limits, and exact Poisson encapsulation statistics.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Capillary number (Ca) for droplet breakup
- Feature-size-to-wavelength ratio and voxel/feature aspect ratio
- Collective photothermal Delta T and acoustic streaming crossover (a / a_crit)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Inverse Device, Modality & Actuation Sizing):** Work backward from biological targets (10^6 monodisperse droplets in <15 min, <5% multiplet contamination, Delta T < 2 K, focusing 200 nm vesicles) to select the optimal fabrication/actuation modality and compute exact channel counts, wavelengths, frequencies, and geometries.

- **Preferred Analytical & Computational Tools:** Rectangular hydraulic resistance & Delta P circuit sizing, Ca / Q_c / Q_d dripping-vs-jetting regime maps, Poisson occupancy & multiplet contamination equations, Inverse channel-count, modality & frequency sizing equations, Operating-window feasibility bounds, Actuation-vs-viability compatibility check
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Nanosystems Engineering, Microfluidics & External Actuation -> CHECK: Ignoring Poisson loading multiplet contamination or L^-4 hydraulic pressure explosions
- IF operating in Nanosystems Engineering, Microfluidics & External Actuation -> CHECK: Overheating or photo-damaging biological payloads during optical/plasmonic actuation
- IF operating in Nanosystems Engineering, Microfluidics & External Actuation -> CHECK: Selecting a serial nanofabrication method incompatible with macroscopic volume throughput or mechanical collapse limits
- **Paradigm Guard:** Ideal rigid-wall Poiseuille models miss elastomeric channel bulging at high pressure and surfactant-depletion dynamics during fast droplet pinch-off.

- **Decomposition Guard:** Verify that inverse-sized channels, resins, and surfactants stay compatible with adsorption limits (Seat 4) and benchtop viability/assays (Seat 11).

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
