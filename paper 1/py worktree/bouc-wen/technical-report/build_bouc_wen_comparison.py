"""Build the hybrid/NCF report panels for the one fixed non-degrading set."""

import json
from pathlib import Path

import numpy as np
from scipy.io import loadmat


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
OUTPUT = HERE / "data" / "bouc-wen-comparison.json"
FIXED_RUN = ROOT / "bouc-wen" / "output" / "bouc_wen_hybrid_set_b_report.mat"
MANUAL_BASELINE = ROOT / "bouc-wen" / "output" / "manual_case_iii_simulink_signals.mat"
DISPLAY_RATE_HZ = 1024


def vector(value):
    return np.asarray(value, dtype=float).ravel()


def previous_sample(source_time, source_values, target_time):
    indices = np.searchsorted(source_time, target_time, side="right") - 1
    return source_values[np.clip(indices, 0, source_values.size - 1)]


def first_downward_crossing(time, values, threshold):
    indices = np.flatnonzero(
        (time[1:] > 0.2)
        & (values[:-1] > threshold)
        & (values[1:] <= threshold)
    )
    return float(time[indices[0] + 1]) if indices.size else None


fixed = loadmat(FIXED_RUN, squeeze_me=True)
manual = loadmat(MANUAL_BASELINE, squeeze_me=True)

time_native = vector(fixed["time_s"])
sample_rate_hz = int(np.asarray(fixed["sample_rate_hz"]).item())
stride = sample_rate_hz // DISPLAY_RATE_HZ
if stride < 1 or sample_rate_hz % DISPLAY_RATE_HZ:
    raise RuntimeError("The display rate must divide the native sample rate.")
indices = np.unique(np.r_[np.arange(0, time_native.size, stride), time_native.size - 1])
time = time_native[indices]

manual_time = vector(manual["time"])
manual_displacement = np.interp(time, manual_time, vector(manual["displacement_mm"]))
manual_force = np.interp(time, manual_time, vector(manual["force_kn"]))
manual_stiffness = previous_sample(
    manual_time, vector(manual["stiffness_kn_per_mm"]), time
)
manual_ncf = previous_sample(manual_time, vector(manual["ncf"]), time)
manual_threshold = float(np.asarray(manual["ncf_threshold"]).item())
manual_switch_time = first_downward_crossing(manual_time, vector(manual["ncf"]), manual_threshold)

first_floor = vector(fixed["first_floor_displacement_mm"])[indices]
restoring_force = vector(fixed["restoring_force_kN"])[indices]
k0 = float(np.asarray(fixed["k0_kN_per_mm"]).item())
stiffness = vector(fixed["stiffness_factor"])[indices] * k0
ncf = vector(fixed["ncf_margin"])[indices]
controller = vector(fixed["controller_blend"])[indices]
held_first_floor = vector(fixed["held_first_floor_displacement_mm"])[indices]
held_ncf = vector(fixed["held_ncf_margin"])[indices]
held_controller = vector(fixed["held_controller_blend"])[indices]
threshold = float(np.asarray(fixed["ncf_threshold"]).item())
switch_time = float(np.asarray(fixed["switch_time_s"]).item())

if not np.isfinite(switch_time):
    raise RuntimeError("The fixed-set hybrid source does not contain an A-to-B switch.")
switch_index = int(np.searchsorted(time_native, switch_time, side="left"))
post_switch_ncf = vector(fixed["ncf_margin"])[switch_index:]
post_switch_controller = vector(fixed["controller_blend"])[switch_index:]
if np.any(np.diff(post_switch_controller) > 1e-10):
    raise RuntimeError("The controller blend increased after the switch.")

first_window = (time_native >= 5.0) & (time_native <= 11.5)
factor_native = vector(fixed["stiffness_factor"])
first_window_indices = np.flatnonzero(first_window)
first_minimum_index = first_window_indices[np.argmin(factor_native[first_window])]
first_minimum_time = float(time_native[first_minimum_index])
first_minimum_factor = float(factor_native[first_minimum_index])
tail = time_native >= time_native[-1] - 5.0
tail_rms = float(np.sqrt(np.mean(vector(fixed["first_floor_displacement_mm"])[tail] ** 2)))

