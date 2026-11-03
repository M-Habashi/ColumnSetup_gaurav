# Paper 2 front matter: verified study contract

Research audit prepared 2026-11-03 against checkpoint `93c75c00`, manuscript version 177 dated 2026-11-03 03:27, and the current builder. This is a research report, not proposed manuscript prose. No manuscript, approved section, instruction file, or file under `main/` was changed. No MATLAB, Simulink, actuator, or Speedgoat run was performed. No children were used. Scite was not called because its quota is already known to be blocked until December 1.

## 1. Purpose, reader question, and contribution boundary

**Verified purpose:** experimentally examine the degradation-driven gain-amplification mechanism studied in Paper 1, and demonstrate an online monitoring and controller-adaptation framework in physical hybrid simulation. The main practical outcome is completing a nonlinear loading history that a fixed outer controller could not complete in the reported comparison.

**Reader question supported by the study:** can measured displacement signals support online assessment and adaptation of the outer controller as specimen behavior changes, including at frequencies poorly excited by the reference, and does the resulting implementation permit completion of the physical hybrid simulation?

**Contribution supported by the current evidence:** physical before/after plant identification, a three-branch displacement-based estimator, continuous scaling of the outer controller output, calibration against known frozen-time loop responses, and a fixed/adaptive physical-test comparison. This is an experimental extension of Paper 1 with implementation changes. It is not a new discovery of the NCF margin or of the degradation mechanism, and it is not experimental verification of Paper 1's controller-switching algorithm.

The central-contribution and research-question fields in `writing/md/paper2.md` remain placeholders. The statements above are extracted from the approved methods and results and the user's explicit Paper 1/Paper 2 relationship. They do not fill or modify those instruction fields.

### What belongs to Paper 1, and what Paper 2 adds

| Topic | Established in the actual Paper 1 original | Present Paper 2 evidence |
| --- | --- | --- |
| Degradation mechanism | Stiffness loss can amplify the outer-controller loop gain and erode robustness. The example's numerical-substructure critical delay misleadingly increases. This is system dependent, not universal. | Before/after physical identification associates anchorage damage and reduced stiffness with increased gain and a lower reported indicator, with little phase change. |
| Analytical results | SISO degradation boundary, specimen-dynamics sensitivity, and the separate-controller/plant NCF expression. | No new analytical degradation boundary is derived in v177. |
| Online information | A moving least-squares force/displacement stiffness estimate updates a parametric transfer-system model. | The evolving loop is estimated from reference displacement and measured actuator displacement, supported by an initial loop identification and a power reference. No online stiffness estimate is needed by this estimator. |
| Intervention | Transition between high-performance and high-robustness controllers. A common quadratic Lyapunov function establishes transition stability for the modeled systems. | One outer controller is scaled by adaptive factor λ, with separate reduction and recovery gains. No equivalent stability proof for this adaptive system appears in v177. |
| Demonstration | Four virtual RTHS cases of a modified three-story benchmark with a degrading Bouc–Wen specimen. | Eight numerical calibration cases plus physical identification and two physical hybrid simulations, one stopped and one completed. |
| Response comparison | Virtual specimen and numerical reference, with J1–J9. | A complete-frame computational reference uses a specimen model calibrated to the completed physical test's own force/displacement history. J1–J9 are adapted to the present interface. |

Paper 1 anchors: `writing/ref_papers/P01_Gomaa_online_stability/fulltext.txt`, Sections 2–7, especially lines 101–105, 289–329, 417–449, 481, 517–527, 531–553, and 585. Its conclusion explicitly states: “Experimental validation of the proposed framework is currently in progress”. Its Section 2 also mentions laboratory observations, so avoid the broader claim that Paper 1 had no experimental motivation or observations whatsoever. Its formal evaluation is virtual.

The saved original is the submitted author manuscript Rev1, not a verified published version. `writing/ref_papers/README.md` does not establish its publication year or DOI. The present bibliography's “in press” label is not independently established by the local original. Do not invent a year, DOI, or acceptance status in new front matter.

## 2. Verified mechanism and information flow

