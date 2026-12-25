# Workspace Instructions

## Package Management

- For JavaScript/Node package installs, always use `pnpm` instead of `npm` to reduce disk usage.

## MATLAB Workflow

- Always reuse an existing MATLAB instance when one is open.
- If MATLAB is not open, open one new instance.
- Keep only one visible MATLAB instance whenever possible.
- If more than two MATLAB processes are found, close the extra MATLAB instance or instance pair.
- Before running any MATLAB script, make that script open and active in MATLAB.
- Set MATLAB's current folder to the directory containing the script before running it.

## Live Visual Review

- For every website or technical-report UI build or visual change, send a `gpt-5.6-luna` subagent with maximum reasoning effort to inspect the live rendered page before declaring the work complete.
- The Luna reviewer must view the actual page at its served URL in the desktop layout, not only inspect source code or DOM output.
- The review must cover color contrast, plot and trace visibility, typography, spacing, overflow, labels, controls, and consistency with any user-supplied visual reference.
- The Luna reviewer must return concrete, actionable feedback. The primary agent must address material issues and request another live review after fixes.
- Automated validation and console checks do not replace this live visual review.

## Bouc-Wen Report Consistency

- The technical-report HTML must use exactly one Bouc-Wen parameter set: the calibrated non-degrading direct hysteresis set with `k0 = 1.190 kN/mm`, `alpha = 0.001`, `beta = 0.129055507692`, `gamma = 0.038716652308`, `n = 8`, and `delta_eta = delta_beta = delta_gamma = 0`.
- Every Bouc-Wen equation, table, metric, control, plot, caption, and report data binding must match that same parameter set and the committed AISC hysteresis trace.
- Do not expose degrading alternatives, set-A values, parameter sliders, or browser previews that alter the Bouc-Wen parameters in the technical report.
