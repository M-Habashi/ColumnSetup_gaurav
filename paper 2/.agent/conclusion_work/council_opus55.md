# Council report — Section 5 Conclusions (`draft_v2.md`)

Member 1, Claude Opus 5.5 (high effort). Rated independently. No drafter, checker or other council notes were read.

Sources compared: the Conclusions of P01 (§7), P02 (§6 Closing remarks), P03 (Conclusions), P04 (§4), P05 (§4), P06 (§6), P07 (§5), P08 (§6 Closure), P09 (Concluding remarks) and P11 (§4), as given verbatim in `benchmark_conclusions.md`. Draft facts were spot-checked against `writing/.agent/build_manuscript2_journal.py` (read only).

## Draft profile

| Measure | Draft v2 | Benchmarks |
|---|---|---|
| Words | 329 (116 / 145 / 68) | P08 ≈110 and P02 ≈120 of prose, P04 171, P09 208, P06 223, P03 252, P01 267, P07 284, P11 413, P05 455. Median ≈ 230 |
| Sentences | 17 (7 / 7 / 3) | P01 7, P06 9, P04 10, P03 8, P07 ≈16, P05 ≈17, P11 ≈14 including bullets |
| Paragraphs | 3, prose | Mostly 1 (P01, P03, P04, P06). P05 and P09 use 2, P07 uses 3. P11 is the only one with bullets |
| Numbers | about 10 (25%, 2.4, 0.59, 0.34, 0.4 twice, 4.7 s, 0.24, 14%, factor 10) | P01 0, P03 0, P05 0, P06 0, P07 1 (100%), P04 2 (120 days, factor above 1), P11 points to tables |
| Citations | 0 | P05 is the only one that cites. All others have none |
| Colons, semicolons, "whose", "ideally", appendix | none found | — |

## Verdicts

### 1. Meaning & content — partly matches, 4/5

Compared with P01 §7 ("This work develops and demonstrates an online stability indicator … An illustrative example … confirms … These results suggest that incorporating the proposed indicator … Experimental validation … is currently in progress"), P07 §5 ("The proposed indicator only requires the measured force … it does not ensure accuracy … priority should always be given to conducting a safe experiment … Future work will consider non-linear systems and the corresponding experimental validation"), P06 §6 ("experimental validation of this framework will be conducted on a physical testbed") and P04 §4 ("The virtual tests reveal a loss in isolation capacity … at 120 days").

The draft covers every benchmark element. It states the mechanism that was verified and the key numbers. It describes the method and the property that sets it apart, which here is not needing a stiffness estimate. This matches how P07 says its indicator "only requires the measured force". The draft then gives the test outcomes, the safety-versus-accuracy tradeoff (in the same spirit as P07), the scope and future work, and the practical significance.

Two gaps remain.
- **The contribution is never stated as this study's own work.** P01, P04, P06, P07, P08 and P11 all open with "This work develops / presents / … was proposed". In the draft, the experimental implementation of the NCF OSI, which is the step P01 and P06 promised as future work, appears only as "the NCF OSI framework uses …". The reader is not told that the study implemented it in hybrid simulation.
- The opening sentence uses the wrong word ("This agreement").

### 2. Evidence, quantitative precision & scope/future-work balance — partly matches, 3/5

Compared with P01 §7 (no numbers), P07 §5 (one number, plus a limitation on accuracy and scope), P04 §4 (two physical numbers), P06 §6 (no numbers, with future work on calibration and experiment) and P11 §4 (numbers delegated to tables).

**Strengths.**
- The draft has no citations, as nine of the ten benchmarks do.
- The scope limits and future work are honest and placed at the end, as in P05, P06, P07 and P11.
- The draft obeys every Paper 2 constraint. It has no colons, semicolons, "whose", "ideally" or appendix mention.

