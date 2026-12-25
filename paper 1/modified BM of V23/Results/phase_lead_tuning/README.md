# Phase-lead retuning study

Date: 2026-08-22

This study retunes the modified-model phase lead

`G_lead(s) = K_lead (s + omega_z)/(s + omega_p)`

for the current Controller A and B settings in `scripted_main.m`. The old
lead is the committed baseline in `1235820`.

## Acceptance criteria

- Sampled coupled-system effective damping greater than 6% for both A and B.
- Full nonlinear earthquake simulations remain finite for both controllers.
- Each J4 is no more than 110% of its own baseline value.
- Peak actuator force remains below the existing 8.9 kN limit.

## Search and validation

A deterministic search (random seed 20260822) screened 1,200 candidates plus
the baseline. The screening bounds were 20--300 rad/s for the zero, 5--100
for the pole/zero ratio, and 0.8--1.2 for DC gain, with the pole limited to
10,000 rad/s. Of these, 1,117 were parameter-valid, 975 were sampled-system
stable for both controllers, and 256 cleared 6.05% damping for both A and B.
Eight candidates were then evaluated with the complete nonlinear earthquake
simulation. Two met every acceptance criterion; trial 131 was selected because
it had the lower worst-case normalized J4 and the higher minimum damping.

## Old-versus-new comparison

| Metric | Old lead | New lead |
|---|---:|---:|
| Gain, `K_lead` | 50.455000 | 43.732886 |
| Zero, `omega_z` (rad/s) | 85.965000 | 47.930576 |
| Pole, `omega_p` (rad/s) | 4035.900000 | 2173.249889 |
| DC gain | 1.074696 | 0.964520 |
| Effective damping A (%) | 4.8098 | 7.9295 |
| Effective damping B (%) | 3.2609 | 6.5175 |
| J4 A (%) | 35.32 | 36.29 |
| J4 B (%) | 69.70 | 33.71 |
| Peak force A (N) | 4899.0 | 4140.1 |
| Peak force B (N) | 5509.5 | 4593.7 |
| Peak PI command A (mm) | 5.2322 | 4.3941 |
| Peak PI command B (mm) | 6.0144 | 4.9112 |

The new lead adds 3.12 percentage points of damping for A and 3.26 percentage
points for B. J4 A increases by 0.97 percentage points (2.75% relative), while
J4 B decreases by 35.99 percentage points (51.64% relative). Peak force is
also lower for both controllers.

## Files

- `all_trials.csv`: every screened candidate and all full-run outcomes.
- `comparison.csv`: exact old and selected-new metrics.
- `study_state.mat`: MATLAB study state and trial table.