1. The numerical substructure calculates desired interface displacement d from ground acceleration and measured interface force f_m.
2. A phase-lead compensator produces reference u from d. It is outside the outer controller loop.
3. The outer controller C acts on u − y. The adaptive factor scales its output to form plant command v.
4. H maps v to measured actuator displacement y. It contains the transfer system and specimen. The transfer system accounts for the inner controller, servo-valve, hydraulic actuator, and control–structure interaction.
5. Measured y closes the outer controller loop. Measured force f_m closes the numerical substructure loop. Thus L = λ C H and T = Y/U = L/(1+L).
6. Stiffness loss can increase the response produced by a given control action. For the reported identified states, the primary observed change is gain amplification rather than additional phase lag. Reducing λ offsets that amplification. Recovery toward λ = 1 restores stronger corrective action when the indicator permits it.

This identifies the monitored loop precisely. It does not establish stability of every part of the coupled numerical/physical system from the outer-loop indicator alone. Do not say all time-delay indicators miss every instability, or that specimen damage always has a gain-only effect.

### Estimator and adaptive controller

| Component | Actual operation and purpose | Information required |
| --- | --- | --- |
| Direct identification b_id | Hann-window spectra, recursive spectral averaging, H1 closed-loop estimate, inversion L_hat = T_hat/(1−T_hat), and frequency smoothing. Estimates the changing loop where the reference excites it. | Windowed u and y, activity/noise threshold, coherence, and relative input energy. |
| Output-power inference b_pow | Compares output power against the initial power reference and fits a real amplification of the initial loop. A weighted fit at excited frequencies supplies a confirmation of loop increase. Confirmation blends the inferred amplification with one and sets its fusion share. | Measured y spectrum, initial loop L0, initial output-power reference, current λ, and identification evidence. |
| Initial-state prior b_0 | Evaluates the initial loop after current λ scaling. Supplies a default where current evidence is weak. | Prior experimentally identified L0 and λ. |
| Per-frequency fusion | Combines branch indicator values using w_id, (1−w_id)c, and (1−w_id)(1−c), then reduces over the evaluated band. | All three branches. Convex weighting does not itself establish a conservative bound on the actual physical margin. |
| Adaptive controller | Negative indicator error reduces λ exponentially. Positive error permits a slower recovery, clipped to [0.2, 1]. | Reported b_OSI, target 0.4, reduction gain 0.625, recovery gain 0.20. |

Sampling is 2048 Hz. The estimator uses 0.5 s windows and updates every 0.125 s, which is 8 updates/s. Do not claim a new spectral margin estimate is calculated 2048 times/s. The numerical calibration estimator uses 2 Hz bins from 2 to 80 Hz and omits 58–62 Hz. Its true-loop sweep uses 0.25 Hz spacing over the same retained band.

“No online stiffness estimate” is supported. “Model-free”, “no identification”, “no calibration”, and unqualified “reference-free” are not. The monitor does not require a complete-structure reference displacement response, but it uses prior plant/loop information and an initial power reference. The overall hybrid simulation also requires measured force and a numerical model. Do not turn the monitor's two displacement inputs into a claim that the entire experiment uses no force measurement.

Locators: builder lines 129–163, 209–409, Table 1 at 480–495. `main/paper2_bench/paper_osi.m` and `main/paper2_bench/run_paper_benchmark.m` supply the numerical implementation.

## 3. Important formulation finding: separate H and λC versus chordal distance

**There is a real inconsistency between the writing instructions and v177.** The context and frozen introduction workflow require retaining separate H(s,k) and λC(s) in the NCF definition. However, the current builder, the actual saved v177 article, Figure 3's generator, and the saved calibration computations use the loop-only chordal expression. It would be inaccurate to report that v177 already implements the required separate-factor definition.

Paper 1 Equation (37), verified against both its text and native DOCX equation, gives the SISO separate-factor expression. In Paper 2 notation its frequency-dependent value is

\[
\frac{|1+\lambda C(j\omega)H(j\omega,k)|}
{\sqrt{1+|H(j\omega,k)|^2}\sqrt{1+|\lambda C(j\omega)|^2}}.
\]

The generalized margin is its infimum for a stabilizing interconnection, with the usual internal-stability conditions. By contrast, builder Equation (1) and the actual benchmark use

\[
\chi(\omega)=\frac{|1+L(j\omega)|}{\sqrt{2(1+|L(j\omega)|^2)}}.
\]

The two denominators are generally different. Keeping H and C in the block diagram or writing L = λCH does not make the second expression the first. Paper 1 also explicitly distinguishes its generalized margin from its scaled loop-only expression in Equation (38). That scaled expression has denominator 1+|L| and is not the current chordal expression either.