**Departures.**
- **The numbers are the densest of any benchmark.** The draft carries about 10 numbers, against 0–2 in the benchmarks. The 0.4 value appears twice. The 4.7 s and 0.24 values are test details that the benchmarks would leave to the results section.
- **"with little phase change" was not found in the manuscript body.** It needs a source in Section 2.3, or it should be dropped.
- **"fell to 0.24" misstates the result.** The manuscript says λ "varies between 0.24 and 1.0", so 0.24 is a minimum, not a final value.
- **"RMS errors of about 14%" drops a word.** The manuscript says "normalized RMS errors".
- **The prior mechanism is not attributed.** The draft never attributes it to Paper 1 (preference 2, "separate the cited idea from this work"). P01 and P07 do not need this because they report their own idea, but Paper 2 is verifying someone else's mechanism.

### 3. Length & format — matches, 4/5

Compared with P07 §5 (≈284 words, about 16 sentences, 3 paragraphs: findings, safety-versus-accuracy, scope and future work), P01 §7 (267 words, 7 sentences, 1 paragraph) and P05 §4 (455 words, 2 paragraphs with future work separate).

The draft has 329 words, which is above the benchmark median of about 230 but inside the range of 110–455. It sits between P07 and P11. It is written in prose, as nine of the ten benchmarks are. Its three-paragraph shape (verification, then outcomes and tradeoff, then scope and future) is the same as P07. The second paragraph has 145 words and 7 sentences, which is long compared with any single P07 paragraph. Trimming the test-detail numbers (see criterion 2) would bring the total to about 300 words, which is in line with P01 and P07.

### 4. Flow of ideas — partly matches, 4/5

Compared with the order in P01 §7 (what was developed → analytical finding → procedure → demonstration result → significance "These results suggest …" → future validation), P06 §6 and P11 §4 (method → results → significance → "Future studies / research will …" last), and P07 §5 (method → outcome → safety-before-accuracy caveat → "Finally, … Future work will …" last). P03 and P05 open with motivation, as the draft does.

The first two paragraphs follow the benchmark arc well. The first goes from the mechanism through its verification to the need for online monitoring. The second goes from the method through the fixed and adaptive outcomes to the tradeoff, much like P07's safety-before-accuracy passage.

The departure is at the end. Every benchmark that has both a significance statement and future work places significance first and future work last (P01, P06, P11), or ends on future work (P05, P07). The draft does the opposite. It ends on "With this further work, the NCF OSI framework can allow …". This makes the paper's impact conditional on future work, which weakens the positive close that preference 1 asks for.

### 5. Transitions & sentence craft — partly matches, 4/5

Compared with the demonstrative chaining of P01 ("These results suggest …"), the cause-and-consequence links of P07 ("Hence, it is independent … So, this indicator is …", "However, priority should always be given …", "Finally, …") and the "Future studies will consider …" hand-off in P06.

Most links are strong. "This instability", "To verify this mechanism", "This amplification", "Because this mechanism …" and then "To estimate the margin online" form a clean hand-off across the paragraph boundary, as preference 8 asks. The chain "Without this adaptation" → "In contrast" → "This reduction of λ" → "Yet" → "thus" also works.

Weak points:
- The opening ("This agreement") is a wrong word.
- "Testing them" has an ambiguous antecedent (specimens, setups or records).
- "These tests, however," brings a contrast and a limiting tone (preference 1) where P07 uses a neutral "Finally, … is demonstrated for …".
- The closing "With this further work" links back to the limits rather than to the results.

## Sentences that depart, with smallest fixes

1. **"This agreement completes an experimental study of degradation-induced instability in the outer controller loop."**
   "Agreement" is the wrong word, and every benchmark opens with "This work / paper …" (P01, P04, P08). Fix: "This study experimentally investigated degradation-induced instability in the outer controller loop."

2. **"This instability had been attributed, in virtual hybrid simulations, to stiffness loss amplifying the open-loop gain."**
   The prior work is not credited (preference 2), and the wedged phrase interrupts the sentence. Fix: "Gomaa et al. [n] attributed this instability, through virtual hybrid simulations, to stiffness loss amplifying the open-loop gain." Use the manuscript's reference number for Paper 1.

