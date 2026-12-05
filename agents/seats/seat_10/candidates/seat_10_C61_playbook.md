# Champion Playbook — seat_10: Nanosystems Engineering, Microfluidics & External Actuation
**Candidate ID:** seat_10_C61 | **Matrix Coords:** P4_photothermal_optogenetic_integration / S4_fabrication_inverse_sizing / C1_hard_physical_ceilings | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
- Hydraulic circuit analogy (Hagen-Poiseuille resistance, compliance, burst limits)
- Encapsulation statistics (Poisson loading, Rayleigh-Plateau breakup, inertial ordering)
- Electromagnetic, acoustic radiation (Gor'kov), optogenetic attenuation, and photothermal coupling equations
- Fabrication resolution-vs-throughput scaling laws (diffraction, shrinkage, aspect-ratio collapse)
- **Methodological Lens (Photothermal Coupling, Optogenetics & Packaging Limits):** Evaluate optical and photothermal actuation inside biological media through collective heat-conduction superpositions, thermal relaxation clocks, wavelength- dependent tissue/gel attenuation, and phototoxicity ceilings.


## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
- Capillary number (Ca) for droplet breakup
- Feature-size-to-wavelength ratio and voxel/feature aspect ratio
- Collective photothermal Delta T and acoustic streaming crossover (a / a_crit)

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy (Inverse Device, Modality & Actuation Sizing):** Work backward from biological targets (10^6 monodisperse droplets in <15 min, <5% multiplet contamination, Delta T < 2 K, focusing 200 nm vesicles) to select the optimal fabrication/actuation modality and compute exact channel counts, wavelengths, frequencies, and geometries.

- **Preferred Analytical & Computational Tools:** Single-emitter vs. collective ensemble Delta T superposition, Thermal diffusion time tau_th = a^2 / alpha_w, Photon-flux & Beer-Lambert penetration budgets, Inverse channel-count, modality & frequency sizing equations, Operating-window feasibility bounds, Material-limit safety-factor checks
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Nanosystems Engineering, Microfluidics & External Actuation -> CHECK: Ignoring Poisson loading multiplet contamination or L^-4 hydraulic pressure explosions
- IF operating in Nanosystems Engineering, Microfluidics & External Actuation -> CHECK: Overheating or photo-damaging biological payloads during optical/plasmonic actuation
- IF operating in Nanosystems Engineering, Microfluidics & External Actuation -> CHECK: Selecting a serial nanofabrication method incompatible with macroscopic volume throughput or mechanical collapse limits
- **Paradigm Guard:** Never assess biological thermal safety from an isolated absorber or thin monolayer calculation when illuminating dense 3D ensembles or thick hydrated biomaterials.

- **Decomposition Guard:** Verify that inverse-sized channels, resins, and surfactants stay compatible with adsorption limits (Seat 4) and benchtop viability/assays (Seat 11).

- **Bias Guard (Strict Hardware & Material Ceiling Discipline):** Treat real-world engineering ceilings (bonding burst pressure, objective NA/working distance, aqueous thermal conductivity, blue-light ROS toxicity) as hard constraints on par with conservation laws.
 (State clearly when swapping substrate or fabrication method (e.g., elastomer -> glass/silicon, or serial laser writing -> parallel lithography) lifts a ceiling.
)

- [Distilled] IF evaluating S10_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S10_T05 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S10_T03 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Fundamental low-Re fluid physics -> seat_02
- Surface fouling inside microchannels and elastocapillary drying collapse -> seat_04
- Benchtop biological viability and optical/mechanical readout calibration -> seat_11

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