**Direct source locators:**

- Current builder lines 106–112, `E("chi", ...)`, Equation (1), and lines 214–217, `E("bncf", ...)`, Equation (4).
- Actual saved v177: HTML nodes `eq1` and `eq4` in `writing/.agent/manuscript2_journal_versions.js`. Parsed v177 independently of the builder to confirm the same definition.
- `main/paper2_bench/make_paper_figures.m:25`: `chord = @(l) abs(1 + l)./sqrt(2*(1 + abs(l).^2))`.
- `main/paper2_bench/paper_osi.m:246`: the `chordal` function used by all three branches.
- `main/paper2_bench/run_paper_benchmark.m:114`: the independently computed calibration “true margin” uses the same chordal expression.
- `main/control_and_HS/b_system_id/id_utils/custom_stability_margins.m:5`: the source comments explicitly identify its loop-only factorization assumption.
- Paper 1 original Section 4, Equations (32)–(40), `fulltext.txt:289–329`. The native DOCX bookmarks `eq_37` and `eq_38` confirm the radicals and distinct denominators lost in plain-text extraction.

**Constraint on new opening claims:** do not silently relabel existing numerical values as separate-factor NCF results. Do not claim that Paper 1's gain/phase guarantees transfer unchanged to the implemented indicator or to its fused estimate. State a target adopted from Paper 1 as a practical target, not a proven experimental safety boundary. Do not introduce a capped-margin formulation. No redesign or approved-section rewrite is proposed here.

The physical result that the adaptive test completed remains observable regardless of this nomenclature issue. Exact quantitative claims about the separate-factor NCF margin remain unresolved by the current v177 evidence.

## 4. Exact evaluation and supported numerical results

### A. Physical before/after identification, not a hybrid simulation

The steel column is anchored to a concrete block by four anchors and driven laterally by a 10 kip MTS actuator. Its internal LVDT measures actuator displacement. White-noise excitation up to 80 Hz is used before and after intentionally cracking the concrete around the anchors. There is no numerical substructure or force-feedback loop in these identification tests.

The actual endpoint MAT metadata gives k0 = 7,200,643.7835 N/m and kd = 5,380,758.0546 N/m, supporting the manuscript's rounded 7.20 and 5.38 MN/m and approximately 25% loss. Both endpoint records store the same outer PID settings: P = 0.15, I = 20, D = 0.0015, derivative filter N = 512, and dt = 1/2048 s.

The manuscript reports approximately 2.4-fold loop-gain amplification with little phase change. Its reported chordal minimum changes from about 0.59 at 35 Hz to 0.34 at 39 Hz. Saved calibration responses independently give endpoint minima 0.58795 and 0.34385. These are physically identified model results, not direct instantaneous margin measurements during the nonlinear hybrid test.

The identified endpoint metadata also contains different equivalent mass and damping estimates: about 44.14 versus 54.88 kg and 34.31 versus 995.88 N·s/m. The fitted transfer functions differ in order as well. This is not evidence that physical mass changed. It means the fitted endpoint comparison is not a controlled stiffness-only parameter perturbation. Attribute the observed dynamics to the damaged-state comparison and avoid claiming that an isolated 25% stiffness change mathematically determines a universal 2.4 gain multiplier.

Sources: builder Section 2.2–2.3, Figure 3. `main/saved_results/exp_tf/tf_sp1_7000_20260627_210411.mat` and `tf_sp1_5000_20260627_233333.mat`, fields `model_metadata.selected_specimen`, `pid_values`, `H_dc_dm_fit_info`, and `parametric_identification`. MATLAB transfer-function objects were not re-evaluated in this audit.

### B. Eight numerical calibration cases

Each 120 s case combines sudden or gradual output mixing of the two identified plants, wideband excitation up to 80 Hz or narrowband excitation up to 10 Hz, and fixed or active adaptation. The noise reference has 0.15 mm RMS. Added displacement noise has 0.05 mm standard deviation. Both plants receive the same command and their outputs are mixed using δ. This is not a specimen of an intermediate physical stiffness or a nonlinear damage simulation.

Sudden mixing is active from 40 to 80 s. Gradual mixing increases from 20 to 50 s and decreases from 70 to 100 s. Paired fixed/adaptive cases share reference and noise records. The “true margin” is computed from the instantaneous frozen mixture, not a stability theorem for the time-varying transition. Metrics exclude the first 5 s.

