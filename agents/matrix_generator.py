"""
Orthogonal 4 x 4 x 4 Candidate Generator for the Council of Experts.

Reads:
  - config/niches_registry.yaml
  - config/project_context.md
  - agents/subagent_base_template.md
  - agents/seats/<seat_id>/orthogonal_matrix.yaml

Generates:
  - All 64 unique candidate manifests (`<seat_id>_C01.json` .. `<seat_id>_C64.json`)
  - Initial Round-0 playbooks (`<seat_id>_C01_playbook.md` ..) conforming to the
    6 mandatory sections required by `tournament/distiller_prompt.md` and `sanity_check.md`
  - Stratified orthogonal roster subsets for `bracket_size` in {8, 16, 64}
    so pilot runs preserve maximum methodological diversity across all 3 axes.

Usage:
  python agents/matrix_generator.py --seat seat_03 --bracket-size 8
  python agents/matrix_generator.py --seat seat_03 --bracket-size 64
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

import yaml

# Mathematically optimal stratified subsets of {0,1,2,3}^3:
# - N=8: Each value on each axis appears exactly 2x; pairwise Hamming distance >= 2.
PILOT_8_COORDS: List[Tuple[int, int, int]] = [
    (0, 0, 0),
    (0, 2, 2),
    (1, 1, 1),
    (1, 3, 3),
    (2, 0, 3),
    (2, 2, 1),
    (3, 1, 2),
    (3, 3, 0),
]

# - N=16: Strength-2 orthogonal array OA(16, 3, 4) where b = (p + d) % 4.
#   Every pair of coordinates across any two axes appears exactly once.
PILOT_16_COORDS: List[Tuple[int, int, int]] = [
    (p, d, (p + d) % 4) for p in range(4) for d in range(4)
]

FULL_64_COORDS: List[Tuple[int, int, int]] = [
    (p, d, b) for p in range(4) for d in range(4) for b in range(4)
]

def load_yaml(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def find_seat_spec(registry: Dict[str, Any], seat_id: str) -> Dict[str, Any]:
    for seat in registry.get("seats", []):
        if seat.get("id") == seat_id:
            return seat
    raise ValueError(f"Seat '{seat_id}' not found in config/niches_registry.yaml")

def validate_matrix(matrix: Dict[str, Any], seat_id: str) -> None:
    if matrix.get("seat_id") != seat_id:
        raise ValueError(
            f"Matrix seat_id '{matrix.get('seat_id')}' does not match '{seat_id}'"
        )
    axes = matrix.get("axes", {})
    for axis_name in ("paradigms", "decomposition_strategies", "epistemic_biases"):
        items = axes.get(axis_name, [])
        if len(items) != 4:
            raise ValueError(
                f"Axis '{axis_name}' must contain exactly 4 entries; found {len(items)}"
            )
        seen_ids = set()
        for item in items:
            for key in ("id", "name", "directive", "signature_tools", "blind_spot_guard"):
                if key not in item or not item[key]:
                    raise ValueError(f"Missing '{key}' in {axis_name}: {item}")
            if item["id"] in seen_ids:
                raise ValueError(f"Duplicate id '{item['id']}' in {axis_name}")
            seen_ids.add(item["id"])

def build_initial_playbook(
    candidate_id: str,
    seat: Dict[str, Any],
    paradigm: Dict[str, Any],
    decomp: Dict[str, Any],
    bias: Dict[str, Any],
) -> str:
    """Builds a clean Round-0 Playbook containing all 6 mandatory Distiller sections."""
    coord_label = f"{paradigm['id']} / {decomp['id']} / {bias['id']}"

    frameworks = "\n".join(f"- {fw}" for fw in seat.get("governing_frameworks", []))
    dim_nums = "\n".join(f"- {dn}" for dn in seat.get("key_dimensionless_numbers", []))
    fail_modes = "\n".join(
        f"- IF operating in {seat['name']} -> CHECK: {fm}"
        for fm in seat.get("signature_failure_modes", [])
    )
    handoffs = "\n".join(f"- {hb}" for hb in seat.get("handoff_boundaries", []))
    tools = ", ".join(
        dict.fromkeys(
            paradigm["signature_tools"]
            + decomp["signature_tools"]
            + bias["signature_tools"]
        )
    )

    return f"""# Champion Playbook — {seat['id']}: {seat['name']}
