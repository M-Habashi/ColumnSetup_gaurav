# Benchmark Council Member 2 — Section 5 Conclusions

## Verdicts

| Criterion | Verdict | Score | Passages compared and finding |
|---|---|---:|---|
| Meaning and content | matches | 4/5 | **P01 §7** opens with the NCF indicator, connects specimen degradation to outer-controller robustness, describes indicator-driven intervention and closes with practical impact and physical validation. **P07 §5** describes an online indicator, explains its operational use and separates safety from response accuracy. **P03 Conclusions** ties run-time estimation to adaptation under damage and specifies its numerical verification. **P06 §6** and **P11 §4** connect a developed controller to what its benchmark tests establish. The draft covers the analogous elements and adds direct physical evidence. Its opener delays naming the framework, and its closing blurs demonstrated completion and future validation. |
| Evidence, quantitative precision and scope/future-work balance | partly matches | 3/5 | **P04 §4** gives the time to loss of isolation and the transmissibility criterion. **P07 §5** gives its actionable warning threshold and distinguishes a safe test from an accurate one. **P05 §4** gives a near-zero delay result and identifies the broader conditions for future tests. **P11 §4** anchors its best-case and efficiency claims to specific tables and figures. **P01 §7** and **P06 §6** report most outcomes qualitatively and reserve their closing for the next validation stage. Retain the identification result bundle and the floor-error comparison. The stop time and minimum adaptive factor add less explanatory value. The number 0.24 is an observed minimum, and physical test completion is evidence for the adaptation strategy as a whole. The draft gives earlier virtual work no named attribution and should identify the reference comparison as calibrated. It follows the manuscript punctuation and scope-reference preferences. |
| Length and format | partly matches | 3/5 | The draft is **329 words, 18 sentences and three prose paragraphs**. **P01 §7** and **P07 §5** are shorter at 266 words and seven sentences, and 282 words and 14 sentences, respectively. **P02 §6, P04 §4 and P08 §6** are short single-paragraph closings. **P05 §4** reaches 18 sentences by including a much longer future-work paragraph. **P11 §4** is also longer and includes four bullets for implementation observations. The draft matches the prevailing prose format. Its length is above eight benchmarks and its sentence count is tied for the highest. Its sentences average about 18 words, within the writing guide's rough range. Cut repeated conclusions and secondary values while retaining the three paragraph functions. |
| Flow of ideas | matches | 4/5 | **P01 §7** proceeds from contribution and degradation mechanism to controller intervention, verification, implications and future validation. **P04 §4** introduces the framework and then illustrates it with isolator results. **P02 §6** and **P08 §6** move from their benchmark contribution and scope to its next use. **P09 §7** moves from the method's role to its own review contribution and future directions, with a review article's emphasis. The draft's physical mechanism → adaptive framework and paired tests → scope progression fits this pattern. Introduce both contributions in the opening, and put the demonstrated implication before the limits and next tests. |
| Transitions and sentence craft | partly matches | 3/5 | **P01 §7** introduces the indicator as the subject, gives it an operational role and connects the benchmark results to a qualified implication. **P02 §6** carries the benchmark's purpose into the two-actuator setup. **P07 §5** links the measured inputs to implementation and then relates safety to accuracy. **P04 §4** interprets the transmissibility result as loss of isolation. The draft has good links from amplification to margin, and from margin estimate to intervention. The opener has a section-external antecedent. The move to the floor comparison needs a clearer distinction between local tracking and global response, and the move from future testing to completion reverses the evidence order. |

## Benchmark length and format

| Section | Words | Sentences | Prose paragraphs | Bullets |
|---|---:|---:|---:|---:|
| Draft v2 §5 | 329 | 18 | 3 | 0 |
| P01 §7, Conclusion | 266 | 7 | 1 | 0 |
| P02 §6, Closing remarks | 139 | 5 | 1 | 0 |
| P03, Conclusions | 250 | 8 | 1 | 0 |
| P04 §4, Conclusions | 169 | 9 | 1 | 0 |
| P05 §4, Conclusion | 453 | 18 | 2 | 0 |
| P06 §6, Conclusion | 221 | 9 | 1 | 0 |
| P07 §5, Conclusions | 282 | 14 | 2 | 0 |
| P08 §6, Closure | 100 | 5 | 1 | 0 |
| P09 §7, Concluding remarks | 182 | 9 | 2 | 0 |
| P11 §4, Conclusion | 405 | 15 | 3 | 4 |

Word counts are approximate and exclude headings, captions, tables, and page and line numbers. Inline expressions count as one token. Sentence counts include the punctuated fragments in P05 and the bullet sentences in P11. The benchmark median is about 236 words and nine sentences. I used the conclusion bodies in the archived sources to restore the column and page order in P02 and P08 and to establish paragraph boundaries. P10 is supplementary.

## Sentence-level findings and smallest fixes

Sentence numbers run through the draft in order. Section 4 and Figure 9 through Figure 14 of Paper 2 supply the experimental context for the precision checks.

**S1 · Open with the contribution**

> This agreement completes an experimental study of degradation-induced instability in the outer controller loop.

“This agreement” refers to the floor-response comparison at the end of Section 4. P01 §7, P04 §4 and P08 §6 name their contribution directly. Replace with “This study experimentally verifies the gain amplification caused by specimen degradation and demonstrates an NCF OSI framework for adapting the outer controller.”

**S2 · Attribute the virtual finding**

> This instability had been attributed, in virtual hybrid simulations, to stiffness loss amplifying the open-loop gain.

