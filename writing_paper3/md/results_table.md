# Paper 3 case table (El Centro, intensity 0.2, time scale 1)

Controller: kappa = 1.5859, P 0.1427, I 14.27, D 0.001427, N 512 (fixed). Outer loop crossover 0.97 Hz (initial). Damaged = identified 5k plant, validation only. J1-J3 on raw dm vs d_n before G.

| Case | Specimen | J1 (ms) | J2 (%) | J3 (%) | Outer loop NCF | Num. loop NCF | max abs z | Stable |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C0 | initial | 81.54 | 92.56 | 92.01 | 0.590 | 0.312 | 0.99989 | yes |
| C0 | damaged (validation) | 53.71 | 70.99 | 67.77 | 0.351 | 0.353 | 0.99987 | yes |
| C1 | initial | 31.25 | 46.27 | 43.74 | 0.590 | 0.405 | 0.99985 | yes |
| C1 | damaged (validation) | diverged | diverged | diverged | 0.351 | 0.079 | 1.00295 | no |
| C2 tau_b 1 ms | initial | 32.23 | 47.45 | 44.82 | 0.590 | 0.393 | 0.99985 | yes |
| C2 tau_b 1 ms | damaged (validation) | diverged | diverged | diverged | 0.351 | 0.004 | 1.00015 | no |
| C2 tau_b 2 ms | initial | 33.20 | 48.64 | 45.89 | 0.590 | 0.379 | 0.99985 | yes |
| C2 tau_b 2 ms | damaged (validation) | 7.32 | 47.32 | 45.77 | 0.351 | 0.084 | 0.99979 | yes |
| C2 tau_b 4 ms | initial | 35.64 | 51.04 | 47.98 | 0.590 | 0.356 | 0.99986 | yes |
| C2 tau_b 4 ms | damaged (validation) | 9.28 | 48.31 | 46.95 | 0.351 | 0.240 | 0.99980 | yes |

## Delay-matched

C2 leads re-tuned on the initial plant so initial J1 matches C1 (31.25 ms, within one sample); notches unchanged. Selection: highest initial numerical substructure loop NCF.
- tau_b 1 ms: z1 1.461 Hz, p1 8.264 Hz, gain 5.658
- tau_b 2 ms: z1 1.663 Hz, p1 12.065 Hz, gain 7.256
- tau_b 4 ms: z1 1.774 Hz, p1 17.613 Hz, gain 9.928

| Case | Specimen | J1 (ms) | J2 (%) | J3 (%) | Outer loop NCF | Num. loop NCF | max abs z | Stable |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C0 | initial | 81.54 | 92.56 | 92.01 | 0.590 | 0.312 | 0.99989 | yes |
| C0 | damaged (validation) | 53.71 | 70.99 | 67.77 | 0.351 | 0.353 | 0.99987 | yes |
| C1 | initial | 31.25 | 46.27 | 43.74 | 0.590 | 0.405 | 0.99985 | yes |
| C1 | damaged (validation) | diverged | diverged | diverged | 0.351 | 0.079 | 1.00295 | no |
| C2 tau_b 1 ms matched | initial | 31.74 | 49.24 | 48.05 | 0.590 | 0.423 | 0.99984 | yes |
| C2 tau_b 1 ms matched | damaged (validation) | diverged | diverged | diverged | 0.351 | 0.047 | 1.00185 | no |
| C2 tau_b 2 ms matched | initial | 30.76 | 50.60 | 49.56 | 0.590 | 0.437 | 0.99984 | yes |
| C2 tau_b 2 ms matched | damaged (validation) | diverged | diverged | diverged | 0.351 | 0.050 | 1.00219 | no |
| C2 tau_b 4 ms matched | initial | 31.25 | 51.69 | 50.61 | 0.590 | 0.443 | 0.99984 | yes |
| C2 tau_b 4 ms matched | damaged (validation) | diverged | diverged | diverged | 0.351 | 0.004 | 1.00023 | no |

## Delay-matched, lowest lead gain

C2 leads re-tuned on the initial plant so initial J1 matches C1 (31.25 ms, within one sample); notches unchanged. Selection: lowest lead gain p1/z1 (tie-break: J1 closest to target, then highest initial numerical NCF).
- tau_b 1 ms: z1 1.203 Hz, p1 6.223 Hz, gain 5.173
- tau_b 2 ms: z1 1.057 Hz, p1 5.661 Hz, gain 5.357
- tau_b 4 ms: z1 0.990 Hz, p1 5.661 Hz, gain 5.716

| Case | Specimen | J1 (ms) | J2 (%) | J3 (%) | Outer loop NCF | Num. loop NCF | max abs z | Stable |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C0 | initial | 81.54 | 92.56 | 92.01 | 0.590 | 0.312 | 0.99989 | yes |
| C0 | damaged (validation) | 53.71 | 70.99 | 67.77 | 0.351 | 0.353 | 0.99987 | yes |
| C1 | initial | 31.25 | 46.27 | 43.74 | 0.590 | 0.405 | 0.99985 | yes |
| C1 | damaged (validation) | diverged | diverged | diverged | 0.351 | 0.079 | 1.00295 | no |
| C2 tau_b 1 ms gentle | initial | 31.74 | 46.76 | 44.46 | 0.590 | 0.396 | 0.99985 | yes |
| C2 tau_b 1 ms gentle | damaged (validation) | diverged | diverged | diverged | 0.351 | 0.019 | 1.00070 | no |
| C2 tau_b 2 ms gentle | initial | 31.74 | 45.58 | 41.76 | 0.590 | 0.357 | 0.99985 | yes |
| C2 tau_b 2 ms gentle | damaged (validation) | 5.37 | 58.50 | 56.01 | 0.351 | 0.051 | 0.99979 | yes |
| C2 tau_b 4 ms gentle | initial | 31.74 | 46.23 | 43.04 | 0.590 | 0.315 | 0.99985 | yes |
| C2 tau_b 4 ms gentle | damaged (validation) | 6.35 | 67.15 | 64.33 | 0.351 | 0.181 | 0.99979 | yes |