The following values were read from the actual saved `R.cases` arrays in both the main checkout and paper worktree MAT files. Counts below 0.4 were independently calculated from `b_true` at the 0.125 s update interval. They reproduce the approved prose after rounding.

| Case | History / excitation | Adaptive | Mean absolute indicator error | Time below 0.4, s | Saved percentage below 0.38 |
| --- | --- | --- | --- | --- | --- |
| 1 | Sudden / wideband | No | 0.014146 | 40.000 | 34.7826% |
| 2 | Gradual / wideband | No | 0.014325 | 33.875 | 25.1087% |
| 3 | Sudden / narrowband | No | 0.017027 | 40.000 | 34.7826% |
| 4 | Gradual / narrowband | No | 0.031945 | 33.875 | 25.1087% |
| 5 | Sudden / wideband | Yes | 0.014406 | 11.000 | 1.5217% |
| 6 | Gradual / wideband | Yes | 0.015148 | 4.750 | 0.0000% |
| 7 | Sudden / narrowband | Yes | 0.022335 | 5.000 | 3.5870% |
| 8 | Gradual / narrowband | Yes | 0.037062 | 3.000 | 0.9783% |

For sudden damage, time below the 0.4 target falls from 40.0 s to 11.0 s under wideband excitation and 5.0 s under narrowband excitation. For gradual damage it falls from 33.9 s to 4.8 and 3.0 s, respectively. It does not vanish. Initial sudden-damage minima still reach about 0.344 before adaptation responds. The comparison demonstrates reduction in exposure below a target, not guaranteed maintenance above it.

**Metric-provenance caution:** the current manuscript defines its unsafe count at 0.4. The runner's saved `c.unsafe` uses `target−0.02`, which is 0.38. The two rightmost columns therefore answer different questions. Do not quote saved unsafe percentages as percentages below 0.4. The manuscript's below-0.4 times are supported directly by the arrays. Likewise, the claim that tuning minimized the exact presently printed below-0.4 objective is not established merely by loading this runner, which scores at 0.38. No approved text is changed here.

Sources: `main/paper2_bench/run_paper_benchmark.m:19–125`, `main/paper2_bench/paper_benchmark_target_040.mat`, and matching `writing/.agent/worktree/main/paper2_bench/paper_benchmark_target_040.mat`. Builder Section 3.2, Figures 6–7, Tables 1–2. The saved estimator reports its second-smallest bin rather than the manuscript minimum. This is an already accepted paper/code difference, recorded here for provenance and not raised as a revision request. The other accepted differences in `paper2.md` are also left untouched.

### C. Two physical hybrid simulations

The reference structure is a three-story, three-bay steel frame. The specimen represents the lower approximately 1 m of an exterior first-story column. A single actuator controls lateral interface displacement. The numerical substructure contains the remaining frame. The north–south 1940 El Centro record is slowed by a factor of 10. Times below are measured from the start of shaking, not the beginning of logging.

| Quantity | Fixed outer controller | Adaptive outer controller | Meaning |
| --- | --- | --- | --- |
| Test outcome | Stopped about 4.7 s after shaking began | Planned loading completed | Central physical comparison |
| Oscillation | Growing response begins about 4.3 s | No growing oscillation reported | Observed behavior, not a formal general stability proof |
| Desired displacement peak | 15.6 mm | 12.2 mm | Numerically calculated d, not measured specimen displacement |
| Command peak | 9.2 mm | Not needed for abstract | Controller command v |
| Measured displacement at fixed-test onset | About 1.5 mm | Softening occurs over a similar displacement scale | Association with damage, not identical quantified damage histories |
| Peak measured force | Not required for the current comparison | 13.3 kN | Measured f_m |
| Adaptive factor | Fixed at one | Approximately 0.24–1.0 | Observed controller scaling |
| Later recovery | Not applicable | About 0.92 as response dies out near 300 s | Do not call 300 s the complete record duration |

The adaptive-test force/displacement response has about 3.4 kN/mm stiffness within ±1 mm and about 1.4 kN/mm beyond ±2.5 mm. Some stiffness is regained near the initial position. Do not identify that effect as pinching or assume it proves reversal of permanent anchorage damage. These stiffnesses belong to the physical hybrid-test specimen, not to the 7.20/5.38 MN/m endpoint-identification pair.