manual_samples = [
    [
        round(float(t), 6),
        round(float(d), 6),
        round(float(f), 6),
        round(float(k), 6),
        round(float(b), 6),
    ]
    for t, d, f, k, b in zip(
        time, manual_displacement, manual_force, manual_stiffness, manual_ncf
    )
]

fixed_samples = [
    [
        round(float(d), 6),
        round(float(f), 6),
        round(float(k), 6),
        round(float(b), 6),
        round(float(b_held), 6),
    ]
    for d, f, k, b, b_held in zip(
        first_floor, restoring_force, stiffness, ncf, held_ncf
    )
]

variant = {
    "label": "fixed set",
    "moving_lse_window_s": 0.5,
    "moving_lse_samples": 2048,
    "calibration": {
        "ncf_threshold": round(threshold, 6),
        "old_switch_time_s": round(manual_switch_time, 6) if manual_switch_time else 0.0,
        "new_switch_time_s": round(switch_time, 6),
        "first_min_stiffness_time_s": round(first_minimum_time, 6),
        "switch_to_first_minimum_offset_s": round(first_minimum_time - switch_time, 6),
        "first_min_stiffness_factor": round(first_minimum_factor, 6),
        "held_controller_min_ncf_before_safety_stop": round(float(np.min(held_ncf)), 6),
    },
    "closed_loop_retuning": {
        "switch_time_s": round(switch_time, 6),
        "post_switch_min_ncf": round(float(np.min(post_switch_ncf)), 6),
        "switched_peak_abs_displacement_mm": round(float(np.max(np.abs(first_floor))), 6),
        "switched_tail_rms_mm": round(tail_rms, 6),
    },
    "samples": fixed_samples,
}

payload = {
    "source": {
        "fixed_hybrid_run": str(FIXED_RUN.relative_to(ROOT)).replace("\\", "/"),
        "manual_reference": str(MANUAL_BASELINE.relative_to(ROOT)).replace("\\", "/"),
        "display_rate_hz": DISPLAY_RATE_HZ,
    },
    "model": {
        "default_variant": "set_b",
        "k0_kn_per_mm": k0,
        "linear_fraction": float(np.asarray(fixed["alpha_bw"]).item()),
        "beta_per_mm_to_n": float(np.asarray(fixed["beta_bw_per_mm_to_n"]).item()),
        "gamma_per_mm_to_n": float(np.asarray(fixed["gamma_bw_per_mm_to_n"]).item()),
        "n": float(np.asarray(fixed["n_bw"]).item()),
        "delta_eta_per_mm2": float(np.asarray(fixed["delta_eta_per_mm2"]).item()),
        "delta_beta_per_mm2": float(np.asarray(fixed["delta_beta_per_mm2"]).item()),
        "delta_gamma_per_mm2": float(np.asarray(fixed["delta_gamma_per_mm2"]).item()),
        "ncf_threshold": threshold,
    },
    "manual_samples": manual_samples,
    "variants": {"set_b": variant},
    "case_ii": {
        "reference_mm": 0.0,
        "controller": "A held",
        "complete_record": True,
        "finite": bool(np.all(np.isfinite(held_first_floor))),
        "peak_abs_displacement_mm": round(float(np.max(np.abs(held_first_floor))), 6),
        "display_y_domain_mm": [
            round(float(min(np.min(manual_displacement), np.min(held_first_floor)) * 1.08), 6),
            round(float(max(np.max(manual_displacement), np.max(held_first_floor)) * 1.08), 6),
        ],
        "samples": [
            [round(float(t), 6), round(float(d_old), 6), round(float(d_new), 6)]
            for t, d_old, d_new in zip(time, manual_displacement, held_first_floor)
        ],
    },
}

OUTPUT.write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")
print(
    f"Fixed non-degrading hybrid report: switch={switch_time:.6f} s, "
    f"peak |d|={np.max(np.abs(first_floor)):.6f} mm, "
    f"post-switch min NCF={np.min(post_switch_ncf):.6f}, "
    f"held-A peak |d|={np.max(np.abs(held_first_floor)):.6f} mm"
)
print(OUTPUT)
