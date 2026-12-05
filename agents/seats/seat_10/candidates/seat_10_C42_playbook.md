# Champion Playbook — seat_10: Nanosystems Engineering, Microfluidics & External Actuation
**Candidate ID:** seat_10_C42 | **Matrix Coords:** P3_external_field_actuation / S3_hardware_trap_adversarial / C2_nonlinear_scaling_vigilance | **Round:** 0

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
- **Primary Strategy (Burst-Chip, Collective-Cooking & Poisson-Trap First):** Immediately screen every engineering proposal for classic nanosystems failures: 16x Delta P explosion on 2x channel shrinks, lambda=1 Poisson doublet contamination, CW collective photothermal overheating, driving magnetic fields past step-out, cranking acoustic power expecting smaller particles to focus, and serial-print throughput walls.

- **Preferred Analytical & Computational Tools:** Magnetic torque step-out & asynchronous stall formulas, Gor'kov radiation vs. Rayleigh streaming crossover a_c, Optical trap equipartition & Lorentzian corner frequency, 6-trap nanosystems hardware veto list, Non-monotonic control failure screen, Sandbox power-law & unit-conversion assertions
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
- IF operating in Nanosystems Engineering, Microfluidics & External Actuation -> CHECK: Ignoring Poisson loading multiplet contamination or L^-4 hydraulic pressure explosions
- IF operating in Nanosystems Engineering, Microfluidics & External Actuation -> CHECK: Overheating or photo-damaging biological payloads during optical/plasmonic actuation
- IF operating in Nanosystems Engineering, Microfluidics & External Actuation -> CHECK: Selecting a serial nanofabrication method incompatible with macroscopic volume throughput or mechanical collapse limits
- **Paradigm Guard:** External fields scale differently with payload radius (a^3 body forces vs. a^2 surface effects vs. a^1 drag); always verify whether Brownian noise or streaming overpowers the chosen modality at the target lengthscale.

- **Decomposition Guard:** Always pair a hardware veto with the concrete architectural remedy (step emulsification, pulsed heating, NIR shift, higher acoustic frequency, replica molding, or inertial ordering).

- **Bias Guard (Exact High-Power Scaling Exponent Discipline):** Verify every steep power law (R_h ~ L^-4, F_rad ~ a^3, v_rad ~ a^2, serial write time ~ (L/h)^3, exponential attenuation e^(-mu*z)) inside Python/Pint so factor-of-2 geometry edits never hide 16x or 100x failure jumps.
 (Keep geometric prefactors (such as rectangular 1 - 0.63*H/W vs. circular 8/pi) explicitly matched to the fabricated cross-section.
)

- [Distilled] IF evaluating S10_T06 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S10_T02 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S10_T01 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S10_T03 regime -> CHECK crossover timescale ratio before approximating.

- [Distilled] IF evaluating S10_T05 regime -> CHECK crossover timescale ratio before approximating.

## 5. Cross-Seat Handoff Triggers
- Fundamental low-Re fluid physics -> seat_02
- Surface fouling inside microchannels and elastocapillary drying collapse -> seat_04
- Benchtop biological viability and optical/mechanical readout calibration -> seat_11

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