3. **"Under an unchanged outer controller, the resulting 25% stiffness loss multiplied the open-loop gain by about 2.4 with little phase change."**
   "with little phase change" was not found in the manuscript body. Fix: drop "with little phase change", or keep it only if Section 2.3 states it.

4. **"To estimate the margin online, the NCF OSI framework uses the reference $u(t)$ and the measured actuator displacement $y(t)$, without an online stiffness estimate."**
   The sentence does not say that this study implemented the framework (P01 and P06 frame this as the next step). The symbols are also unnecessary in a conclusion, since P01 and P07 use none. Fix: "To estimate the margin online, this study implemented the NCF OSI framework in the experiments, using the reference and measured actuator displacements without an online stiffness estimate."

5. **"Without this adaptation, the test with a fixed outer controller developed a growing oscillation as the specimen degraded, forcing a stop at about 4.7 s."**
   The time is a test detail that the benchmarks do not carry. Fix: "… developed a growing oscillation as the specimen degraded, and the planned ground motion could not be completed."

6. **"In contrast, the test with the adaptive outer controller completed the whole record because $\lambda$ fell to 0.24 as the specimen softened."**
   0.24 is the minimum of λ, not its final value. Fix: "… completed the whole record because $\lambda$ decreased as the specimen softened, reaching a minimum of 0.24." Alternatively, drop the number.

7. **"This reduction of $\lambda$ weakened the outer controller action, so the actuator response temporarily lagged with attenuated peaks."**
   The sentence does not say what the response lagged. Fix: "… so the measured displacement temporarily lagged the desired displacement with smaller peaks."

8. **"Yet the floor displacements followed those of the nonlinear reference structure with RMS errors of about 14%."**
   The metric name does not match the manuscript. Fix: "… with normalized RMS errors of about 14%."

9. **"The adaptive controller thus prioritizes stability and test completion while preserving the global response."**
   "Preserving" overclaims a 14% error. P07 keeps safety and accuracy distinct. Fix: "… while keeping the global response close to the reference."

10. **"These tests, however, used a single actuator and an earthquake record slowed by a factor of 10."**
    The contrast gives a limiting tone (preference 1). P07 uses a neutral "Finally, … is demonstrated for linear systems." The manuscript's term is "time scale factor". Fix: "Finally, these tests used a single actuator and an earthquake record slowed by a time scale factor of 10."

11. **"Other specimens, multi-actuator setups and unscaled records therefore remain to be tested."**
    The benchmarks state future work actively ("Future work will consider …" in P07, "Future studies will consider …" in P06). Fix: "Future work will therefore extend these tests to other specimens, multi-actuator setups and unscaled records."

12. **"Testing them may require recalibrated parameters, because the calibration cases combined two identified linear plants without hysteresis."**
    "Them" has an ambiguous antecedent. Fix: "These extensions may require recalibrated parameters, because …".

13. **"With this further work, the NCF OSI framework can allow hybrid simulations of degrading specimens to be completed safely rather than stopped."**
    Significance comes after future work and is made conditional on it, unlike P01, P06 and P11. Fix: drop "With this further work," and move the sentence to the end of paragraph 2: "The NCF OSI framework thus allows hybrid simulations of degrading specimens to be completed safely rather than stopped." Paragraph 3 then ends on the future-work sentences, as in P01, P06, P07 and P11.

## Summary

| Criterion | Verdict | Score |
|---|---|---|
| 1 Meaning & content | partly matches | 4 |
| 2 Evidence / numbers / scope balance | partly matches | 3 |
| 3 Length & format | matches | 4 |
| 4 Flow of ideas | partly matches | 4 |
| 5 Transitions & sentence craft | partly matches | 4 |

Top fixes:
1. Correct "This agreement".
2. Say that this study implemented the NCF OSI experimentally.
3. Move the significance sentence ahead of the future work and remove its condition.
4. Trim the test-detail numbers (4.7 s, the second 0.4, the u(t) and y(t) symbols).
5. Correct "fell to 0.24" and "RMS".
6. Verify or drop "little phase change".