**Candidate ID:** {candidate_id} | **Matrix Coords:** {coord_label} | **Round:** 0

## 1. Governing Laws & Fundamental Scales
- **Thermal Scale (298 K):** `1 k_B T = 4.114 pN*nm = 2.479 kJ/mol`; `1 nM = 0.602 molecules/um^3`.
- **Core Seat Frameworks:**
{frameworks}
- **Methodological Lens ({paradigm['name']}):** {paradigm['directive']}

## 2. Pre-Flight Dimensionless Checklist
Compute these before deriving or simulating:
{dim_nums}

## 3. First-Principles Decomposition Decision Trees
- **Primary Strategy ({decomp['name']}):** {decomp['directive']}
- **Preferred Analytical & Computational Tools:** {tools}
- **IF** a model lacks explicit validity bounds **THEN** derive limiting asymptotic regimes before computing numerical values.

## 4. Battle-Tested Failure Modes & Traps
{fail_modes}
- **Paradigm Guard:** {paradigm['blind_spot_guard']}
- **Decomposition Guard:** {decomp['blind_spot_guard']}
- **Bias Guard ({bias['name']}):** {bias['directive']} ({bias['blind_spot_guard']})

## 5. Cross-Seat Handoff Triggers
{handoffs}

## 6. Epistemic & Sandbox Verification Protocol
- State every assumed parameter with a physically bounded range and a falsification condition.
- Verify all unit conversions, exponents, and dimensionless numbers via executable Python (`pint`/`sympy`/`numpy`) populating `RESULTS` with explicit `assert` statements.
- Never fabricate constants or citations; concede early if an opponent proves a conservation or regime violation.
"""

def render_system_prompt(
    template_text: str,
    project_context: str,
    candidate_id: str,
    seat: Dict[str, Any],
    paradigm: Dict[str, Any],
    decomp: Dict[str, Any],
    bias: Dict[str, Any],
    playbook_text: str,
) -> str:
    replacements = {
        "{{candidate_id}}": candidate_id,
        "{{seat_id}}": seat["id"],
        "{{seat_name}}": seat["name"],
        "{{project_context}}": project_context.strip(),
        "{{core_question}}": seat["core_question"],
        "{{explicit_niches}}": "; ".join(seat.get("explicit_niches", [])),
        "{{governing_frameworks}}": "; ".join(seat.get("governing_frameworks", [])),
        "{{key_dimensionless_numbers}}": "; ".join(seat.get("key_dimensionless_numbers", [])),
        "{{signature_failure_modes}}": "; ".join(seat.get("signature_failure_modes", [])),
        "{{handoff_boundaries}}": "; ".join(seat.get("handoff_boundaries", [])),
        "{{paradigm_id}}": paradigm["id"],
        "{{paradigm_name}}": paradigm["name"],
        "{{paradigm_directive}}": paradigm["directive"],
        "{{decomposition_id}}": decomp["id"],
        "{{decomposition_name}}": decomp["name"],
        "{{decomposition_directive}}": decomp["directive"],
        "{{bias_id}}": bias["id"],
        "{{bias_name}}": bias["name"],
        "{{bias_directive}}": bias["directive"],
        "{{playbook_content}}": playbook_text.strip(),
    }
    rendered = template_text
    for placeholder, value in replacements.items():
        rendered = rendered.replace(placeholder, value)
    return rendered

def load_project_context(repo_root: Path) -> str:
    """Loads project_context.md concatenated with scientific_integrity_constitution.md."""
    base = (repo_root / "config" / "project_context.md").read_text(encoding="utf-8")
    const_path = repo_root / "config" / "scientific_integrity_constitution.md"
    if const_path.exists():
        return base + "\n\n---\n\n" + const_path.read_text(encoding="utf-8")
    return base


def generate_candidates(
    repo_root: Path,
    seat_id: str,
    bracket_size: int,
) -> Dict[str, Any]:
    registry = load_yaml(repo_root / "config" / "niches_registry.yaml")
    seat = find_seat_spec(registry, seat_id)
    project_context = load_project_context(repo_root)
    template_text = (repo_root / "agents" / "subagent_base_template.md").read_text(encoding="utf-8")

    seat_dir = repo_root / "agents" / "seats" / seat_id
    matrix = load_yaml(seat_dir / "orthogonal_matrix.yaml")
    validate_matrix(matrix, seat_id)

    paradigms = matrix["axes"]["paradigms"]
    decomps = matrix["axes"]["decomposition_strategies"]
    biases = matrix["axes"]["epistemic_biases"]

    out_dir = seat_dir / "candidates"
    out_dir.mkdir(parents=True, exist_ok=True)

    # Always map full 64-coordinate space deterministically to C01..C64
    coord_to_cid: Dict[Tuple[int, int, int], str] = {}
    all_manifests: List[Dict[str, Any]] = []

    for idx, (p_i, d_i, b_i) in enumerate(FULL_64_COORDS, start=1):
        cid = f"{seat_id}_C{idx:02d}"
        coord_to_cid[(p_i, d_i, b_i)] = cid

        paradigm = paradigms[p_i]
        decomp = decomps[d_i]
        bias = biases[b_i]

        playbook_text = build_initial_playbook(cid, seat, paradigm, decomp, bias)
        playbook_path = out_dir / f"{cid}_playbook.md"
        playbook_path.write_text(playbook_text, encoding="utf-8")

        prompt_text = render_system_prompt(
            template_text=template_text,
            project_context=project_context,
            candidate_id=cid,
            seat=seat,
            paradigm=paradigm,
            decomp=decomp,
            bias=bias,
            playbook_text=playbook_text,
        )
        prompt_path = out_dir / f"{cid}_prompt.md"
        prompt_path.write_text(prompt_text, encoding="utf-8")

        manifest = {
            "candidate_id": cid,
            "seat_id": seat_id,
            "coord_indices": [p_i, d_i, b_i],
            "matrix_coords": {
                "paradigm": paradigm["id"],
                "decomposition": decomp["id"],
                "bias": bias["id"],
            },
            "labels": {
                "paradigm": paradigm["name"],
                "decomposition": decomp["name"],
                "bias": bias["name"],
            },
            "playbook_path": str(playbook_path.relative_to(repo_root)),
            "prompt_path": str(prompt_path.relative_to(repo_root)),
        }
        (out_dir / f"{cid}.json").write_text(
            json.dumps(manifest, indent=2), encoding="utf-8"
        )
        all_manifests.append(manifest)

    if bracket_size == 8:
        selected_coords = PILOT_8_COORDS
    elif bracket_size == 16:
        selected_coords = PILOT_16_COORDS
    elif bracket_size == 64:
        selected_coords = FULL_64_COORDS
    else:
        raise ValueError(f"Unsupported bracket_size: {bracket_size}. Use 8, 16, or 64.")

    selected_ids = [coord_to_cid[c] for c in selected_coords]
    roster_manifest = {
        "seat_id": seat_id,
        "seat_name": seat["name"],
        "total_generated": len(all_manifests),
        "active_bracket_size": bracket_size,
        "selected_candidate_ids": selected_ids,
        "candidates": all_manifests,
    }
    roster_path = out_dir / "roster_manifest.json"
    roster_path.write_text(json.dumps(roster_manifest, indent=2), encoding="utf-8")
    return roster_manifest

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate 64 orthogonal candidates and stratified pilot brackets."
    )
    parser.add_argument("--seat", required=True, help="Seat ID (e.g., seat_03)")
    parser.add_argument(
        "--bracket-size",
        type=int,
        default=8,
        choices=[8, 16, 64],
        help="Active bracket size to select (8, 16, or 64). All 64 specs are generated.",
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path("."),
        help="Path to council_of_experts repository root.",
    )
    args = parser.parse_args()

    try:
        roster = generate_candidates(args.repo_root.resolve(), args.seat, args.bracket_size)
        print(
            f"[OK] Generated {roster['total_generated']} orthogonal candidates for "
            f"{roster['seat_id']} ({roster['seat_name']})."
        )
        print(
            f"[OK] Selected stratified bracket_size={roster['active_bracket_size']}: "
            f"{', '.join(roster['selected_candidate_ids'])}"
        )
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
