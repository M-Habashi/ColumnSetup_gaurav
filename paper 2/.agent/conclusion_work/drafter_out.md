# Drafter output — Section 5: Conclusions (Step 2 of the connected-paragraph pipeline)

## Draft (same text as `draft_v1.md`)

# 5 Conclusions

This agreement completes an experimental study of degradation-induced instability in the outer controller loop. This instability had been attributed, in virtual hybrid simulations, to stiffness loss amplifying the open-loop gain. To verify this mechanism, the plant formed by the transfer system and an anchored steel column was identified before and after anchorage damage. Under the same outer controller, the resulting 25% stiffness loss multiplied the open-loop gain by about 2.4 with little phase change. This amplification lowered the NCF margin from 0.59 to 0.34, below the 0.4 guideline. The mechanism is therefore verified on a physical specimen. Because this mechanism acts while the specimen degrades during a test, the margin must be estimated and maintained online.

To estimate the margin online, the NCF OSI framework uses the reference $u(t)$ and the measured actuator displacement $y(t)$, without an online stiffness estimate. The estimate then continuously updates the adaptive factor $\lambda$, which scales the outer controller output to hold the margin near its 0.4 target. Without this adaptation, the test with a fixed outer controller developed a growing oscillation as the specimen degraded, forcing a stop at about 4.7 s. In contrast, the test with the adaptive outer controller completed the whole record because $\lambda$ fell to 0.24 as the specimen softened. This reduction of $\lambda$ weakened the outer controller action, so the actuator response temporarily lagged with attenuated peaks. Yet the floor displacements followed the nonlinear reference structure within about 14% RMS error. The adaptive controller thus prioritizes stability and test completion while preserving the global response.

These tests, however, used a single actuator and an earthquake record slowed by a factor of 10. Other specimens, multi-actuator setups and unscaled records therefore remain to be tested. Testing them may require recalibrated parameters, because the calibration cases combined two identified linear plants without hysteresis. With this further work, the NCF OSI framework can allow hybrid simulations of degrading specimens to be completed safely rather than stopped.

## Word counts (inline math counted as one token)

| Paragraph | Sentence word counts | Total |
| --- | --- | --- |
| P1 | 14, 16, 23, 21, 14, 9, 19 | 116 |
| P2 | 24, 23, 25, 22, 18, 14, 14 | 140 |
| P3 | 17, 12, 17, 22 | 68 |
| **Section** | max 25, all ≤ 25 | **324** |

324 words sits 4 words above the 240–320 sweet spot (P07 284, P01 267, P05 455, P11 413). Three paragraphs of connected prose, no lists.

Hard-ban scan (script): no `:` in prose, no `;`, "whose", "describe", "Moreover", "It should be noted", "ideally", "we", "loading", "appendix", "hyperparameter", "roller" (only inside "controller"), "rigid floor diaphragm", "only", "also", "in addition", "adaptive law".

## Reader question

Having just seen the completed adaptive hybrid simulation agree with the nonlinear reference structure, what did this study establish experimentally about degradation-induced outer-loop instability and online NCF adaptive control, what tradeoff and boundaries apply, and what does it enable for future hybrid simulations?

Per paragraph:
- P1: Does specimen degradation threaten the outer controller loop on a physical specimen, and what does that imply for running a test?
- P2: How does the NCF OSI framework counter the threat, what did the two physical tests show, and at what price?
- P3: Under what conditions do these findings hold, what remains, and what does the remaining work enable?

## Proposition chain

P1
1. The agreement completes the experimental study of degradation-induced instability in the outer controller loop. (entry, picks up 4.4)
2. Background: this instability was attributed, in virtual tests, to stiffness loss amplifying the open-loop gain. (basis for what follows)
3. **To do this (purpose):** to verify this mechanism, the plant was identified before and after anchorage damage.
4. **Then (result of the step):** under the same outer controller, the resulting 25% stiffness loss multiplied the gain by about 2.4 with little phase change.
5. **Which means / so:** this amplification lowered the NCF margin from 0.59 to 0.34, below 0.4.
6. **Therefore:** the mechanism is verified on a physical specimen.
7. **Because → so (exit):** this mechanism acts while the specimen degrades during a test, so the margin must be estimated and maintained online.

