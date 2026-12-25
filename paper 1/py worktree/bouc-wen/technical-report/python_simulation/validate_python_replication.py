"""Check every Article 2 Python plot signal against the frozen reference."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
REPORT = HERE.parent
HYBRID_REFERENCE = REPORT / "data" / "bouc-wen-comparison-simulink-reference.json"
HYBRID_PYTHON = REPORT / "data" / "bouc-wen-comparison.json"
CYCLIC_REFERENCE = REPORT / "data" / "bouc-wen-cyclic-protocol-simulink-reference.json"
CYCLIC_PYTHON = REPORT / "data" / "bouc-wen-cyclic-protocol.json"
OUTPUT = REPORT / "data" / "python-replication-validation.json"
TOLERANCE = 0.05


def compare(reference: np.ndarray, candidate: np.ndarray) -> dict[str, float | bool]:
    reference = np.asarray(reference, dtype=float).ravel()
    candidate = np.asarray(candidate, dtype=float).ravel()
    if reference.size != candidate.size:
        raise RuntimeError(f"Signal-length mismatch: {reference.size} versus {candidate.size}.")
    scale = max(float(np.max(np.abs(reference))), np.finfo(float).eps)
    error = candidate - reference
    rms_over_peak = float(np.sqrt(np.mean(error**2)) / scale)
    peak_error = float(abs(np.max(np.abs(candidate)) - np.max(np.abs(reference))) / scale)
    return {
        "rms_over_reference_peak": rms_over_peak,
        "peak_magnitude_relative_error": peak_error,
        "correlation": float(np.corrcoef(reference, candidate)[0, 1])
        if np.std(reference) > 0 and np.std(candidate) > 0
        else 1.0,
        "pass": bool(rms_over_peak <= TOLERANCE and peak_error <= TOLERANCE),
    }


def main() -> None:
    hybrid = json.loads(HYBRID_REFERENCE.read_text(encoding="utf-8"))
    python = json.loads(HYBRID_PYTHON.read_text(encoding="utf-8"))
    manual_reference = np.asarray(hybrid["manual_samples"], dtype=float)
    manual_python = np.asarray(python["manual_samples"], dtype=float)
    switched_reference = np.asarray(hybrid["variants"]["set_b"]["samples"], dtype=float)
    switched_python = np.asarray(python["variants"]["set_b"]["samples"], dtype=float)
    held_reference = np.asarray(hybrid["case_ii"]["samples"], dtype=float)
    held_python = np.asarray(python["case_ii"]["samples"], dtype=float)
    comparisons = {
        "manual_time": compare(manual_reference[:, 0], manual_python[:, 0]),
        "manual_displacement": compare(manual_reference[:, 1], manual_python[:, 1]),
        "manual_force": compare(manual_reference[:, 2], manual_python[:, 2]),
        "manual_stiffness": compare(manual_reference[:, 3], manual_python[:, 3]),
        "manual_ncf": compare(manual_reference[:, 4], manual_python[:, 4]),
        "switched_first_floor_displacement": compare(
            switched_reference[:, 0], switched_python[:, 0]
        ),
        "switched_restoring_force": compare(switched_reference[:, 1], switched_python[:, 1]),
        "switched_stiffness": compare(switched_reference[:, 2], switched_python[:, 2]),
        "switched_ncf": compare(switched_reference[:, 3], switched_python[:, 3]),
        "held_ncf": compare(switched_reference[:, 4], switched_python[:, 4]),
        "case_ii_time": compare(held_reference[:, 0], held_python[:, 0]),
        "case_ii_scheduled_displacement": compare(
            held_reference[:, 1], held_python[:, 1]
        ),
        "case_ii_held_displacement": compare(held_reference[:, 2], held_python[:, 2]),
    }
    reference_switch = float(hybrid["variants"]["set_b"]["calibration"]["new_switch_time_s"])
    python_switch = float(python["variants"]["set_b"]["calibration"]["new_switch_time_s"])
    switch_relative_error = abs(python_switch - reference_switch) / reference_switch

    cyclic_reference = json.loads(CYCLIC_REFERENCE.read_text(encoding="utf-8"))
    cyclic_python = json.loads(CYCLIC_PYTHON.read_text(encoding="utf-8"))
    reference_samples = np.asarray(cyclic_reference["samples"], dtype=float)
    python_samples = np.asarray(cyclic_python["samples"], dtype=float)
    cyclic = {
        name: compare(reference_samples[:, index], python_samples[:, index])
        for index, name in enumerate(cyclic_reference["columns"][:4])
    }

    passed = bool(
        all(result["pass"] for result in comparisons.values())
        and all(result["pass"] for result in cyclic.values())
        and switch_relative_error <= TOLERANCE
    )
    payload = {
        "tolerance_fraction": TOLERANCE,
        "definition": (
            "Each plotted series must have RMS error/reference peak and peak-magnitude "
            "relative error no greater than 5%; switch-time relative error uses the same gate."
        ),
        "hybrid_signals": comparisons,
        "switch_time": {
            "reference_s": reference_switch,
            "python_s": python_switch,
            "relative_error": switch_relative_error,
            "pass": switch_relative_error <= TOLERANCE,
        },
        "cyclic_signals": cyclic,
        "overall_pass": passed,
    }
    OUTPUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print("Python-only Article 2 replication (5% gate)")
    for name, result in comparisons.items():
        print(
            f"  {name:36s} RMS/peak={100*result['rms_over_reference_peak']:7.3f}% "
            f"peak={100*result['peak_magnitude_relative_error']:7.3f}% "
            f"{'PASS' if result['pass'] else 'FAIL'}"
        )
    print(
        f"  {'switch_time':36s} relative={100*switch_relative_error:7.3f}% "
        f"{'PASS' if switch_relative_error <= TOLERANCE else 'FAIL'}"
    )
    print(f"Overall: {'PASS' if passed else 'FAIL'}")
    print(f"Saved {OUTPUT}")
    if not passed:
        raise SystemExit("Python-only plot replication exceeded the 5% tolerance.")


if __name__ == "__main__":
    main()