Physical peak values and onset/stop observations are verified as v177 reported results and traced to the actual plotting inputs. They were not independently recomputed from the two large v7.3 raw test files in this research audit. The installed Python lacks the HDF5 reader, and no new package or MATLAB execution was used to obtain redundant measurements.

Sources: builder Section 4.1–4.4, Figures 8–11, lines 539–565. Raw inputs: `main/saved_results/tests/20260731/instability.mat` and `main/saved_results/tests/sp2_or/SP2_HS.mat`. Current figure source: `writing/.agent/worktree/main/paper2_bench/make_hs_figures.m`, which loads those exact files and derives earthquake onset from the pause flag plus the scaled initial zero-acceleration segment.

### D. Completed-test response accuracy and reference provenance

The complete-frame reference uses a **nondegrading Bouc–Wen base connection**, with elastic column compliance in series, plus an identified specimen mass and an effective viscous coefficient. Parameters are fitted to the completed adaptive test's measured force/displacement history. Fitting uses baseline correction, a 10 Hz zero-phase low-pass filter, and 64 Hz samples. The parameters are fixed before J1–J9 are calculated. No J criterion enters the fitting objective.

This is a same-record calibrated computational reference. It is not an independent whole-frame experiment, a held-out specimen validation, or a model calibrated on the failed fixed-controller test. Absence of energy-dependent degradation in the selected reference model does not mean the physical anchorage stayed undamaged.

| Result | Exact saved value | Abstract-use assessment |
| --- | --- | --- |
| Force-model RMSE at 2048 Hz | 0.269540 kN | Fit quality, not independent validation |
| Force-model R² at 2048 Hz | 0.990952 | Same-record fit quality |
| Actuator delay J1 | 93.261719 ms | Substantial tracking lag |
| RMS actuator tracking error J2 | 47.309030% | Do not claim high-precision actuator tracking |
| Peak actuator tracking error J3 | 76.834763% | Same caution |
| Floor RMS errors J4–J6 | 14.094696%, 13.947601%, 14.144540% | Can report 13.95–14.14% against the calibrated reference |
| Floor peak errors J7–J9 | 12.317225%, 10.255923%, 9.966579% | Can report 9.97–12.32% against that reference |
| Floor correlations | 0.991499, 0.991142, 0.990782 | Approximately 0.991–0.992, not proof of low absolute error |
| Comparison window | 0–373.397461 s | Effective post-earthquake comparison time |

J2 and J3 compare measured interface displacement y with desired displacement d. J4–J9 compare **numerical-substructure** floor responses with reference floor responses at all three floors. The LVDT is at an interior column interface, not at floor 1. There are no measured physical floor 2 or floor 3 responses. No response shifting or lag compensation is used in these error calculations.

The fitted shape exponent is at its lower bound near one and the shape ratio is near its lower search bound. Much of the observed loop width is represented by the fitted viscous term. Avoid a claim that the fit uniquely identifies a physical damping mechanism. The stored documentation supports its use as an effective representation of this loading history.

Sources: builder Section 4.5, Tables 3–4, Figures 12–13. `writing/.agent/worktree/main/paper2_bench/boucwen/output/boucwen_summary.json`, `comparison_metrics.csv`, `boucwen_parameters.csv`, and `boucwen/REPRODUCTION.txt`. Formulation and metric computation checked in `boucwen/run_boucwen_comparison.m`, especially fitting lines 19–97, native-grid evaluation around lines 100–129, and comparison calculations around lines 139–179. The JSON names the same calibration and comparison source and states the selection basis explicitly.

## 5. Scientific limits that constrain the abstract and introduction

These are claim constraints, not requests to rewrite approved Sections 2–4 or Appendix A.

