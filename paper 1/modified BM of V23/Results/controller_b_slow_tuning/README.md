# Shared phase-lead and Controller B slowdown study

Date: 2026-08-22

This study keeps one shared phase-lead filter for Controllers A, B, and C. No
controller-dependent phase-lead scheduling is used.

## Acceptance criteria

- Controller A J4 no greater than 33%.
- Controller B J4 at least 5% higher than Controller A.
- Effective damping greater than 6% for both A and B.
- Controller B crossover and rise response slower than the previous tuning.
- Finite nonlinear simulations and peak actuator force below 8.9 kN.

## Selected parameters

Shared phase lead:

`G_lead(s) = 31.6431547 (s + 49.3502225)/(s + 1657.846121)`

Controller settings:

- A: bandwidth 80 rad/s, phase margin 60 degrees (unchanged).
- B: bandwidth 52 rad/s, phase margin 38 degrees.
- Resulting B PI gains: `Kp = 0.206752247524449`,
  `Ki = 75.22017666667`.

## Comparison

| Metric | Previous tuning | Selected tuning |
|---|---:|---:|
| Shared lead gain | 43.732886 | 31.643155 |
| Shared lead zero (rad/s) | 47.930576 | 49.350223 |
| Shared lead pole (rad/s) | 2173.249889 | 1657.846121 |
| B crossover (rad/s) | 55.6000 | 51.9967 |
| B phase margin (deg) | 54.3000 | 38.0021 |
| Effective damping A (%) | 7.9295 | 7.6509 |
| Effective damping B (%) | 6.5175 | 6.3694 |
| J4 A (%) | 36.29 | 31.95 |
| J4 B (%) | 33.71 | 39.59 |
| B/A J4 ratio | 0.9289 | 1.2391 |
| B rise time (ms) | 4.744 | 7.032 |
| B settling time (ms) | 264.233 | 218.737 |
| B peak actuator force (N) | 4593.7 | 4848.3 |

The B crossover is 6.48% lower and its rise time is 48.22% longer. Settling
time does not increase: the lower phase-lead gain and changed PI tuning reduce
the very large local-step overshoot from 85.05% to 73.98%, allowing the step
response to enter the 2% band sooner even though its initial rise is slower.
The nonlinear earthquake metric is the governing result: B J4 is 23.91%
higher than A while both effective damping estimates remain above 6%.

## Trial logs

- `screen_trials.csv`: 399 bandwidth/phase-margin screening trials.
- `fine_screen_trials.csv`: fine screening around the feasible boundary.
- `low_bandwidth_screen_trials.csv`: lower-bandwidth/low-margin exploration.
- `gain_screen_trials.csv`, `gain_refine_screen_trials.csv`, and
  `gain_final_screen_trials.csv`: direct-gain diagnostic screens; these were
  not selected because the best near-40% solutions did not reduce crossover.
- `full_trials.csv`: every complete nonlinear B trial.
- `comparison.csv`: exact previous-versus-selected values.
- `study_state.mat`: saved MATLAB study tables and options.

