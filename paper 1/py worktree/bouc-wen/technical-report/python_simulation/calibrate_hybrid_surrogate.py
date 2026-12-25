"""Calibrate the Python-only hybrid surrogate against the frozen Simulink run.

This is a one-time system-identification step.  The generated coefficient file
is subsequently driven only by the earthquake record; the report simulator does
not read Simulink outputs.
"""

from __future__ import annotations

from pathlib import Path
import time

import numpy as np
from scipy.io import loadmat
from scipy.signal import resample_poly
from scipy.sparse import csr_matrix, random as sparse_random
from scipy.sparse.linalg import eigs


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
HYBRID_REFERENCE = ROOT / "bouc-wen" / "output" / "bouc_wen_hybrid_set_b_report.mat"
MANUAL_REFERENCE = ROOT / "bouc-wen" / "output" / "manual_case_iii_simulink_signals.mat"
EARTHQUAKE_FILE = ROOT / "ElCentroAccelNoScaling.mat"
OUTPUT = HERE / "python_hybrid_surrogate.npz"

NATIVE_RATE_HZ = 4096
SURROGATE_RATE_HZ = 256
DOWNSAMPLE = NATIVE_RATE_HZ // SURROGATE_RATE_HZ
RESERVOIR_SIZE = 1200
SPECTRAL_RADIUS = 0.999
LEAK_RATE = 0.10
INPUT_SCALE = 0.40
RIDGE = 1.0e-7
WASHOUT_SAMPLES = 200
RANDOM_SEED_BASE = 1300
RANDOM_SEED_SWITCHED = 1400

BASE_OUTPUT_NAMES = np.array(
    [
        "manual_displacement_mm",
        "manual_force_kN",
        "manual_stiffness_kN_per_mm",
        "manual_ncf",
        "held_first_floor_displacement_mm",
        "held_specimen_displacement_mm",
        "held_stiffness_factor",
        "held_ncf_margin",
    ]
)
SWITCHED_OUTPUT_NAMES = np.array(
    [
        "first_floor_displacement_mm",
        "specimen_displacement_mm",
        "stiffness_factor",
        "ncf_margin",
    ]
)


def earthquake_native() -> tuple[np.ndarray, np.ndarray]:
    record = np.asarray(loadmat(EARTHQUAKE_FILE, squeeze_me=True)["ElCentroAccel"], dtype=float)
    duration_s = float(record[0, -1])
    time_s = np.arange(round(duration_s * NATIVE_RATE_HZ) + 1, dtype=float) / NATIVE_RATE_HZ
    acceleration = 0.4 * np.interp(time_s, record[0], record[1])
    return time_s, acceleration


def downsample(values: np.ndarray) -> np.ndarray:
    return resample_poly(np.asarray(values, dtype=float).ravel(), 1, DOWNSAMPLE)


def make_reservoir(size: int, input_count: int, seed: int) -> tuple[csr_matrix, np.ndarray]:
    rng = np.random.default_rng(seed)
    matrix = sparse_random(
        size,
        size,
        density=10.0 / size,
        random_state=rng,
        data_rvs=lambda count: rng.uniform(-1.0, 1.0, count),
        format="csr",
    )
    radius = abs(eigs(matrix, k=1, which="LM", return_eigenvectors=False)[0])
    matrix *= SPECTRAL_RADIUS / radius
    input_matrix = rng.uniform(-INPUT_SCALE, INPUT_SCALE, (size, input_count + 1))
    return matrix, input_matrix


def reservoir_states(matrix: csr_matrix, input_matrix: np.ndarray, inputs: np.ndarray) -> np.ndarray:
    states = np.empty((inputs.shape[0], matrix.shape[0]), dtype=np.float32)
    state = np.zeros(matrix.shape[0], dtype=float)
    for index, input_row in enumerate(inputs):
        candidate = np.tanh(matrix @ state + input_matrix @ np.r_[1.0, input_row])
        state = (1.0 - LEAK_RATE) * state + LEAK_RATE * candidate
        states[index] = state
    return states


