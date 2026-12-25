"""Scale a 1 kN elastic portal-frame analysis to first section yield.

The physical substructure is represented by two pinned-base S3x5.7 columns
and one rigidly connected welded I-beam.  A 1 kN horizontal force is applied
at the top-right node.  Linear frame-element moments and displacement are then
scaled until the first member-end moment reaches My = Fy*Sx.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np


MM_PER_IN = 25.4
HEIGHT_MM = 641.35
SPAN_MM = 762.0
E_MPA = 200_000.0
FY_MPA = 345.0  # ASTM A572 Grade 50 nominal yield stress
REFERENCE_FORCE_N = 1_000.0

# Custom welded beam: one 50 x 6 mm web plate and two 38 x 6 mm flange plates.
WEB_DEPTH_MM = 50.0
WEB_THICKNESS_MM = 6.0
FLANGE_WIDTH_MM = 38.0
FLANGE_THICKNESS_MM = 6.0

# AISC table values for S3x5.7, strong-axis bending.
COLUMN_AREA_IN2 = 1.67
COLUMN_IX_IN4 = 2.50
COLUMN_SX_IN3 = 1.67


def welded_i_section_properties() -> dict[str, float]:
    flange_area = FLANGE_WIDTH_MM * FLANGE_THICKNESS_MM
    web_area = WEB_DEPTH_MM * WEB_THICKNESS_MM
    overall_depth = WEB_DEPTH_MM + 2.0 * FLANGE_THICKNESS_MM
    flange_offset = WEB_DEPTH_MM / 2.0 + FLANGE_THICKNESS_MM / 2.0
    inertia = (
        WEB_THICKNESS_MM * WEB_DEPTH_MM**3 / 12.0
        + 2.0
        * (
            FLANGE_WIDTH_MM * FLANGE_THICKNESS_MM**3 / 12.0
            + flange_area * flange_offset**2
        )
    )
    return {
        "area_mm2": web_area + 2.0 * flange_area,
        "overall_depth_mm": overall_depth,
        "inertia_mm4": inertia,
        "elastic_section_modulus_mm3": inertia / (overall_depth / 2.0),
    }


def local_frame_stiffness(area_mm2: float, inertia_mm4: float, length_mm: float) -> np.ndarray:
    axial = E_MPA * area_mm2 / length_mm
    bending_12 = 12.0 * E_MPA * inertia_mm4 / length_mm**3
    bending_6 = 6.0 * E_MPA * inertia_mm4 / length_mm**2
    bending_4 = 4.0 * E_MPA * inertia_mm4 / length_mm
    bending_2 = 2.0 * E_MPA * inertia_mm4 / length_mm
    return np.array(
        [
            [axial, 0.0, 0.0, -axial, 0.0, 0.0],
            [0.0, bending_12, bending_6, 0.0, -bending_12, bending_6],
            [0.0, bending_6, bending_4, 0.0, -bending_6, bending_2],
            [-axial, 0.0, 0.0, axial, 0.0, 0.0],
            [0.0, -bending_12, -bending_6, 0.0, bending_12, -bending_6],
            [0.0, bending_6, bending_2, 0.0, -bending_6, bending_4],
        ],
        dtype=float,
    )


def unit_load_analysis(beam: dict[str, float], column: dict[str, float]) -> dict:
    nodes = np.array(
        [[0.0, 0.0], [SPAN_MM, 0.0], [0.0, HEIGHT_MM], [SPAN_MM, HEIGHT_MM]],
        dtype=float,
    )
    elements = [
        ("C1", "column", 0, 2, column),
        ("C2", "column", 1, 3, column),
        ("B1", "beam", 2, 3, beam),
    ]
    stiffness = np.zeros((12, 12), dtype=float)
    assembled_elements = []

    for name, member_type, node_i, node_j, section in elements:
        delta_x, delta_y = nodes[node_j] - nodes[node_i]
        length = float(np.hypot(delta_x, delta_y))
        cosine = delta_x / length
        sine = delta_y / length
        transform = np.array(
            [
                [cosine, sine, 0.0, 0.0, 0.0, 0.0],
                [-sine, cosine, 0.0, 0.0, 0.0, 0.0],
                [0.0, 0.0, 1.0, 0.0, 0.0, 0.0],
                [0.0, 0.0, 0.0, cosine, sine, 0.0],
                [0.0, 0.0, 0.0, -sine, cosine, 0.0],
                [0.0, 0.0, 0.0, 0.0, 0.0, 1.0],
            ],
            dtype=float,
        )
        local = local_frame_stiffness(
            section["area_mm2"], section["inertia_mm4"], length
        )
        dofs = np.array(
            [
                3 * node_i,
                3 * node_i + 1,
                3 * node_i + 2,
                3 * node_j,
                3 * node_j + 1,
                3 * node_j + 2,
            ]
        )
        stiffness[np.ix_(dofs, dofs)] += transform.T @ local @ transform
        assembled_elements.append((name, member_type, dofs, transform, local))

    load = np.zeros(12, dtype=float)
    load[9] = REFERENCE_FORCE_N  # horizontal force at the top-right node
    restrained = {0, 1, 3, 4}  # pinned bases: translations fixed, rotations free
    free = [dof for dof in range(12) if dof not in restrained]
    displacement = np.zeros(12, dtype=float)
    displacement[free] = np.linalg.solve(
        stiffness[np.ix_(free, free)], load[free]
    )

    moments = []
    for name, member_type, dofs, transform, local in assembled_elements:
        local_force = local @ (transform @ displacement[dofs])
        moments.append(
            {
                "element": name,
                "member_type": member_type,
                "end_i_moment_knm": float(local_force[2] / 1.0e6),
                "end_j_moment_knm": float(local_force[5] / 1.0e6),
                "maximum_absolute_moment_knm": float(
                    max(abs(local_force[2]), abs(local_force[5])) / 1.0e6
                ),
            }
        )

    reactions = stiffness @ displacement - load
    assert abs(reactions[0] + reactions[3] + REFERENCE_FORCE_N) < 1.0e-6
    return {
        "force_kn": REFERENCE_FORCE_N / 1_000.0,
        "load_node": "top-right",
        "load_direction": "+x",
        "load_point_displacement_mm": float(displacement[9]),
        "top_left_displacement_mm": float(displacement[6]),
        "element_end_moments": moments,
    }


def main() -> None:
    beam = welded_i_section_properties()
    column = {
        "area_mm2": COLUMN_AREA_IN2 * MM_PER_IN**2,
        "inertia_mm4": COLUMN_IX_IN4 * MM_PER_IN**4,
        "elastic_section_modulus_mm3": COLUMN_SX_IN3 * MM_PER_IN**3,
    }
    beam["yield_moment_knm"] = (
        FY_MPA * beam["elastic_section_modulus_mm3"] / 1.0e6
    )
    column["yield_moment_knm"] = (
        FY_MPA * column["elastic_section_modulus_mm3"] / 1.0e6
    )

    reference = unit_load_analysis(beam, column)
    candidates = []
    for result in reference["element_end_moments"]:
        section = beam if result["member_type"] == "beam" else column
        scale = section["yield_moment_knm"] / result["maximum_absolute_moment_knm"]
        candidates.append(
            {
                "element": result["element"],
                "member_type": result["member_type"],
                "scale_to_first_yield": scale,
                "yield_force_kn": scale * reference["force_kn"],
            }
        )

    governing = min(candidates, key=lambda candidate: candidate["yield_force_kn"])
    yield_force_kn = governing["yield_force_kn"]
    yield_displacement_mm = (
        reference["load_point_displacement_mm"]
        * yield_force_kn
        / reference["force_kn"]
    )

    payload = {
        "system": "two-column physical substructure",
        "method": "linear 1 kN FE reference analysis scaled to My = Fy*Sx",
        "geometry": {
            "span_mm": SPAN_MM,
            "height_mm": HEIGHT_MM,
            "members": 3,
            "base_condition": "two pinned bases",
            "top_joints": "rigid",
        },
        "material": {
            "steel": "ASTM A572 Grade 50",
            "elastic_modulus_mpa": E_MPA,
            "nominal_yield_stress_mpa": FY_MPA,
        },
        "beam": {
            "description": "custom welded I-section",
            "web_plate_mm": [WEB_DEPTH_MM, WEB_THICKNESS_MM],
            "flange_plate_mm": [FLANGE_WIDTH_MM, FLANGE_THICKNESS_MM],
            **beam,
        },
        "column": {
            "designation": "S3x5.7",
            "bending_axis": "strong axis",
            "area_in2": COLUMN_AREA_IN2,
            "inertia_in4": COLUMN_IX_IN4,
            "elastic_section_modulus_in3": COLUMN_SX_IN3,
            **column,
        },
        "reference_analysis": reference,
        "yield_scaling": {
            "equations": [
                "My = Fy*Sx",
                "F_yield = F_ref*(My/M_ref)",
                "d_yield = d_ref*(F_yield/F_ref)",
            ],
            "member_candidates": candidates,
            "governing_element": governing["element"],
            "governing_member": governing["member_type"],
            "yield_force_kn": yield_force_kn,
            "yield_displacement_mm": yield_displacement_mm,
        },
        "scope": {
            "includes": "linear elastic unit-load response and nominal first-fiber section yield",
            "excludes": [
                "connection slip",
                "weld fracture",
                "local buckling",
                "residual stress",
                "material overstrength",
                "second-order effects",
            ],
        },
        "sources": {
            "geometry_and_material": "Condori Uribe et al. (2023), Section 3.3 and Figure 7",
            "column_section_properties": "AISC Shapes Database, S3x5.7",
        },
    }

    output = Path(__file__).with_name("data") / "frame-yield-capacity.json"
    output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {output}")
    print(
        f"1 kN: Mmax = {max(item['maximum_absolute_moment_knm'] for item in reference['element_end_moments']):.6f} kN-m; "
        f"d = {reference['load_point_displacement_mm']:.6f} mm"
    )
    print(
        f"First yield: F = {yield_force_kn:.3f} kN; "
        f"d_y = {yield_displacement_mm:.3f} mm; "
        f"governing element = {governing['element']}"
    )


if __name__ == "__main__":
    main()
