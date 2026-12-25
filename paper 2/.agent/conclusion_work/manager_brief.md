# Manager Brief — Section 5: Conclusions (Paper 2)

## Location and preceding text (verbatim)

Section 5 (`5 Conclusions`) sits immediately after the closing paragraph and Figure 14 of Section 4.4 (*Comparison with the reference structure*), and is the final body section of the manuscript (do **not** mention or refer to any appendix anywhere in the text).

**Preceding paragraph (end of Section 4.4, verbatim):**
> In Table 4, the actuator tracking criteria ($J_1$–$J_3$) reflect the temporary tracking lag and peak attenuation introduced when the adaptive controller lowers $\lambda$ to preserve stability during specimen softening, as seen in Figure 11. Figure 14 compares the floor displacements of the hybrid simulation (solid blue line) with those of the reference structure (dashed green line). The three subplots show the first, second and third floors. Despite the local actuator tracking compromise, the hybrid simulation follows the reference response over the whole record. The normalized RMS errors are about 14% at all three floors, and the peak errors range from 10% to 12%. The hybrid simulation completed with the adaptive outer controller therefore agrees with a reference structure that includes the measured nonlinear behavior of the specimen.

*(Followed by Figure 14: Floor displacements of the hybrid simulation with the adaptive outer controller and of the reference structure.)*

## Reader question

Having just seen the completed adaptive hybrid simulation agree with the nonlinear reference structure, the reader asks: **What did this study establish experimentally about degradation-induced outer-loop instability and online NCF adaptive control, what practical tradeoff and boundaries apply, and what does this enable for future hybrid simulations?**

## Verified facts from the manuscript (v244 — use only these verified figures/claims)

1. **Study aims & gap (Section 1.1–1.2):**
   - Paper 1 (Gomaa et al.) demonstrated numerically in virtual hybrid simulations that specimen stiffness degradation amplifies outer-loop gain and lowers the NCF margin, and proposed NCF OSI using an online stiffness estimate and controller switching.
   - This paper extends those virtual findings to physical hybrid simulation with three contributions: (a) experimental verification of gain amplification under anchorage damage, (b) online experimental implementation of the NCF OSI without an online stiffness estimate, and (c) continuous real-time scaling of the outer controller output by $\lambda$.
2. **Experimental verification of gain amplification (Section 2):**
   - Specimen: steel column anchored to a concrete block with four Hilti anchors, driven by a 10 kip MTS actuator at 2048 Hz.
   - Initial lateral stiffness $k_0 = 7.20\text{ MN/m}$ fell to $5.38\text{ MN/m}$ ($0.75\,k_0$, a 25% stiffness loss) after anchorage cracking.
   - Under the same PID outer controller $C(s)$, this 25% stiffness loss multiplied the open-loop gain by about 2.4 with little phase change, reducing the NCF margin from 0.59 at 35 Hz to 0.34 at 39 Hz, below the 0.4 guideline.
3. **Online NCF OSI framework & calibration (Section 3):**
   - Evaluates the NCF margin online from reference $u(t)$ and measured actuator displacement $y(t)$ without requiring an online stiffness estimate, fusing three per-frequency branches: direct identification ($b_{\mathrm{id}}$), output-power inference ($b_{\mathrm{pow}}$), and initial-state prior ($b_0$).
   - Continuously updates the adaptive factor $\lambda \in [\lambda_{\mathrm{min}}, 1]$ (with $\lambda_{\mathrm{min}} = 0.20$) toward a predefined target margin ($b_{\mathrm{tar}} = 0.40$), using a smaller recovery gain ($\kappa_{\mathrm{rec}}$) than reduction gain ($\kappa_{\mathrm{red}}$).
   - Numerical calibration over eight wideband (up to 80 Hz) and narrowband (up to 10 Hz) cases with sudden and gradual damage/recovery reduced unsafe time from 40.0 s to 11.0 s (wideband) and 5.0 s (narrowband) under sudden damage, and from 33.9 s to 4.8 s and 3.0 s under gradual damage.