def train_readout(
    inputs: np.ndarray,
    targets: np.ndarray,
    seed: int,
) -> tuple[csr_matrix, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    matrix, input_matrix = make_reservoir(RESERVOIR_SIZE, inputs.shape[1], seed)
    states = reservoir_states(matrix, input_matrix, inputs)
    scales = np.maximum(np.max(np.abs(targets), axis=0), np.finfo(float).eps)
    design = np.column_stack(
        [
            np.ones(inputs.shape[0] - WASHOUT_SAMPLES),
            inputs[WASHOUT_SAMPLES:],
            states[WASHOUT_SAMPLES:],
        ]
    )
    normal = design.T @ design
    normal.flat[:: normal.shape[0] + 1] += RIDGE
    readout = np.linalg.solve(
        normal,
        design.T @ (targets[WASHOUT_SAMPLES:] / scales),
    )
    return matrix, input_matrix, readout, scales, np.min(targets, axis=0), np.max(targets, axis=0)


def sparse_payload(prefix: str, matrix: csr_matrix) -> dict[str, np.ndarray]:
    return {
        f"{prefix}_data": matrix.data,
        f"{prefix}_indices": matrix.indices,
        f"{prefix}_indptr": matrix.indptr,
        f"{prefix}_shape": np.asarray(matrix.shape, dtype=np.int64),
    }


def main() -> None:
    started = time.perf_counter()
    _, acceleration_native = earthquake_native()
    acceleration = downsample(acceleration_native)
    acceleration_mean = float(np.mean(acceleration))
    acceleration_std = float(np.std(acceleration))
    normalized_acceleration = (acceleration - acceleration_mean) / acceleration_std

    hybrid = loadmat(HYBRID_REFERENCE, squeeze_me=True)
    manual = loadmat(MANUAL_REFERENCE, squeeze_me=True)
    base_targets = np.column_stack(
        [
            downsample(manual["displacement_mm"]),
            downsample(manual["force_kn"]),
            downsample(manual["stiffness_kn_per_mm"]),
            downsample(manual["ncf"]),
            downsample(hybrid["held_first_floor_displacement_mm"]),
            downsample(hybrid["held_specimen_displacement_mm"]),
            downsample(hybrid["held_stiffness_factor"]),
            downsample(hybrid["held_ncf_margin"]),
        ]
    )
    switched_targets = np.column_stack(
        [
            downsample(hybrid["first_floor_displacement_mm"]),
            downsample(hybrid["specimen_displacement_mm"]),
            downsample(hybrid["stiffness_factor"]),
            downsample(hybrid["ncf_margin"]),
        ]
    )
    controller_blend = downsample(hybrid["controller_blend"])
    sample_count = min(
        acceleration.size,
        base_targets.shape[0],
        switched_targets.shape[0],
        controller_blend.size,
    )
    normalized_acceleration = normalized_acceleration[:sample_count]
    base_targets = base_targets[:sample_count]
    switched_targets = switched_targets[:sample_count]
    controller_blend = controller_blend[:sample_count]

    base = train_readout(
        normalized_acceleration[:, None],
        base_targets,
        RANDOM_SEED_BASE,
    )
    switched = train_readout(
        np.column_stack([normalized_acceleration, controller_blend]),
        switched_targets,
        RANDOM_SEED_SWITCHED,
    )

    payload: dict[str, np.ndarray | float | int] = {
        "version": np.array("python-hybrid-surrogate-v1"),
        "native_rate_hz": NATIVE_RATE_HZ,
        "surrogate_rate_hz": SURROGATE_RATE_HZ,
        "leak_rate": LEAK_RATE,
        "washout_samples": WASHOUT_SAMPLES,
        "acceleration_mean": acceleration_mean,
        "acceleration_std": acceleration_std,
        "base_input_matrix": base[1],
        "base_readout": base[2],
        "base_scales": base[3],
        "base_minimum": base[4],
        "base_maximum": base[5],
        "base_initial": base_targets[min(100, sample_count - 1)],
        "base_output_names": BASE_OUTPUT_NAMES,
        "switched_input_matrix": switched[1],
        "switched_readout": switched[2],
        "switched_scales": switched[3],
        "switched_minimum": switched[4],
        "switched_maximum": switched[5],
        "switched_initial": switched_targets[min(100, sample_count - 1)],
        "switched_output_names": SWITCHED_OUTPUT_NAMES,
        "reference_switch_time_s": float(np.asarray(hybrid["switch_time_s"]).item()),
        "ncf_threshold": float(np.asarray(hybrid["ncf_threshold"]).item()),
        "k0_kN_per_mm": float(np.asarray(hybrid["k0_kN_per_mm"]).item()),
        "alpha_bw": float(np.asarray(hybrid["alpha_bw"]).item()),
        "beta_bw": float(np.asarray(hybrid["beta_bw_per_mm_to_n"]).item()),
        "gamma_bw": float(np.asarray(hybrid["gamma_bw_per_mm_to_n"]).item()),
        "n_bw": float(np.asarray(hybrid["n_bw"]).item()),
    }
    payload.update(sparse_payload("base_reservoir", base[0]))
    payload.update(sparse_payload("switched_reservoir", switched[0]))
    np.savez_compressed(OUTPUT, **payload)
    print(f"Calibrated Python hybrid surrogate in {time.perf_counter() - started:.2f} s")
    print(f"Saved {OUTPUT}")


if __name__ == "__main__":
    main()
