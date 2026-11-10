# Scene timings

Total 117.4 s, 30 fps, 3522 frames. Scene transitions fade through the background (0.6 s out, 0.6 s in; end card fades to black). Times in seconds of the final mp4.

| # | Scene | Start | End | Caption(s) |
| --- | --- | --- | --- | --- |
| 1 | title | 0.0 | 5.0 | "Lead–notch delay compensation for degrading specimens" |
| 2 | setup | 5.0 | 21.4 | "Two loops: outer controller loop inside the numerical substructure loop" / "The delay compensator is tuned on the initial specimen and kept constant" |
| 3 | problem | 21.4 | 33.9 | "Anchorage damage softens the column specimen" / "Damage amplifies the loop where the lead has its largest gain" |
| 4 | consequence | 33.9 | 43.9 | "Lead alone diverges on the damaged specimen" |
| 5 | idea | 43.9 | 56.4 | "A notch cuts gain where damage amplifies the loop" / "C2 lead re-tuned to keep the same initial delay" |
| 6 | compensated_loop | 56.4 | 81.4 | "Outer loop alone: 81.5 ms delay on the initial specimen" / "Each side adds its compensator G" / "G × $\mathregular{H_{cl}}$: about 31 ms delay on both sides" / "After damage: lead diverges, lead + notch stays stable" |
| 7 | result_frequency | 81.4 | 88.9 | "Lead + notch lowers the damaged peak gain" |
| 8 | result_time | 88.9 | 98.9 | "Same damaged test: lead + notch stays stable to the end" |
| 9 | metrics | 98.9 | 113.9 | "Initial specimen: both designs have about 31 ms delay" / "After damage, only lead + notch completes the test" |
| 10 | end | 113.9 | 117.4 |  |

## Caption check (rule: at most 12 words, at least 48 px font, legible at least 1.5 s + 0.3 s per word)

Legible = fully faded in, before fade-out. Width in px at 48 px (wrapped to two lines above 1580 px).

| Scene | Text | Words | Legible from-to (s) | Legible (s) | Needed (s) | Lines | OK |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Lead–notch delay compensation for degrading specimens | 6 | 0.8-4.4 | 3.6 | 3.3 | 1 | yes |
| 2 | Two loops: outer controller loop inside the numerical substructure loop | 10 | 8.0-14.6 | 6.6 | 4.5 | 1 | yes |
| 2 | The delay compensator is tuned on the initial specimen and kept constant | 12 | 15.4-20.8 | 5.4 | 5.1 | 1 | yes |
| 3 | Anchorage damage softens the column specimen | 6 | 23.6-27.4 | 3.8 | 3.3 | 1 | yes |
| 3 | Damage amplifies the loop where the lead has its largest gain | 11 | 28.2-33.3 | 5.1 | 4.8 | 1 | yes |
| 4 | Lead alone diverges on the damaged specimen | 7 | 37.5-43.3 | 5.8 | 3.6 | 1 | yes |
| 5 | A notch cuts gain where damage amplifies the loop | 9 | 45.3-50.3 | 5.0 | 4.2 | 1 | yes |
| 5 | C2 lead re-tuned to keep the same initial delay | 9 | 51.1-55.8 | 4.7 | 4.2 | 1 | yes |
| 6 | Outer loop alone: 81.5 ms delay on the initial specimen | 10 | 57.2-61.8 | 4.6 | 4.5 | 1 | yes |
| 6 | Each side adds its compensator G | 6 | 62.6-66.0 | 3.4 | 3.3 | 1 | yes |
| 6 | G × $\mathregular{H_{cl}}$: about 31 ms delay on both sides | 10 | 66.8-72.0 | 5.2 | 4.5 | 1 | yes |
| 6 | After damage: lead diverges, lead + notch stays stable | 9 | 72.8-80.8 | 8.0 | 4.2 | 1 | yes |
| 7 | Lead + notch lowers the damaged peak gain | 8 | 82.7-88.3 | 5.6 | 3.9 | 1 | yes |
| 8 | Same damaged test: lead + notch stays stable to the end | 11 | 90.2-98.3 | 8.1 | 4.8 | 1 | yes |
| 9 | Initial specimen: both designs have about 31 ms delay | 9 | 99.9-105.3 | 5.4 | 4.2 | 1 | yes |
| 9 | After damage, only lead + notch completes the test | 9 | 106.1-113.3 | 7.2 | 4.2 | 1 | yes |

## Sound cues (global time, s)

0.4 swell, 5.0 whoosh, 5.3 pop, 5.8 pop, 6.2 pop, 6.7 pop, 7.1 pop, 7.8 draw, 8.8 pulse, 11.6 draw, 13.0 draw, 14.2 pulse, 18.4 tick, 21.4 whoosh, 23.8 crack, 25.3 swell_low, 28.2 draw, 33.9 whoosh, 36.5 zoom, 37.7 rise, 40.7 impact, 43.9 whoosh, 44.7 tick, 45.7 notch, 47.9 tick, 48.5 pop, 49.3 pop, 56.4 whoosh, 57.0 draw, 58.8 tick, 62.4 draw, 66.6 pop, 67.2 draw, 69.0 ticks, 72.6 crack, 75.4 swell_low, 76.9 tick, 77.8 thud, 78.7 ticks, 81.4 whoosh, 82.0 draw, 83.7 draw, 85.4 tick, 86.1 down, 88.9 whoosh, 89.5 draw, 92.0 chime, 93.2 zoom, 98.9 whoosh, 99.7 ticks, 100.7 tick, 100.9 ticks, 102.1 ticks, 103.3 ticks, 104.3 draw, 105.9 crack, 107.1 ticks, 109.5 thud

Music ducked by 6 dB from 37.3 to 42.1 s (divergence).

## Data sources

All curves and numbers: `assets/video_data.mat`, exported by `writing_paper3/code/p3_video_data.m` (same designs and computations as `p3_present.m`: C1 = design.mat G1, C2 = gentle.mat C2_tf{3}; metrics from results.mat gentle.table rows "C1" and "C2 tau_b 4 ms gentle"; Pareto as pres4).

- S3: |H_cl| initial and damaged, |G| of C1 (dB). Stiffness 7.20 to 5.38 MN/m from sp1_7000/sp1_5000.
- S4: C1 damaged run, its own d_n and d_m, up to |d_m| > 5 mm at 6.809 s.
- S5: |G| of C1 and C2, notch center 30.35 Hz and delay 2(zeta_p - zeta_z)/omega_n = 4.0 ms.
- S6: H_cl, G, G H_cl initial and damaged (dB) for C1 and C2 (G H_cl = G * H_cl checked); readouts: C0 (H_cl alone, initial) J1 81.54 ms and NCF 0.312 from md/results_table.md, C1/C2 from the metrics struct.
- S7: |G H_cl| damaged, peaks (maximum over the plotted 0.5-100 Hz) C1 12.53 dB at 37.8 Hz, C2 8.30 dB at 40.5 Hz.
- S8: damaged runs. The desired d_n shown is the C2 run d_n, as in pres2 (the C1 run d_n departs from it after about 6.5 s because the loop is diverging).
- S9: initial bars, then damaged (C2 morphs, C1 diverged) with the initial bars as ghosts. J1 (2 decimals), J2 and J3 (1 decimal), numerical substructure loop NCF (3 decimals).
- S2: block diagram after Paper 1 Figs. 1-2: numerical substructure loop (f_m) around H_cl; H_cl = outer controller loop with C_out, actuator (inner loop controller + servo-valve) and specimen.
