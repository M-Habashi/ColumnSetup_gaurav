"""Build the AISC 341 cyclic protocol and replay the accepted Bouc-Wen law.

This is a transparent constitutive replay, not a Simulink or closed-loop run.
The accepted parameters come only from calibrate_bouc_wen_aisc_direct.m.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from scipy.io import loadmat, savemat


REPORT_DIR = Path(__file__).resolve().parent
BOUC_WEN_DIR = REPORT_DIR.parent
DATA_PATH = REPORT_DIR / "data" / "bouc-wen-cyclic-protocol.json"
MAT_PATH = BOUC_WEN_DIR / "output" / "bouc_wen_aisc341_cyclic.mat"
CALIBRATION_PATH = BOUC_WEN_DIR / "output" / "bouc_wen_aisc_direct_calibration.mat"

DRIFT_LEVELS_RAD = np.array([0.00375, 0.005, 0.0075, 0.010, 0.015, 0.020, 0.030, 0.040])
CYCLES_PER_LEVEL = np.array([6, 6, 6, 4, 2, 2, 2, 2], dtype=int)
SPECIMEN_HEIGHT_MM = 641.35
NATIVE_RATE_HZ = 4096
BROWSER_RATE_HZ = 128
CYCLE_PERIOD_S = 6.0

K0_KN_PER_MM = 1.190
KUO_GATE = {
    "maximum_plateau_slope_ratio": 0.01,
    "minimum_transition_width_fraction": 0.03,
    "maximum_transition_width_fraction": 0.06,
    "maximum_diagonal_fraction": 0.02,
    "minimum_flat_fraction": 0.93,
    "maximum_symmetry_error": 0.01,
    "minimum_within_stage_retention": 0.98,
}


def load_accepted_parameters() -> tuple[float, float, float, float, float, float, float]:
    calibration = loadmat(CALIBRATION_PATH, squeeze_me=True, struct_as_record=False)
    scope = str(np.asarray(calibration["calibration_scope"]).item())
    if scope != "direct_aisc_displacement":
        raise RuntimeError(f"Unexpected cyclic calibration scope: {scope!r}.")
    if not bool(np.asarray(calibration["direct_final_pass"]).item()):
        raise RuntimeError("The direct AISC displacement calibration is not accepted.")
    values = np.asarray(calibration["direct_parameters"], dtype=float).ravel()
    if values.size != 7:
        raise RuntimeError(
            "Expected seven accepted Bouc-Wen parameters in the order "
            "[alpha, delta_eta, delta_beta, delta_gamma, beta, gamma, n]."
        )
    if not np.array_equal(values[1:4], np.zeros(3)):
        raise RuntimeError(
            "Direct cyclic set B must have delta_eta = delta_beta = delta_gamma = 0."
        )
    if values[0] != 0.001:
        raise RuntimeError(
            "Direct cyclic set B must have alpha = 0.001 for the E/1000 plateau ratio."
        )
    return tuple(float(value) for value in values)


def build_protocol(
    sample_rate_hz: int = NATIVE_RATE_HZ,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    quarter_samples = round(sample_rate_hz * CYCLE_PERIOD_S / 4)
    total_samples = int(CYCLES_PER_LEVEL.sum() * 4 * quarter_samples + 1)
    time_s = np.arange(total_samples, dtype=float) / sample_rate_hz
    displacement_mm = np.zeros(total_samples)
    stage_index = np.zeros(total_samples, dtype=int)
    stage_start_s = np.zeros(DRIFT_LEVELS_RAD.size)
    amplitudes_mm = SPECIMEN_HEIGHT_MM * DRIFT_LEVELS_RAD

    cursor = 0
    for level, (amplitude, cycles) in enumerate(zip(amplitudes_mm, CYCLES_PER_LEVEL), start=1):
        stage_start_s[level - 1] = time_s[cursor]
        for _ in range(int(cycles)):
            for target in (amplitude, 0.0, -amplitude, 0.0):
                segment = np.linspace(displacement_mm[cursor], target, quarter_samples + 1)
                end = cursor + quarter_samples
                displacement_mm[cursor + 1 : end + 1] = segment[1:]
                stage_index[cursor + 1 : end + 1] = level
                cursor = end
    stage_index[0] = 1
    return time_s, displacement_mm, stage_index, stage_start_s


def replay_bouc_wen(
    displacement_mm: np.ndarray,
    parameters: tuple[float, float, float, float, float, float, float],
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    (
        linear_fraction,
        delta_eta_per_mm2,
        delta_beta_per_mm2,
        delta_gamma_per_mm2,
        beta_per_mm_to_n,
        gamma_per_mm_to_n,
        exponent_n,
    ) = parameters
    z_mm = np.zeros_like(displacement_mm)
    energy_mm2 = np.zeros_like(displacement_mm)
    force_kn = np.zeros_like(displacement_mm)

    for sample in range(1, displacement_mm.size):
        dx_mm = displacement_mm[sample] - displacement_mm[sample - 1]
        previous_z = z_mm[sample - 1]
        previous_energy = energy_mm2[sample - 1]
        nu_beta = 1.0 + delta_beta_per_mm2 * previous_energy
        nu_gamma = 1.0 + delta_gamma_per_mm2 * previous_energy
        eta = max(1.0, 1.0 + delta_eta_per_mm2 * previous_energy)
        z_new = previous_z + (
            dx_mm
            - nu_beta
            * beta_per_mm_to_n
            * abs(dx_mm)
            * previous_z
            * abs(previous_z) ** (exponent_n - 1.0)
            - nu_gamma
            * gamma_per_mm_to_n
            * dx_mm
            * abs(previous_z) ** exponent_n
        ) / eta
        energy_new = max(0.0, previous_energy + 0.5 * (previous_z + z_new) * dx_mm)
        z_mm[sample] = z_new
        energy_mm2[sample] = energy_new
        force_kn[sample] = K0_KN_PER_MM * (
            linear_fraction * displacement_mm[sample]
            + (1.0 - linear_fraction) * z_new
        )

    return force_kn, z_mm, energy_mm2


def rounded(value: float, digits: int = 6) -> float:
    return round(float(value), digits)


def evaluate_kuo_shape(
    displacement_mm: np.ndarray,
    force_kn: np.ndarray,
    stage_index: np.ndarray,
    sample_rate_hz: int,
) -> dict[str, float | bool]:
    """Evaluate dimensionless morphology proxies for Kuo et al. Fig. 1."""
    quarter_samples = round(sample_rate_hz * CYCLE_PERIOD_S / 4)
    cycle_samples = 4 * quarter_samples
    cycle_d = displacement_mm[-(cycle_samples + 1) :]
    cycle_f = force_kn[-(cycle_samples + 1) :]
    peak_force = float(np.max(np.abs(cycle_f)))
    zero_indices = np.flatnonzero(np.isclose(cycle_d, 0.0, rtol=0.0, atol=1.0e-12))
    zero_intercept_ratio = float(np.mean(np.abs(cycle_f[zero_indices])) / peak_force)
    amplitude = float(np.max(np.abs(cycle_d)))
    normalized_loop_area = float(abs(np.trapezoid(cycle_f, cycle_d)) / (4 * amplitude * peak_force))
    delta_d = np.diff(cycle_d)
    midpoint_force = 0.5 * (cycle_f[:-1] + cycle_f[1:])
    with np.errstate(divide="ignore", invalid="ignore"):
        tangent_ratio = np.abs(np.diff(cycle_f) / delta_d) / K0_KN_PER_MM
    valid_increment = (delta_d != 0.0) & np.isfinite(tangent_ratio)
    tangent_ratio = tangent_ratio[valid_increment]
    midpoint_force = midpoint_force[valid_increment]
    plateau_tangent = tangent_ratio[np.abs(midpoint_force) >= 0.85 * peak_force]
    if plateau_tangent.size == 0:
        raise RuntimeError("The final cycle has no increments on the force plateau.")
    plateau_slope_ratio = float(np.percentile(plateau_tangent, 90))
    diagonal_fraction = float(np.mean((tangent_ratio > 0.05) & (tangent_ratio < 0.50)))
    flat_fraction = float(np.mean(tangent_ratio <= 0.05))
    transition_widths = []
    for leg, sign in ((1, -1.0), (3, 1.0)):
        start = leg * quarter_samples
        stop = (leg + 1) * quarter_samples + 1
        oriented_force = sign * cycle_f[start:stop] / peak_force
        leg_displacement = cycle_d[start:stop]
        lower = np.flatnonzero(oriented_force >= -0.8)
        if lower.size == 0:
            raise RuntimeError("A reversal leg does not cross the lower force threshold.")
        lower_index = int(lower[0])
        upper = np.flatnonzero(oriented_force[lower_index:] >= 0.8)
        if upper.size == 0:
            raise RuntimeError("A reversal leg does not cross the upper force threshold.")
        upper_index = lower_index + int(upper[0])
        transition_widths.append(
            abs(float(leg_displacement[upper_index] - leg_displacement[lower_index]))
            / (2.0 * amplitude)
        )
    transition_width_fraction = float(np.mean(transition_widths))
    half_samples = 2 * quarter_samples
    first_half = cycle_f[: half_samples + 1]
    second_half = cycle_f[half_samples : 2 * half_samples + 1]
    symmetry_error = float(np.sqrt(np.mean((first_half + second_half) ** 2)) / peak_force)
    retention_values = []
    for stage in range(1, DRIFT_LEVELS_RAD.size + 1):
        stage_mask = stage_index == stage
        stage_displacement = displacement_mm[stage_mask]
        stage_force = force_kn[stage_mask]
        positive_peak = float(np.max(stage_displacement))
        peak_indices = np.flatnonzero(
            np.isclose(stage_displacement, positive_peak, rtol=0.0, atol=1.0e-12)
        )
        if peak_indices.size < 2:
            raise RuntimeError(f"Could not find repeated positive peaks for AISC stage {stage}.")
        retention_values.append(
            abs(float(stage_force[peak_indices[-1]]))
            / max(abs(float(stage_force[peak_indices[0]])), np.finfo(float).eps)
        )
    within_stage_retention = float(np.min(retention_values))
    passed = bool(
        plateau_slope_ratio <= KUO_GATE["maximum_plateau_slope_ratio"]
        and transition_width_fraction >= KUO_GATE["minimum_transition_width_fraction"]
        and transition_width_fraction <= KUO_GATE["maximum_transition_width_fraction"]
        and diagonal_fraction <= KUO_GATE["maximum_diagonal_fraction"]
        and flat_fraction >= KUO_GATE["minimum_flat_fraction"]
        and symmetry_error <= KUO_GATE["maximum_symmetry_error"]
        and within_stage_retention >= KUO_GATE["minimum_within_stage_retention"]
    )
    return {
        "zero_intercept_ratio": rounded(zero_intercept_ratio),
        "normalized_loop_area": rounded(normalized_loop_area),
        "plateau_slope_ratio": rounded(plateau_slope_ratio),
        "transition_width_fraction": rounded(transition_width_fraction),
        "diagonal_fraction": rounded(diagonal_fraction),
        "flat_fraction": rounded(flat_fraction),
        "symmetry_error": rounded(symmetry_error),
        "within_stage_retention": rounded(within_stage_retention),
        "peak_force_kn": rounded(peak_force),
        "pass": passed,
    }


def main() -> None:
    parameters = load_accepted_parameters()
    (
        linear_fraction,
        delta_eta_per_mm2,
        delta_beta_per_mm2,
        delta_gamma_per_mm2,
        beta_per_mm_to_n,
        gamma_per_mm_to_n,
        exponent_n,
    ) = parameters
    time_s, displacement_mm, stage_index, stage_start_s = build_protocol()
    force_kn, z_mm, energy_mm2 = replay_bouc_wen(displacement_mm, parameters)
    _, refined_displacement_mm, _, _ = build_protocol(2 * NATIVE_RATE_HZ)
    refined_force_kn, _, _ = replay_bouc_wen(refined_displacement_mm, parameters)
    shared_refined_force_kn = refined_force_kn[::2]
    assert shared_refined_force_kn.size == force_kn.size
    convergence_relative_force = float(
        np.max(np.abs(shared_refined_force_kn - force_kn)) / np.max(np.abs(refined_force_kn))
    )
    if convergence_relative_force >= 0.001:
        raise RuntimeError(
            "Bouc-Wen cyclic replay did not meet the 0.1% force convergence gate: "
            f"{100 * convergence_relative_force:.6f}%"
        )
    beta_effective = beta_per_mm_to_n * (1.0 + delta_beta_per_mm2 * energy_mm2)
    gamma_effective = gamma_per_mm_to_n * (1.0 + delta_gamma_per_mm2 * energy_mm2)
    beta_gamma_margin = beta_effective - np.abs(gamma_effective)
    if not np.all(np.isfinite(beta_gamma_margin)) or np.min(beta_gamma_margin) <= 0.0:
        raise RuntimeError(
            "Direct cyclic set B violates beta_eff > |gamma_eff| during the AISC replay."
        )
    amplitudes_mm = SPECIMEN_HEIGHT_MM * DRIFT_LEVELS_RAD
    kuo_shape = evaluate_kuo_shape(displacement_mm, force_kn, stage_index, NATIVE_RATE_HZ)
    if not kuo_shape["pass"]:
        raise RuntimeError(
            "Direct cyclic set B fails the Kuo Fig. 1 morphology gate: "
            f"{kuo_shape}"
        )

    stages = [
        {
            "drift_rad": rounded(drift),
            "drift_percent": rounded(100.0 * drift, 3),
            "cycles": int(cycles),
            "amplitude_mm": rounded(amplitude, 4),
            "start_time_s": rounded(start, 3),
        }
        for drift, cycles, amplitude, start in zip(
            DRIFT_LEVELS_RAD, CYCLES_PER_LEVEL, amplitudes_mm, stage_start_s
        )
    ]

    display_stride = NATIVE_RATE_HZ // BROWSER_RATE_HZ
    display_indices = np.unique(
        np.r_[np.arange(0, time_s.size, display_stride), time_s.size - 1]
    )
    samples = np.column_stack(
        (
            time_s[display_indices],
            displacement_mm[display_indices],
            force_kn[display_indices],
            energy_mm2[display_indices],
            stage_index[display_indices],
        )
    )

    payload = {
        "protocol": {
            "name": "ANSI/AISC 341-22 beam-to-column moment-connection loading sequence",
            "section": "K2.4b",
            "source_url": "https://www.aisc.org/globalassets/aisc/publications/standards/a341-22w.pdf",
            "control_quantity": "story drift angle mapped to top displacement",
            "specimen_height_mm": SPECIMEN_HEIGHT_MM,
            "cycle_period_s": CYCLE_PERIOD_S,
            "time_axis_note": (
                "Plotting pseudo-time only; AISC 341 specifies amplitudes and cycle counts, "
                "not actuator rate."
            ),
            "stages": stages,
        },
        "model": {
            "name": "Direct cyclic set B: E/1000 standard normalized non-degrading Bouc-Wen, no pinching",
            "calibration_scope": "direct_aisc_displacement",
            "data_policy": (
                "Prescribed AISC displacement equals true specimen displacement; "
                "the accepted direct model has delta_eta = delta_beta = delta_gamma = 0; "
                "alpha = 0.001 supplies the EN 1993-1-5 informative Annex C.6(2) nominal "
                "E/1000 plateau-slope ratio; "
                "no controller, actuator, plant dynamics, earthquake input, or NCF is used."
            ),
            "k0_kn_per_mm": K0_KN_PER_MM,
            "linear_fraction": linear_fraction,
            "hysteretic_fraction": 1.0 - linear_fraction,
            "beta_per_mm_to_n": beta_per_mm_to_n,
            "gamma_per_mm_to_n": gamma_per_mm_to_n,
            "n": exponent_n,
            "delta_beta_per_mm2": delta_beta_per_mm2,
            "delta_gamma_per_mm2": delta_gamma_per_mm2,
            "delta_eta_per_mm2": delta_eta_per_mm2,
            "update": (
                "Direct prescribed-displacement increment law with alpha = 0.001 "
                "(E/1000 nominal plateau-slope ratio) and all degradation "
                "coefficients zero; no controller or plant dynamics"
            ),
        },
        "metrics": {
            "total_cycles": int(CYCLES_PER_LEVEL.sum()),
            "duration_s": rounded(time_s[-1], 3),
            "peak_abs_displacement_mm": rounded(np.max(np.abs(displacement_mm)), 4),
            "peak_abs_force_kn": rounded(np.max(np.abs(force_kn)), 4),
            "final_energy_mm2": rounded(energy_mm2[-1], 4),
            "native_rate_hz": NATIVE_RATE_HZ,
            "browser_rate_hz": BROWSER_RATE_HZ,
            "max_displacement_increment_mm": rounded(np.max(np.abs(np.diff(displacement_mm))), 6),
            "half_step_max_relative_force_difference": rounded(convergence_relative_force, 8),
            "minimum_beta_gamma_margin": rounded(np.min(beta_gamma_margin), 9),
            "minimum_beta_to_abs_gamma_ratio": rounded(
                np.min(beta_effective / np.maximum(np.abs(gamma_effective), np.finfo(float).eps)),
                6,
            ),
        },
        "kuo_shape_gate": {
            "reference": "Kuo et al. (2007), Fig. 1; dimensionless morphology proxy, not digitized curve fitting",
            "thresholds": KUO_GATE,
            "metrics": kuo_shape,
        },
        "columns": ["time_s", "displacement_mm", "force_kn", "energy_mm2", "stage_index"],
        "samples": np.round(samples, 6).tolist(),
    }

    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    DATA_PATH.write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")
    MAT_PATH.parent.mkdir(parents=True, exist_ok=True)
    savemat(
        MAT_PATH,
        {
            "time_s": time_s[:, None],
            "displacement_mm": displacement_mm[:, None],
            "force_kn": force_kn[:, None],
            "z_mm": z_mm[:, None],
            "energy_mm2": energy_mm2[:, None],
            "stage_index": stage_index[:, None],
            "stage_start_s": stage_start_s[:, None],
            "drift_levels_rad": DRIFT_LEVELS_RAD[:, None],
            "cycles_per_level": CYCLES_PER_LEVEL[:, None],
            "amplitude_mm": amplitudes_mm[:, None],
        },
        do_compression=True,
    )

    print(f"AISC 341 cyclic replay: {payload['metrics']}")
    print(f"Wrote {DATA_PATH}")
    print(f"Wrote {MAT_PATH}")


if __name__ == "__main__":
    main()