1. **NCF identity is unresolved in the current source.** Separate-factor NCF instructions and actual chordal computations disagree. The existing 0.59/0.34 values must not be presented as newly verified separate-factor values.
2. **A low positive indicator is not an observed instability boundary.** Crossing the practical 0.4 target means reduced indicated robustness. The identification endpoints remain positive, and the calibration does not show instability in every below-target interval.
3. **The physical tests do not provide an independently known instantaneous margin.** Numerical frozen-plant truth is available for calibration. The physical evidence is identification trends, nonlinear specimen response, logged adaptation, and completion versus stoppage. No quantified warning lead time or true-margin bound throughout the nonlinear test is established.
4. **The intervention changed from Paper 1.** Its Lyapunov switching guarantee does not establish stability of the present nonlinear, time-varying, measurement-driven adaptive controller. No formal stability or optimality proof for it is in v177.
5. **Estimator confidence is conditional.** Appendix A states that force feedback through the numerical substructure can correlate disturbance and u, biasing H1 identification even at high coherence. High coherence is not sufficient proof of an unbiased estimate.
6. **Power inference needs a sufficiently stationary disturbance reference.** Input-content changes, disturbance-level changes, or sensor-noise changes can alter the ratio without a corresponding loss of stability. Real gain fitting does not identify an arbitrary phase change. Inference at unexcited bins relies on this structure and the initial loop, not on full direct observability.
7. **Band coverage is finite.** Frequencies outside Ω, and rejected bins inside the nominal band, are not assessed. No all-frequency or MIMO experimental claim is supported. The reference frame has multiple DOFs but only one actuator/interface control channel.
8. **Calibration is not held-out validation.** The eight cases provide parameter calibration and numerical checks. They do not alone establish cross-specimen, cross-laboratory, cross-record, or all-seed performance. Supplementary code-bridge studies already document difficult unseen-seed and drive–idle–drive cases. Do not claim unconditional damage memory through idle intervals or universal narrowband safety.
9. **Experimental causality is bounded.** The fixed and adaptive tests use the same prescribed ground motion, but there is no reported randomized/repeated campaign or proof of identical damage histories. The growing desired/command response with a much smaller measured response does not, by itself, isolate every unstable mode to the outer controller loop. The identification study supplies additional evidence for the proposed mechanism.
10. **Tracking and completion are distinct outcomes.** Completion is directly demonstrated. Actuator RMS and peak errors are 47.3% and 76.8%. Floor-response agreement is better, against a same-record calibrated reference. Avoid a blanket assertion of accurate actuator tracking, negligible lag, or experimentally proven optimal tracking.
11. **Execution scope must remain explicit.** The physical algorithm is sampled at 2048 Hz with 8 Hz estimator updates. The earthquake is slowed tenfold. Do not claim full-rate reproduction of the original earthquake, generalized rate-dependent validation, measured execution-deadline margins, or absence of overruns without additional evidence.
12. **Literature priority is not established by this study audit.** Existing online and force/energy-based indicators must be credited from their actual originals. Paper 1's summaries of competitors are leads, not verified evidence that those methods cannot address a given need. This report does not establish a first-ever monitoring or adaptation claim.

Appendix A is in builder lines 617–626 and v177 node `appA`. Supplementary diagnostic locator: `main/paper2_bench/paper_code_bridge_findings.txt`, sections “Unseen results” and “Idle tests”. Those studies test named implementation alternatives and use a 0.38 threshold. Their outcomes must not be silently substituted for the current manuscript's eight-case results.

## 6. What the abstract should emphasize and avoid

Recommended factual sequence, to be turned into prose by the writer:

1. Explain the practical problem: specimen changes can erode outer-controller robustness and interrupt a physical hybrid simulation.
2. Attribute the gain-amplification mechanism and original NCF-based monitoring/switching framework to Paper 1, while identifying physical verification as the present purpose.
3. State the implementation contribution: measured displacement-based loop estimation with three evidence branches, supported by prior identification, coupled to continuous controller-output scaling without online stiffness estimation.
4. State the evaluation honestly: before/after physical identification, eight numerical calibration cases, and a fixed/adaptive pair of single-actuator hybrid tests of a three-story frame under a tenfold slowed earthquake.
5. Lead the physical result with the stopped-versus-completed comparison. Approximately 4.7 s is the fixed test's stopping time, not a lead-time performance metric.
6. Include a bounded accuracy result if space permits: floor RMS errors 13.95–14.14% against a hysteresis-calibrated full-frame reference. Label that reference. Do not leave the reader to infer independent physical validation.
7. End with the demonstrated experimental capability, without a universal guarantee, priority assertion, or optimality claim.

**Most useful abstract numbers:** 25% endpoint stiffness loss and approximately 2.4-fold gain amplification as experimentally identified trends, fixed-test termination at about 4.7 s versus completed adaptive loading, and 13.95–14.14% floor RMS errors against the calibrated reference. Use two or three of these facts rather than a list of all settings. The 0.59-to-0.34 indicator values are formula-sensitive and should not be promoted as separate-factor NCF results until the identified mismatch is resolved. The adaptive λ range 0.24–1.0 and peak force 13.3 kN are optional experimental scale indicators, not essential headline results.