4. **Physical hybrid simulations & reference comparison (Section 4):**
   - Three-story, three-bay steel moment frame (3 m bays, 2.1 m story height) with bottom 1 m of right exterior first-story column as physical substructure; the 2.1 m story height was designed so the dominant first mode places the zero-moment point at the 1 m interface despite joint rotations ($\theta_1$–$\theta_{12}$) and base rotational stiffness, enabling realistic single-actuator testing without rotational actuation.
   - Ground motion: 1940 El Centro N–S component slowed by a time scale factor of 10; $b_{\mathrm{tar}} = 0.4$.
   - Test 1 (fixed outer controller, $\lambda=1$): oscillation grew from about 4.3 s (desired displacement reached 15.6 mm), $b_{\mathrm{OSI}}$ dropped below 0.4 at 4.39 s and reached 0.06 at 4.47 s ($y \approx 1.5\text{ mm}$), forcing manual stop at about 4.7 s.
   - Test 2 (adaptive outer controller): $\lambda$ varied between 0.24 and 1.0 as specimen stiffness softened beyond ±1.5 mm (from ~3.4 kN/mm within ±1 mm to ~1.4 kN/mm beyond ±1.5 mm) and recovered near the initial position; desired displacement reached 12.2 mm without growing oscillations, and the full earthquake record was completed safely.
   - Stability–tracking tradeoff (Figure 11 & Table 4): lowering $\lambda$ during softening temporarily introduces actuator tracking lag and peak attenuation ($J_1 = 93.3\text{ ms}$, $J_2 = 47.3\%$, $J_3 = 76.8\%$), yet global floor responses still closely match the calibrated Bouc–Wen nonlinear reference frame (RMS force fit error 0.27 kN, $R^2=0.99$; floor RMS errors about 14% and peak errors 10%–12%).

## Known limits (honest scope boundaries — do NOT mention "Appendix A")

- Validated on a single-actuator experimental setup under a time-scaled (factor of 10) earthquake record rather than unscaled real-time or multi-actuator tests.
- Calibration used linear combinations of two identified plants without nonlinear hysteresis, so parameters may require adjustment for other specimens or testbeds.
- Output-power inference models a real gain amplification (capturing loop magnitude growth rather than phase shifts) and assumes quiet-window reference noise characteristics remain representative; frequencies outside the analysis band $\Omega$ are not evaluated.

## Benchmark comparison guidance (10 primary reference papers)

Read `writing/.agent/conclusion_work/benchmark_conclusions.md` before drafting. Across the 10 primary benchmark papers (P01–P09, P11 — especially the six Dyke-coauthored papers P01–P04, P08–P09 and the online stability paper P07):
- Typical length: **~240–320 words**, **2–3 connected prose paragraphs** (no bullet lists; 9 of 10 use pure connected prose).
- Typical arc: (1) what was established and key quantitative/physical outcomes across the study's aims, (2) practical insight/tradeoff (e.g., P07's safety-first framing and tracking vs. stability), and (3) scope limits, laboratory significance, and concrete future work (like P01, P06, P07).

## Mandatory author rules (from `writing_guide.md` and `dodo-writing-preferences.md`)

- **Connected-paragraph protocol:** follow `writing/md/connected_paragraphs.md` strictly (reader question, proposition chain, given-before-new, one relation per sentence, **≤ 25 words per sentence**, entry from Section 4.4, swap test, true causes only, full link table).
- **Hard bans:** NO colons (`:`), NO semicolons (`;`), NO `"whose"`, NO `"describe"`, NO `"Moreover"`, NO `"It should be noted"`, NO `"ideally"`, NO first-person `"we"`, NO `"loading"` to mean an experiment (use `"experiment"`, `"test"`, `"hybrid simulation"`), NO mention or reference to any appendix, NO `"hyperparameter"`, NO `"roller"` or `"rigid floor diaphragm"`.
- **Natural pacing:** keep sentences natural and readable (do not cram multiple distinct ideas into one sentence).
- **Notation & terminology:** use `"adaptive controller"` (not `"adaptive law"`), `"outer controller loop"` (no hyphen), `"excitation level"` (not `"leverage"`), `"reference $u(t)$"` vs `"command $v(t)$"`, `$H(s)$` (not `$H(s,k)$`).
- **Positive, measured tone:** frame conservative behavior or tradeoffs through intentional design (prioritizing laboratory safety and test completion), never negatively.
