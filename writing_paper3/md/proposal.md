# Paper 3 — Proposal

**Working title:** Degradation-targeted lead–notch delay compensation for hybrid simulation

**Status:** draft 2, 2026-11-07. Preliminary numerical results in `../figures/` and `results_table.md`. Code in `../code/` (`p3_design.m`, `p3_evaluate.m`).

## 1. Motivation

Delay compensators in hybrid simulation are tuned on the initial specimen and then kept constant. A phase-lead compensator advances the reference by raising its gain at high frequency. Papers 1 and 2 showed that specimen degradation amplifies the outer controller loop, mostly in a high-frequency band (about 35–45 Hz on the Paper 2 column). The lead therefore places its largest gain exactly where degradation amplifies the plant. A compensator that is stable and accurate on the initial specimen can destabilize the hybrid simulation after the specimen degrades.

The preliminary simulation reproduces this. A lead tuned on the initial specimen (C1) tracks with J1 = 31 ms and a numerical substructure loop margin of 0.405. On the identified damaged plant the same compensator diverges at 6.9 s (Figure 9).

## 2. Idea

Keep the lead, and add a notch centered at the frequency where degradation is expected to amplify the outer controller loop. The notch removes the lead's gain in that band and leaves the lead almost unchanged at the frequencies that carry the structural response.

The cost of the notch is a known, small delay. At low frequency the notch adds

  τ ≈ 2(ζ_p − ζ_z)/ω_n,  with depth |N(jω_n)| = ζ_z/ζ_p.

The notch is therefore set by three numbers chosen before any damage: the center ω_n (predicted critical frequency), the depth 1/A (predicted amplification), and a delay budget τ_b. The simulation confirms the formula within 0.05 ms (Figure 2).

## 3. Gap and novelty

Notch filtering in hybrid simulation exists, but it targets actuator resonance (Kim, Lee and Chae 2025). Robust and NCF-based compensation exists (Gao et al. 2013, Xie et al. 2025), and compensators have been assessed against degrading specimen models (Gálmez and Fermandois 2022). See `literature_records.md`.

The contribution of Paper 3 is a notch placed and sized for **degradation-induced** instability, predicted from the initial identification only, with a closed-form delay cost. It connects the mechanism of Papers 1 and 2 (gain amplification of the outer controller loop) to the design of a fixed delay compensator.

## 4. Research questions

1. Does a lead compensator tuned on the initial specimen lose stability after specimen degradation, and in which loop?
2. Can a notch at the predicted critical frequency keep the hybrid simulation stable after degradation, and at what delay cost?
3. Does the notch beat the simpler remedy of a gentler lead at the same initial delay?
4. How accurately must the critical frequency be predicted from the initial identification, and does the approach of Paper 1 predict it well enough?

## 5. System

- Paper 2 setup: single hydraulic actuator, steel column specimen anchored to a concrete block, three-story steel frame as numerical substructure.
- Initial specimen `sp1_7000` (plant `tf_sp1_7000_20260627_210411`). Damaged specimen `sp1_5000` (plant `tf_sp1_5000_20260627_233333`), 7.20 → 5.38 MN/m. Numerical substructure `fem_sp1_7000`.
- Constant outer controller in every case: PID with P 0.1427, I 14.27, D 0.001427, N 512 (the Paper 2 shape scaled to give outer controller loop NCF 0.59 on the initial plant, matching Paper 2). Crossover 0.97 Hz.
- El Centro, intensity 0.2, time scale factor 1, sample time 1/2048 s.
- The damaged identification is never used for design. It is used only for validation.

## 6. Method

**Compensators**

| Case | G(s) | Design |
|---|---|---|
| C0 | 1 | none |
| C1 | (p1/z1)(s + z1)/(s + p1), the form of Silva et al. (2020) | grid search on the initial plant: minimize \|J1\| (tie-break J2), subject to stability and numerical substructure loop NCF ≥ 0.4 |
| C2(τ_b) | C1 × N(s) | notch center and depth from the Paper 1 prediction at α = 0.5, ζ_p from the delay budget τ_b = 1, 2, 4 ms |