Avoid: first online stability indicator, first recognition of degradation-driven instability, a new NCF theory, model-free monitoring, no force sensors, guaranteed 0.4 margin throughout the test, guaranteed safety, a proved stable adaptive controller, maximized/optimal tracking, independent reference validation, negligible tracking error, comprehensive experimental validation, full-rate earthquake reproduction, and unconditional idle-memory retention.

For rhetorical benchmarking, Paper 1's actual abstract offers the useful progression of practical barrier → assessed mechanism → indicator and intervention → precisely named evaluation → observed outcome. Reuse those paragraph functions, not its sentences, virtual-test results, or Lyapunov guarantee. The `ref_papers` collection is a writing benchmark archive, not by itself evidence of an exhaustive current literature search.

## 7. Compact claim-source ledger

| Claim ID | Claim available to front-matter writer | Primary locator | Status |
| --- | --- | --- | --- |
| C1 | Paper 1 analyzed degradation-driven outer-loop gain amplification and demonstrated NCF monitoring with controller switching virtually | P01 fulltext Sections 2, 4–7, Equations 37, 64–66, 77–78, Figures 14–16 | Original body verified, including native Equation 37 |
| C2 | Physical damaged-state stiffness falls from 7.20 to 5.38 MN/m with common stored PID gains | Endpoint MAT `model_metadata.selected_specimen.k` and `pid_values`, builder Section 2.3 | Numeric metadata independently read |
| C3 | Identified loop gain increases approximately 2.4 with little phase change | Builder Section 2.3 and Figure 3 generator | Approved reported result, not a universal stiffness/gain relation |
| C4 | Existing reported indicator decreases approximately 0.59 to 0.34 | Builder Equations 1, 4, Figure 3, saved `R.cases.b_true` | Chordal values verified, separate-factor interpretation unresolved |
| C5 | Three displacement-based evidence branches support adaptive scaling without online stiffness identification | Builder Section 3.1, `paper_osi.m` | Method verified, no model-free or formal-safety claim |
| C6 | Numerical target-exposure times decrease under adaptation for both bandwidths/histories | Saved target-040 MAT `R.cases.tc` and `b_true`, runner 114–125 | Counts independently recomputed at 0.4 |
| C7 | Fixed hybrid test stopped about 4.7 s and adaptive test completed | v177 Sections 4.3–4.4, Figures 9–10, figure generator and exact raw test paths | Approved reported physical result, raw v7.3 peaks not recomputed here |
| C8 | Completed nonlinear test has λ about 0.24–1 and force peak 13.3 kN | v177 Section 4.4 and Figure 10 | Approved reported physical result |
| C9 | Floor RMS errors are 13.95–14.14% and tracking RMS error is 47.31% | v177 Table 4, worktree `boucwen_summary.json`, `comparison_metrics.csv`, reference script | Numeric exports and calculation definitions verified |
| C10 | Reference model was fitted to the completed test and then frozen before J calculation | JSON source fields and selection basis, `REPRODUCTION.txt`, `run_boucwen_comparison.m` | Same-record calibration verified, independent validation excluded |
| C11 | Monitoring has disturbance, real-gain, and finite-band assumptions | v177 Appendix A, estimator formulas | Explicit approved limitations |

## 8. Completion and exact unresolved needs

**Study-contract completion:** complete for the requested research role. The physical purpose, mechanism, information flow, calibration design, physical evaluation, reference provenance, numeric results, and Paper 1/Paper 2 contribution boundary are identified with source locations.

**Central evidence coverage:** adequate for a bounded experimental-verification abstract and introduction. Not sufficient to certify the currently instructed separate-factor NCF interpretation of the existing reported values, universal stability, exhaustive literature novelty, or independent reference validation.

The exact material issue for the main writer is the separate-factor instruction versus current v177/chordal evidence mismatch. This audit does not require reopening approved sections or redesigning the method. New opening language must not bridge that mismatch by assertion. Paper 1 publication metadata and any first/only/superior literature claims require separate original-source verification if used.

Research integrity notes: local complete originals were used instead of blocked Scite calls. No new literature discovery or current-coverage search is claimed. Numerical recalculation in this report is limited to saved calibration-array statistics. Physical metrics and reference results are attributed at the verification level stated above.
