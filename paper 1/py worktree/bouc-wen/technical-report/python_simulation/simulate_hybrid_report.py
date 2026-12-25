"""Generate the Article 2 hybrid plots using Python only.

The runtime inputs are the El Centro record and committed surrogate
coefficients.  No Simulink model or Simulink result file is read here.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from scipy.io import loadmat
from scipy.signal import resample_poly
from scipy.sparse import csr_matrix


HERE = Path(__file__).resolve().parent
REPORT = HERE.parent
ROOT = HERE.parents[2]
COEFFICIENTS = HERE / "python_hybrid_surrogate.npz"
EARTHQUAKE_FILE = ROOT / "ElCentroAccelNoScaling.mat"
OUTPUT_JSON = REPORT / "data" / "bouc-wen-comparison.json"
OUTPUT_ARRAYS = HERE / "python_hybrid_simulation.npz"

DISPLAY_RATE_HZ = 1024
BLEND_RATE_PER_S = 20.0
BLEND_CENTER_OFFSET = 5.0 / BLEND_RATE_PER_S


def load_sparse(data: np.lib.npyio.NpzFile, prefix: str) -> csr_matrix:
    shape = tuple(int(value) for value in data[f"{prefix}_shape"])
    return csr_matrix(
        (
            data[f"{prefix}_data"],
            data[f"{prefix}_indices"],
            data[f"{prefix}_indptr"],
        ),
        shape=shape,
    )


def earthquake_native(rate_hz: int) -> tuple[np.ndarray, np.ndarray]:
    record = np.asarray(loadmat(EARTHQUAKE_FILE, squeeze_me=True)["ElCentroAccel"], dtype=float)
    duration_s = float(record[0, -1])
    time_s = np.arange(round(duration_s * rate_hz) + 1, dtype=float) / rate_hz
    acceleration = 0.4 * np.interp(time_s, record[0], record[1])
    return time_s, acceleration


def run_reservoir(
    matrix: csr_matrix,
    input_matrix: np.ndarray,
    readout: np.ndarray,
    scales: np.ndarray,
    inputs: np.ndarray,
    leak_rate: float,
) -> np.ndarray:
    state = np.zeros(matrix.shape[0], dtype=float)
    outputs = np.empty((inputs.shape[0], scales.size), dtype=float)
    for index, input_row in enumerate(inputs):
        candidate = np.tanh(matrix @ state + input_matrix @ np.r_[1.0, input_row])
        state = (1.0 - leak_rate) * state + leak_rate * candidate
        outputs[index] = np.r_[1.0, input_row, state] @ readout * scales
    return outputs


def interpolate_columns(
    source_time: np.ndarray,
    values: np.ndarray,
    target_time: np.ndarray,
) -> np.ndarray:
    return np.column_stack(
        [np.interp(target_time, source_time, values[:, column]) for column in range(values.shape[1])]
    )


def bouc_wen_force(
    displacement_mm: np.ndarray,
    k0_kN_per_mm: float,
    alpha: float,
    beta: float,
    gamma: float,
    exponent: float,
) -> np.ndarray:
    force_kN = np.empty_like(displacement_mm)
    state_mm = 0.0
    previous_displacement_mm = 0.0
    for index, displacement in enumerate(displacement_mm):
        increment = displacement - previous_displacement_mm
        state_mm += (
            increment
            - beta * abs(increment) * state_mm * abs(state_mm) ** (exponent - 1.0)
            - gamma * increment * abs(state_mm) ** exponent
        )
        force_kN[index] = k0_kN_per_mm * (
            alpha * displacement + (1.0 - alpha) * state_mm
        )
        previous_displacement_mm = displacement
    return force_kN


def first_downward_crossing(time_s: np.ndarray, values: np.ndarray, threshold: float) -> float:
    indices = np.flatnonzero(
        (time_s[1:] >= 5.0)
        & (values[:-1] > threshold)
        & (values[1:] <= threshold)
    )
    if not indices.size:
        raise RuntimeError("The Python held-A NCF history never crossed the switching threshold.")
    return float(time_s[indices[0] + 1])


def controller_blend(time_s: np.ndarray, switch_time_s: float) -> np.ndarray:
    argument = np.clip(
        -BLEND_RATE_PER_S * (time_s - (switch_time_s + BLEND_CENTER_OFFSET)),
        -700.0,
        700.0,
    )
    blend = 1.0 - 1.0 / (1.0 + np.exp(argument))
    blend[time_s < switch_time_s] = 1.0
    return blend


def clamp_outputs(values: np.ndarray, minimum: np.ndarray, maximum: np.ndarray) -> np.ndarray:
    return np.minimum(np.maximum(values, minimum), maximum)


def main() -> None:
    coefficients = np.load(COEFFICIENTS, allow_pickle=False)
    native_rate_hz = int(coefficients["native_rate_hz"])
    surrogate_rate_hz = int(coefficients["surrogate_rate_hz"])
    leak_rate = float(coefficients["leak_rate"])
    washout_samples = int(coefficients["washout_samples"])
    acceleration_mean = float(coefficients["acceleration_mean"])
    acceleration_std = float(coefficients["acceleration_std"])

    native_time_s, native_acceleration = earthquake_native(native_rate_hz)
    surrogate_acceleration = resample_poly(
        native_acceleration,
        1,
        native_rate_hz // surrogate_rate_hz,
    )
    surrogate_time_s = np.arange(surrogate_acceleration.size, dtype=float) / surrogate_rate_hz
    normalized_acceleration = (surrogate_acceleration - acceleration_mean) / acceleration_std

    base_outputs = run_reservoir(
        load_sparse(coefficients, "base_reservoir"),
        coefficients["base_input_matrix"],
        coefficients["base_readout"],
        coefficients["base_scales"],
        normalized_acceleration[:, None],
        leak_rate,
    )
    base_outputs = clamp_outputs(
        base_outputs,
        coefficients["base_minimum"],
        coefficients["base_maximum"],
    )
    base_outputs[:washout_samples] = coefficients["base_initial"]

    ncf_threshold = float(coefficients["ncf_threshold"])
    switch_time_s = first_downward_crossing(
        surrogate_time_s,
        base_outputs[:, 7],
        ncf_threshold,
    )
    blend_surrogate = controller_blend(surrogate_time_s, switch_time_s)
    switched_inputs = np.column_stack([normalized_acceleration, blend_surrogate])
    switched_outputs = run_reservoir(
        load_sparse(coefficients, "switched_reservoir"),
        coefficients["switched_input_matrix"],
        coefficients["switched_readout"],
        coefficients["switched_scales"],
        switched_inputs,
        leak_rate,
    )
    switched_outputs = clamp_outputs(
        switched_outputs,
        coefficients["switched_minimum"],
        coefficients["switched_maximum"],
    )
    switched_outputs[:washout_samples] = coefficients["switched_initial"]

    base_native = interpolate_columns(surrogate_time_s, base_outputs, native_time_s)
    switched_native = interpolate_columns(surrogate_time_s, switched_outputs, native_time_s)
    blend_native = np.interp(native_time_s, surrogate_time_s, blend_surrogate)

    # The archived reference stiffness is an analytical two-stage schedule,
    # so evaluate it directly instead of asking the surrogate to approximate it.
    base_native[:, 2] = 1.190 * (
        1.0
        - 0.25 / (1.0 + np.exp(-2.0 * (native_time_s - 8.0)))
        - 0.25 / (1.0 + np.exp(-(native_time_s - 16.0)))
    )

    k0 = float(coefficients["k0_kN_per_mm"])
    alpha = float(coefficients["alpha_bw"])
    beta = float(coefficients["beta_bw"])
    gamma = float(coefficients["gamma_bw"])
    exponent = float(coefficients["n_bw"])
    held_force_kN = bouc_wen_force(base_native[:, 5], k0, alpha, beta, gamma, exponent)
    switched_force_kN = bouc_wen_force(
        switched_native[:, 1],
        k0,
        alpha,
        beta,
        gamma,
        exponent,
    )

    display_stride = native_rate_hz // DISPLAY_RATE_HZ
    display_indices = np.unique(
        np.r_[np.arange(0, native_time_s.size, display_stride), native_time_s.size - 1]
    )
    time_s = native_time_s[display_indices]
    base = base_native[display_indices]
    switched = switched_native[display_indices]
    held_force = held_force_kN[display_indices]
    switched_force = switched_force_kN[display_indices]
    blend = blend_native[display_indices]

    first_window = (native_time_s >= 5.0) & (native_time_s <= 11.5)
    first_indices = np.flatnonzero(first_window)
    first_min_index = first_indices[np.argmin(switched_native[first_window, 2])]
    first_min_time_s = float(native_time_s[first_min_index])
    first_min_factor = float(switched_native[first_min_index, 2])
    tail = native_time_s >= native_time_s[-1] - 5.0
    tail_rms_mm = float(np.sqrt(np.mean(switched_native[tail, 0] ** 2)))
    switch_native_index = int(np.searchsorted(native_time_s, switch_time_s, side="left"))
    post_switch_min_ncf = float(np.min(switched_native[switch_native_index:, 3]))

    manual_samples = [
        [
            round(float(t), 6),
            round(float(row[0]), 6),
            round(float(row[1]), 6),
            round(float(row[2]), 6),
            round(float(row[3]), 6),
        ]
        for t, row in zip(time_s, base)
    ]
    fixed_samples = [
        [
            round(float(row[0]), 6),
            round(float(force), 6),
            round(float(row[2] * k0), 6),
            round(float(row[3]), 6),
            round(float(held_row[7]), 6),
        ]
        for row, force, held_row in zip(switched, switched_force, base)
    ]
    variant = {
        "label": "Python-only fixed set",
        "moving_lse_window_s": 0.5,
        "moving_lse_samples": 2048,
        "calibration": {
            "ncf_threshold": round(ncf_threshold, 6),
            "old_switch_time_s": 0.0,
            "new_switch_time_s": round(switch_time_s, 6),
            "first_min_stiffness_time_s": round(first_min_time_s, 6),
            "switch_to_first_minimum_offset_s": round(first_min_time_s - switch_time_s, 6),
            "first_min_stiffness_factor": round(first_min_factor, 6),
            "held_controller_min_ncf_before_safety_stop": round(float(np.min(base_native[:, 7])), 6),
        },
        "closed_loop_retuning": {
            "switch_time_s": round(switch_time_s, 6),
            "post_switch_min_ncf": round(post_switch_min_ncf, 6),
            "switched_peak_abs_displacement_mm": round(float(np.max(np.abs(switched_native[:, 0]))), 6),
            "switched_tail_rms_mm": round(tail_rms_mm, 6),
        },
        "samples": fixed_samples,
    }
    payload = {
        "source": {
            "simulation": "python_simulation/simulate_hybrid_report.py",
            "coefficients": "python_simulation/python_hybrid_surrogate.npz",
            "excitation": "../../ElCentroAccelNoScaling.mat",
            "method": "deterministic reduced-order surrogate; no Simulink runtime",
            "native_rate_hz": native_rate_hz,
            "surrogate_rate_hz": surrogate_rate_hz,
            "display_rate_hz": DISPLAY_RATE_HZ,
        },
        "model": {
            "default_variant": "set_b",
            "k0_kn_per_mm": k0,
            "linear_fraction": alpha,
            "beta_per_mm_to_n": beta,
            "gamma_per_mm_to_n": gamma,
            "n": exponent,
            "delta_eta_per_mm2": 0.0,
            "delta_beta_per_mm2": 0.0,
            "delta_gamma_per_mm2": 0.0,
            "ncf_threshold": ncf_threshold,
        },
        "manual_samples": manual_samples,
        "variants": {"set_b": variant},
        "case_ii": {
            "reference_mm": 0.0,
            "controller": "A held",
            "complete_record": True,
            "finite": bool(np.all(np.isfinite(base_native[:, 4]))),
            "peak_abs_displacement_mm": round(float(np.max(np.abs(base_native[:, 4]))), 6),
            "display_y_domain_mm": [
                round(float(min(np.min(base[:, 0]), np.min(base[:, 4])) * 1.08), 6),
                round(float(max(np.max(base[:, 0]), np.max(base[:, 4])) * 1.08), 6),
            ],
            "samples": [
                [round(float(t), 6), round(float(row[0]), 6), round(float(row[4]), 6)]
                for t, row in zip(time_s, base)
            ],
        },
    }
    OUTPUT_JSON.write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")
    np.savez_compressed(
        OUTPUT_ARRAYS,
        time_s=native_time_s,
        acceleration_m_per_s2=native_acceleration,
        manual_displacement_mm=base_native[:, 0],
        manual_force_kN=base_native[:, 1],
        manual_stiffness_kN_per_mm=base_native[:, 2],
        manual_ncf=base_native[:, 3],
        held_first_floor_displacement_mm=base_native[:, 4],
        held_specimen_displacement_mm=base_native[:, 5],
        held_restoring_force_kN=held_force_kN,
        held_stiffness_factor=base_native[:, 6],
        held_ncf_margin=base_native[:, 7],
        held_controller_blend=np.ones(native_time_s.size),
        first_floor_displacement_mm=switched_native[:, 0],
        specimen_displacement_mm=switched_native[:, 1],
        restoring_force_kN=switched_force_kN,
        stiffness_factor=switched_native[:, 2],
        ncf_margin=switched_native[:, 3],
        controller_blend=blend_native,
        switch_time_s=switch_time_s,
    )
    print(
        f"Python hybrid simulation: switch={switch_time_s:.6f} s, "
        f"switched peak |x1|={np.max(np.abs(switched_native[:, 0])):.6f} mm, "
        f"held peak |x1|={np.max(np.abs(base_native[:, 4])):.6f} mm"
    )
    print(f"Saved {OUTPUT_JSON}")
    print(f"Saved {OUTPUT_ARRAYS}")


if __name__ == "__main__":
    main()