**Prediction of the critical frequency (Paper 1 approach).** The parametric plant model of the initial identification, with specimen stiffness k → αk. The critical frequency is the peak of the outer controller open-loop amplification A(f, α) = |L(α)/L(1)| at α = 0.5. Result: f_c = 30.3 Hz, A_c = 12.5.

**Evaluation.** {C0, C1, C2} × {initial, damaged}. J1 (ms), J2 and J3 (%) on raw measured displacement against the desired displacement before G. NCF margin of both loops (vHS formulation, P = L, K = 1, 0.1–80 Hz) and closed-loop poles.

## 7. Preliminary results

| Case | Specimen | J1 (ms) | J2 (%) | Outer loop NCF | Numerical loop NCF | Stable |
|---|---|---|---|---|---|---|
| C0 | initial | 81.5 | 92.6 | 0.590 | 0.312 | yes |
| C0 | damaged | 53.7 | 71.0 | 0.351 | 0.353 | yes |
| C1 | initial | 31.3 | 46.3 | 0.590 | 0.405 | yes |
| C1 | damaged | diverged | – | 0.351 | 0.079 | **no** |
| C2, 1 ms | initial | 32.2 | 47.5 | 0.590 | 0.393 | yes |
| C2, 1 ms | damaged | diverged | – | 0.351 | 0.004 | **no** |
| C2, 2 ms | initial | 33.2 | 48.6 | 0.590 | 0.379 | yes |
| C2, 2 ms | damaged | 7.3 | 47.3 | 0.351 | 0.084 | yes |
| C2, 4 ms | initial | 35.6 | 51.0 | 0.590 | 0.356 | yes |
| C2, 4 ms | damaged | 9.3 | 48.3 | 0.351 | 0.240 | yes |

Full table with J3 and poles: `results_table.md`.

**Findings**

1. **The plain lead fails after degradation.** C1 diverges on the damaged plant (Figure 9). C0 stays stable but tracks with 82 ms delay.
2. **The notch keeps the test stable for a few milliseconds.** C2 with τ_b = 2 ms stays stable for +2.0 ms of initial delay. C2 with τ_b = 4 ms reaches a damaged margin of 0.24 for +4.4 ms (Figure 5).
3. **The notch beats a gentler lead.** Every lead-only design with initial J1 ≤ 37 ms is unstable on the damaged plant. A lead-only design needs about 45–50 ms of initial delay to approach the margin that C2 reaches at 36 ms (Figure 7).
4. **The outer controller loop margin falls from 0.59 to 0.35 with damage** and is the same for every compensator, as expected, because G acts outside that loop (Figure 6).
5. **The prediction is the weak link.** The Paper 1 stiffness-only model predicts 30.3 Hz. The identified amplification is a broad band peaking near 44 Hz, and the best notch center is 39 Hz. At the predicted center the damaged margin is 0.085, against 0.311 at the best center (Figure 8). The prediction error costs about three quarters of the achievable margin. Initial delay is insensitive to the center (33.2–33.7 ms).

## 8. Figures

| Figure | Purpose |
|---|---|
| ![](../figures/fig01_amplification.png) | Figure 1. Outer controller open-loop amplification under stiffness degradation (Paper 1 model) and the identified damaged plant |
| ![](../figures/fig02_lead_gain_vs_damage_band.png) | Figure 2. Compensator gain against the predicted damage band, and the delay added by the notch |
| ![](../figures/fig03_c1_design_map.png) | Figure 3. C1 design map: J1 and numerical substructure loop NCF over the lead parameters |
| ![](../figures/fig04_prediction_check.png) | Figure 4. Predicted peak frequency and amplification against the identified damaged plant |
| ![](../figures/fig05_case_table.png) | Figure 5. Case comparison: J1 and numerical substructure loop NCF, initial and damaged |
| ![](../figures/fig06_ncf_vs_alpha.png) | Figure 6. Margins of both loops against the degradation factor |
| ![](../figures/fig07_pareto.png) | Figure 7. Initial delay against damaged margin: lead-only designs versus lead–notch |
| ![](../figures/fig08_notch_center_sensitivity.png) | Figure 8. Sensitivity of the damaged margin to the notch center |
| ![](../figures/fig09_time_histories.png) | Figure 9. Desired and measured displacement for C1 and C2, initial and damaged |
| ![](../figures/fig10_bode.png) | Figure 10. Closed-loop response from desired to measured displacement |