P2
1. **To do this (purpose, entry):** to estimate the margin online, the NCF OSI framework uses $u(t)$ and $y(t)$ without an online stiffness estimate.
2. **Then (next step):** the estimate updates $\lambda$, which scales the outer controller output to hold the margin near 0.4.
3. **But (counterfactual):** without this adaptation, the fixed-controller test developed a growing oscillation and was stopped at about 4.7 s.
4. **However (contrast):** the adaptive test completed the whole record because $\lambda$ fell to 0.24 as the specimen softened.
5. **So (consequence of that reduction):** lower $\lambda$ weakened the controller action, so the actuator lagged with attenuated peaks.
6. **But (concession):** the floor displacements still followed the nonlinear reference within about 14% RMS error.
7. **Therefore (synthesis, exit):** the adaptive controller prioritizes stability and test completion while preserving the global response.

P3
1. **However (scope, entry):** these tests used a single actuator and an earthquake record slowed by a factor of 10.
2. **Therefore:** other specimens, multi-actuator setups and unscaled records remain to be tested.
3. **Because (qualifier on that testing):** testing them may require recalibrated parameters, because the calibration combined two identified linear plants without hysteresis.
4. **Then (outcome conditional on the work):** with this further work, the framework can allow hybrid simulations of degrading specimens to be completed safely rather than stopped. (close)

## Link table

| Pair | Relation | Words carrying it | Pass |
| --- | --- | --- | --- |
| Entry: 4.4 last sentence ("…agrees with a reference structure that includes the measured nonlinear behavior of the specimen.") → P1S1 | sequence (final result completes the study) | "This agreement completes" | ✔ |
| P1S1 → P1S2 | basis / background for the instability just named | "This instability had been attributed" | ✔ |
| P1S2 → P1S3 | purpose | "To verify this mechanism" (antecedent: stiffness loss amplifying the gain) | ✔ |
| P1S3 → P1S4 | result of the identification step | "the resulting 25% stiffness loss" (result of "anchorage damage") | ✔ |
| P1S4 → P1S5 | consequence (which means) | "This amplification lowered" | ✔ |
| P1S5 → P1S6 | therefore (logical inference from the measurements) | "The mechanism is therefore verified" | ✔ |
| P1S6 → P1S7 | because → so (practical consequence of the verified mechanism) | "Because this mechanism acts while the specimen degrades …, the margin must be estimated and maintained online" | ✔ |
| P1 exit → P2S1 | purpose | "estimated … online" → "To estimate the margin online" | ✔ |
| P2S1 → P2S2 | then (next step in the framework) | "The estimate then … updates … $\lambda$" | ✔ |
| P2S2 → P2S3 | counterfactual / but | "Without this adaptation" (antecedent: the $\lambda$ update) | ✔ |
| P2S3 → P2S4 | contrast | "In contrast, the test with the adaptive outer controller" | ✔ |
| P2S4 → P2S5 | so (physical consequence of the lower gain) | "This reduction of $\lambda$ weakened …, so the actuator response temporarily lagged" | ✔ |
| P2S5 → P2S6 | but (concession) | "Yet the floor displacements followed" | ✔ |
| P2S6 → P2S7 | therefore (synthesis of S4–S6) | "thus prioritizes stability and test completion while preserving the global response" | ✔ |
| P2 exit → P3S1 | however (scope qualification of the results just synthesized) | "These tests, however, used" | ✔ |
| P3S1 → P3S2 | therefore (untested conditions follow from the tested ones) | "single actuator … slowed" → "multi-actuator setups and unscaled records therefore remain" | ✔ |
| P3S2 → P3S3 | because (qualifier on the remaining tests) | "Testing them may require …, because the calibration cases combined two identified linear plants" | ✔ |
| P3S3 → P3S4 (close) | then (conditional outcome of that work) | "With this further work, … can allow … to be completed safely" | ✔ |

