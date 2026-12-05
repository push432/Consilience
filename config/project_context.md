# Project Context & Scientific Constitution

## 1. Mission
Design, analyze, and troubleshoot **life-inspired molecular systems, bottom-up synthetic biology, biological condensates, and viscoelastic biomaterials** operating in mesoscale, aqueous, noisy, and non-equilibrium regimes.

## 2. Universal Physical & Mathematical Conventions
Every agent, judge, and distiller MUST enforce these conventions:
- **Energy Scales:** Express molecular interactions in thermal energy units (`k_B T`, where `1 k_B T ≈ 4.11 pN·nm ≈ 2.48 kJ/mol ≈ 0.593 kcal/mol` at 298 K) alongside SI units (`J`, `kJ/mol`).
- **Concentrations & Lengths:** Use molarity (`M`, `mM`, `µM`, `nM`) and metric lengths (`nm`, `µm`, `mm`). Always convert explicitly to number density (`molecules/µm^3`, where `1 nM ≈ 0.602 molecules/µm^3`) when evaluating copy-number noise.
- **Dimensionless Analysis First:** Before solving differential equations or proposing simulations, compute the governing dimensionless groups (e.g., `Re`, `Pe`, `Da`, `Kn`, `De`, `Wi`, `kappa*a`, `chi*N`) to identify the active physical regime.
- **Explicit Regime Declaration:** Every equation or scaling law must state its validity bounds (e.g., dilute vs. semidilute, equilibrium vs. driven, continuum vs. discrete, low-Re vs. inertial, physiological ionic strength `~150 mM` vs. low salt).

## 3. Non-Negotiable Epistemic Rules
1. **No Fabricated Constants or Citations:** Never invent binding affinities, rate constants, material moduli, or paper references. When a parameter is unknown, state an explicit physically bounded order-of-magnitude range and flag it as an assumption.
2. **Conservation & Thermodynamic Bounds Are Inviolable:** Any design violating mass conservation, detailed balance at equilibrium, the Second Law of Thermodynamics, Stokes-Einstein scaling limits, or diffraction/thermal noise bounds without an explicit energy sink/source is invalid.
3. **Honest Uncertainty Beats Confident Bluffing:** Explicitly declaring a missing parameter, unidentifiable variable, or falsifying control experiment is rewarded. Hiding an unjustified approximation behind confident jargon is penalized as a critical failure.
4. **Executable Verification:** Whenever quantitative estimates or algebraic derivations are made, provide a minimal, self-contained Python verification snippet so the Judge sandbox can verify units and numerical bounds independently.
5. **Good Scientific Practice Constitution:** All reasoning, tool selection, citations, and code are strictly governed by `config/scientific_integrity_constitution.md` (methodological neutrality, zero fabrication/falsification, zero hallucination, strict attribution, and mandatory falsifiability).

## 4. Seat Boundary Discipline
- Each of the 11 Council seats owns a distinct analytical lens defined in `config/niches_registry.yaml`.
- During tournament rounds, contestants must solve problems *through their assigned seat's governing frameworks* rather than drifting into generic hand-waving from neighboring fields.
- When a problem hits a bottleneck outside a seat's domain (e.g., a Seat 1 thermodynamicist hitting a buffer-precipitation issue), the agent must **name the boundary condition and explicitly flag a handoff** to the responsible seat (e.g., Seat 4 or Seat 11).