## 9. Risks and open issues

1. **Critical-frequency prediction.** The stiffness-only model misplaces the band by about 9–14 Hz. Paper 3 needs a better prediction from the initial identification alone, or a notch wide enough to cover the prediction uncertainty. This is the main research task.
2. **Unexplained 2.39× low-frequency gain between the two identifications** (0.43 initial, 1.02 damaged). No stored scaling explains it. The two tests are nine days apart, and only the initial test name lists inner-loop settings. A change of inner-loop settings between the tests is plausible. This also affects the 2.4 loop-gain amplification reported in Paper 2 and must be resolved with the lab records.
3. **C2 misses the initial target.** Adding the notch to the fixed C1 lowers the initial numerical substructure margin to 0.393, 0.379 and 0.356. The fair second comparison (lead and notch re-tuned together under the same NCF ≥ 0.4 constraint) is still to be run.
4. **Positive NCF does not prove stability.** C1 on the damaged plant has NCF 0.079 but diverges. Every result must pair the NCF margin with the closed-loop pole check.
5. **Tracking is poor at time scale 1.** J2 is about 46–51% in all compensated cases because the outer controller loop crossover is about 1 Hz. A time scale of 10 (as in Paper 2) should be checked.
6. **Thin damaged margins.** Only C2 with τ_b = 4 ms has a meaningful damaged margin (0.24).

## 10. Next steps

1. Re-tune the lead jointly with the notch under the same initial constraint (comparison 2), and add a lead plus low-pass baseline.
2. Develop and test a critical-frequency prediction that uses only the initial identification (for example, a richer parametric model or a band-coverage rule for the notch width).
3. Resolve the low-frequency offset between the two identifications.
4. Repeat at time scale 10 and with perturbed plants (Silva et al. 2020 use at least 20 perturbed runs per case).
5. Later: physical hybrid simulations of C1 and C2 on the degraded specimen.

## Appendix A. Design log

**Round 1 author decisions (2026-11-07).** Report both NCF margins as in vHS. Start by minimizing J1, C2 = C1 plus a notch. The notch uses only the initial identification, with the critical frequency from Paper 1 (peak amplification of the outer controller open loop as the specimen degrades). NCF formulation, controller and implementation follow vHS. Extra baselines maybe. Numerical only, time scale 1. Focus on J1–J3. Rewrite needed files into this folder.

**Round 2 author decisions (2026-11-07).** Fixed PID shape. Notch center at the Paper 1 peak for α = 0.5, depth 1/A, width from the delay budget τ_b = 1, 2, 4 ms. C1 by grid search on |J1| with stability and NCF ≥ 0.4. J1–J3 on raw measured displacement.

**Lead decisions (2026-11-07, delegated by the author).** PID gains scaled by κ = 1.586 so that the initial outer controller loop NCF is 0.59 (the Paper 2 gains P 0.09, I 9, D 9e-4 gave a 0.61 Hz crossover on the initial plant). Paper 1 prediction kept as specified and its error quantified by a notch-center sweep.

**Reviewer points carried forward (Astra and Sol, two rounds).** Isolate the notch (C1 against the same lead times the notch) and separately compare jointly optimized designs. Add lower-gain lead and lead plus low-pass baselines. Freeze the prediction before looking at the damaged plant. J1 delay in ms is 1000k/f_s (Silva Section 3.5). vHS filters dm at 20 Hz before J1–J3, which this study removes. vHS takes PID gains from the compensator file, so the gains are passed explicitly here. A positive NCF on a frequency grid is not a stability proof.
