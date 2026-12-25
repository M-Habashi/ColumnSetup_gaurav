import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.io import loadmat

plt.rcParams.update(
    {
        "font.family": "IBM Plex Sans",
        "font.sans-serif": ["IBM Plex Sans", "Arial", "sans-serif"],
        "svg.fonttype": "none",
    }
)


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
OUT = HERE / "assets" / "plots"
OUT.mkdir(parents=True, exist_ok=True)
DATA_OUT = HERE / "data" / "manual-degradation-series.json"

data = loadmat(
    ROOT / "bouc-wen" / "output" / "manual_case_iii_simulink_signals.mat",
    variable_names=["time", "displacement_mm", "force_kn", "stiffness_kn_per_mm"],
    squeeze_me=True,
)
t = np.asarray(data["time"], dtype=float).ravel()
d = np.asarray(data["displacement_mm"], dtype=float).ravel()
force = np.asarray(data["force_kn"], dtype=float).ravel()
stiffness = np.asarray(data["stiffness_kn_per_mm"], dtype=float).ravel()
k0 = float(stiffness[0])
if not (t.size == d.size == force.size == stiffness.size):
    raise RuntimeError("Direct Simulink signal lengths do not match.")

sample_indices = np.unique(np.r_[np.arange(0, t.size, 64), t.size - 1])
series_payload = {
    "source": "bouc-wen/output/manual_case_iii_simulink_signals.mat",
    "data_policy": "All plotted arrays are logged Simulink signals; only display decimation is applied.",
    "k0_mn_per_m": round(k0, 6),
    "samples": [
        [
            round(float(t[index]), 5),
            round(float(d[index]), 6),
            round(float(force[index]), 6),
            round(float(stiffness[index]), 6),
        ]
        for index in sample_indices
    ],
}
DATA_OUT.write_text(json.dumps(series_payload, separators=(",", ":")), encoding="utf-8")


ACCENT = "#72BFE5"
ACCENT_MID = "#3A9BC8"
FOREGROUND = "#F3F0E8"
MUTED = "#AAA69D"
MUTED_STRONG = "#CEC9BF"
BORDER = "#34332E"


def style_axis(ax):
    ax.set_facecolor("none")
    ax.grid(axis="y", color=BORDER, linewidth=0.7)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(MUTED_STRONG)
    ax.spines["bottom"].set_color(MUTED_STRONG)
    ax.tick_params(colors=MUTED, labelsize=9)


fig, axes = plt.subplots(2, 1, figsize=(8.4, 4.8), sharex=True, facecolor="none")
for ax in axes:
    ax.axvspan(5.80, 10.20, color=ACCENT, alpha=0.17, lw=0)
    ax.axvspan(13.80, 18.20, color=ACCENT, alpha=0.17, lw=0)
    ax.axvline(8.0, color=ACCENT_MID, lw=1.0, ls="--")
    ax.axvline(16.0, color=ACCENT_MID, lw=1.0, ls="--")
    style_axis(ax)
axes[0].plot(t[::8], d[::8], color=ACCENT_MID, lw=0.9)
axes[0].set_ylabel("Displacement, d (mm)", color=FOREGROUND, fontsize=10.5)
axes[0].set_ylim(-5.2, 4.7)
axes[0].text(8.0, 4.35, "first reduction", ha="center", va="top", fontsize=9, color=ACCENT)
axes[0].text(16.0, 4.35, "second reduction", ha="center", va="top", fontsize=9, color=ACCENT)
axes[1].plot(t[::8], force[::8], color=ACCENT_MID, lw=0.9)
axes[1].set_ylabel("Force, F (kN)", color=FOREGROUND, fontsize=10.5)
axes[1].set_xlabel("Time (s)", color=FOREGROUND, fontsize=10.5)
axes[1].set_ylim(-5.8, 5.1)
axes[1].set_xlim(t[0], t[-1])
fig.tight_layout(pad=0.9, h_pad=0.55)
fig.savefig(OUT / "manual-time-histories.svg", format="svg", bbox_inches="tight", facecolor="none", edgecolor="none", transparent=True)
plt.close(fig)


fig, ax = plt.subplots(figsize=(8.4, 4.8), facecolor="none")
ax.set_facecolor("none")
regions = [
    (t < 10.20, FOREGROUND, "early response / first transition"),
    ((t >= 10.20) & (t < 18.20), ACCENT_MID, "through second transition"),
    (t >= 18.20, ACCENT, "late response / near 50% stiffness"),
]
for mask, color, label in regions:
    idx = np.flatnonzero(mask)[::6]
    ax.plot(d[idx], force[idx], color=color, lw=0.9, label=label)

xguide = np.array([-4.8, 4.3])
for factor, color, label in [
    (1.0, MUTED_STRONG, "k/k0 = 1.00"),
    (0.75, MUTED, "k/k0 = 0.75"),
    (0.50, "#77736B", "k/k0 = 0.50"),
]:
    ax.plot(xguide, k0 * factor * xguide, color=color, lw=0.8, ls="--", label=label)

style_axis(ax)
ax.set_xlabel("Logged displacement, d (mm)", color=FOREGROUND, fontsize=10.5)
ax.set_ylabel("Logged restoring force, F (kN)", color=FOREGROUND, fontsize=10.5)
ax.set_xlim(-5.0, 4.5)
ax.set_ylim(-5.8, 5.1)
ax.legend(frameon=False, fontsize=9, labelcolor=FOREGROUND, loc="upper left", ncol=2)
fig.tight_layout(pad=0.9)
fig.savefig(OUT / "manual-force-displacement.svg", format="svg", bbox_inches="tight", facecolor="none", edgecolor="none", transparent=True)
plt.close(fig)

print(OUT / "manual-time-histories.svg")
print(OUT / "manual-force-displacement.svg")
print(DATA_OUT)