### Swap test
No adjacent pair can trade places. Each second sentence opens with a pointer to its predecessor ("This instability", "To verify this mechanism", "the resulting", "This amplification", "therefore", "To estimate the margin online", "The estimate then", "Without this adaptation", "In contrast", "This reduction of $\lambda$", "Yet", "thus", "however", "therefore", "Testing them", "With this further work"). No clauses are joined by a bare "and" (the "and" pairs are object pairs: "before and after", "$u(t)$ and $y(t)$", "estimated and maintained", "stability and test completion").

### True causes only
- P1S6 "therefore": the measured 2.4 gain amplification and margin drop (S4–S5) are the logical evidence for verification.
- P1S7 "Because … must be estimated and maintained online": the margin loss happens during the test as the specimen degrades, which is why a pretest value cannot be relied on.
- P2S4 "because $\lambda$ fell to 0.24": the lower controller gain kept the loop margin up, which is the physical reason the test did not develop the growing oscillation seen in Test 1.
- P2S5 "so": a lower $\lambda$ physically reduces controller action, which causes the lag and peak attenuation (Section 4.4, Table 4, $J_1$–$J_3$).
- P2S7 "thus": summary inference from S4–S6, not a new cause.
- P3S2 "therefore": the untested conditions follow logically from the tested ones.
- P3S3 "because": the calibration used two identified linear plants without hysteresis, which is the stated reason the parameters may need adjustment (brief, known limits). Hedged with "may".
- Design choice (λ adaptation) is linked to its effect by purpose ("to hold the margin near its 0.4 target"), never as a cause.

### Claims vs. what the paper shows

| Claim in draft | Brief / manuscript fact | Match |
| --- | --- | --- |
| Instability attributed in virtual HS to stiffness loss amplifying the gain | Paper 1 demonstrated numerically that degradation amplifies outer-loop gain and lowers the NCF margin | ✔ (measured "attributed") |
| Plant (transfer system + anchored steel column) identified before/after anchorage damage under the same outer controller | Section 2, contribution (a) | ✔ |
| 25% stiffness loss, gain × about 2.4, little phase change | 7.20 → 5.38 MN/m, ×2.4 | ✔ |
| NCF margin 0.59 → 0.34, below 0.4 guideline | Section 2.3 | ✔ (frequencies 35/39 Hz omitted for length) |
| Margin estimated from $u(t)$ and $y(t)$ without an online stiffness estimate | Section 3, contribution (b) | ✔ |
| $\lambda$ continuously scales the outer controller output toward the 0.4 target | Section 3, contribution (c), $b_{\mathrm{tar}}=0.4$ | ✔ (stated as purpose) |
| Fixed controller: growing oscillation as specimen degraded, stopped at about 4.7 s | Test 1, abstract wording | ✔ |
| Adaptive: whole record completed, $\lambda$ fell to 0.24 as specimen softened | Test 2, $\lambda \in [0.24, 1.0]$ | ✔ |
| Lower $\lambda$ → temporary lag and attenuated peaks | Section 4.4, Table 4 $J_1$–$J_3$ | ✔ |
| Floors follow nonlinear reference within about 14% RMS error | Table 4, floor RMS ≈ 14% | ✔ |
| Single actuator, record slowed by 10 | Known limits | ✔ |
| Calibration combined two identified linear plants without hysteresis → parameters may need recalibration | Known limits | ✔ (hedged "may") |
| Framework "can allow" completion with further work | Expectation, not a finding | ✔ (stated with "can") |

## Notes for the checker / manager
- Omitted for length (available if the manager wants them): calibration unsafe-time reductions (40.0 s → 11.0 s / 5.0 s), the 35 Hz / 39 Hz margin frequencies, peak errors 10–12%, and the output-power inference limit (captures loop magnitude, not phase, and frequencies outside $\Omega$ are not evaluated). Adding the output-power limit would cost about 20 words and push the section toward 345.
- No citation number is attached to the Paper 1 attribution in P1S2 ("had been attributed, in virtual hybrid simulations"). If the manager wants a named credit, "Gomaa et al. [n]" can replace the passive frame.
- Section 4.4 already reports the ~14% agreement. P2S6 restates it as the counterweight to the tracking tradeoff, which is the usual summary role of a conclusion.