P01 §7 identifies stiffness loss as a source of outer-loop susceptibility. Its discussion of Figures 4–5 links the result to gain amplification. Name the source and frame the result as a mechanism. “Gomaa et al. showed in virtual hybrid simulations that specimen stiffness loss can amplify the open-loop gain.” Attach Paper 2's existing citation for Gomaa et al.

**S6 · Remove the repeated verification**

> The mechanism is therefore verified on a physical specimen.

Once S1 states the verification and S3–S5 show the experimental basis, this sentence repeats the opening. Delete it. P01 §7 and P04 §4 use their result sentences to advance the conclusion.

**S7 · Turn the result into the reason for online adaptation**

> Because this mechanism acts while the specimen degrades during a test, the margin must be estimated and maintained online.

The sentence gives the mechanism agency and makes the approach sound universally required. P03 Conclusions and P07 §5 give run-time monitoring a specific role. Replace with “As the specimen degrades during a test, an online margin estimate can guide adjustment of the outer controller.” This leads into the measured inputs in S8.

**S9 · State the target as a control objective**

> Based on the estimated margin, the adaptive controller continuously updates $\lambda$, which scales the outer controller output, to hold the margin near its 0.4 target.

The physical test shows dips in the estimated margin followed by adaptation. P07 §5 distinguishes the indicator's action threshold from the observed response. Use “Based on the estimated margin, the adaptive controller continuously updates the adaptive factor $\lambda$ to scale the outer controller output and drive the NCF margin toward the 0.4 target.” This describes the objective and leaves the physical evidence to S10–S13.

**S10 · State what stopped and how**

> Without this adaptation, the test with a fixed outer controller developed a growing oscillation as the specimen degraded, forcing a stop at about 4.7 s.

Figure 9 shows the growing oscillation in the desired displacement and Section 4.2 reports manual termination. P07 §5 distinguishes detecting instability from acting on it. Replace with “With the fixed outer controller, growing oscillations developed in the desired displacement as the specimen degraded, and the test was stopped manually.” The stop time may be omitted here because the completion outcome carries the comparison.

**S11 · Tie completion to the adaptive response**

> In contrast, the test with the adaptive outer controller completed the whole record because $\lambda$ fell to 0.24 as the specimen softened.

P01 §7 links continuation to the intervention demonstrated in the benchmark. Paper 2's Figure 10 shows repeated reductions and recoveries in $\lambda$, and the 0.24 minimum supplies no independent test of what enabled completion. Replace with “With the adaptive outer controller, $\lambda$ decreased in response to drops in the estimated margin as the specimen softened, and the experiment continued through the full earthquake record.” The paired openings in S10 and S11 carry the comparison.

**S12 · Name the tracking comparator**

> This reduction of $\lambda$ weakened the outer controller action, so the actuator response temporarily lagged with attenuated peaks.

P05 §4 and P11 §4 identify which tracking outcome changed and where. Figure 11 shows the measured response lagging the desired displacement and reaching a smaller peak. Use “After $\lambda$ decreased, the measured actuator displacement briefly lagged the desired displacement and reached a smaller peak.”

**S13 · Qualify the floor-response evidence**

> Yet the floor displacements followed those of the nonlinear reference structure with RMS errors of about 14%.

As in P07 §5, the response-accuracy claim needs its own basis. The reference specimen model was calibrated from the adaptive test, and Table 4 reports normalized errors at all three floors. Use “At the frame level, the hybrid simulation followed the calibrated nonlinear reference model, with normalized RMS displacement errors of about 14% at all three floors.”

**S14 · Bound the significance to the tested response**

> The adaptive controller thus prioritizes stability and test completion while preserving the global response.

“Preserving” overstates the approximate floor-level agreement and implies a benefit established against a completed baseline, which ended early. P07 §5 separates safety from accuracy, and P01 §7 qualifies the implications of its test. Use “The completed experiment shows how online margin estimation can guide controller adaptation to maintain stability as the specimen degrades.” This gives the demonstrated implication before the scope paragraph and makes S18 unnecessary.

**S15 · State the scope directly**

> These tests, however, used a single actuator and an earthquake record slowed by a factor of 10.

P07 §5 opens its future-work paragraph with the demonstrated system class. Drop “however”. The test configuration is a boundary on where the finding was shown.

**S16 · Name the next conditions in plain terms**

> Other specimens, multi-actuator setups and unscaled records therefore remain to be tested.

The scope is appropriate. “Unscaled” could refer to amplitude scaling. P05 §4 names the ground-motion conditions it would vary, while P06 §6 and P08 §6 name their next validation setting. Replace “unscaled records” with “earthquake records at their original time scale.” Let this sentence close the paragraph after the calibration qualification.

**S17 · Separate calibration transfer from the list of test conditions**

> Testing them may require recalibrated parameters, because the calibration cases combined two identified linear plants without hysteresis.

The pronoun bundles three changes, and the calibration mixes plant outputs. P11 §4 ties its follow-up to the particular formulation that needs improvement. Move this sentence before S16 and use “The parameters may need recalibration for other specimens because the calibration mixed the outputs of two identified linear plants.” Keep the qualification on the calibration cases separate from the physical evidence of nonlinear specimen behavior.

**S18 · Remove the implication that completion awaits future work**

> With this further work, the NCF OSI framework can allow hybrid simulations of degrading specimens to be completed safely rather than stopped.

P01 §7 and P07 §5 reserve future work for validation outside the demonstrated scope. Here one physical hybrid simulation already reached completion with adaptation. Delete S18 once S14 states what that test demonstrated and S16 closes on the next conditions.

S3–S5 and S8 can stand. The identification sequence states the specimen, fixed tuning, gain change and associated margin loss. The estimator sentence makes the measured inputs and the absence of an online stiffness estimate explicit, analogous to the way P07 §5 explains its signal requirements.
