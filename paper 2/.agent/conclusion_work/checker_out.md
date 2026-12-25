# Checker report — Section 5 Conclusions (Step 3, independent checker)

Inputs read: connected_paragraphs.md, writing_guide.md, dodo-writing-preferences.md, manager_brief.md, draft_v1.md. The drafter's own link table (drafter_out.md) was not read.

Reader question (from brief): having seen the adaptive hybrid simulation agree with the nonlinear reference structure, what did the study establish about degradation-induced outer-loop instability and online NCF adaptive control, what tradeoff and limits apply, and what does this enable?

## 1. Initial link table (draft_v1)

Sentence numbering: P1 = S1–S7, P2 = S8–S14, P3 = S15–S18. Word counts in brackets.

| Pair | Relation | Carrying words | Verdict |
|---|---|---|---|
| Entry (4.4 close "…agrees with a reference structure that includes the measured nonlinear behavior") → S1 [14] | closure / consequence | "This agreement completes" | Pass |
| S1 → S2 [16] | explanation (background of the instability) | "This instability had been attributed" | Pass |
| S2 → S3 [23] | purpose | "To verify this mechanism" (antecedent = stiffness loss amplifying the gain) | Pass |
| S3 → S4 [21] | then (result of identification) | "the resulting 25% stiffness loss" | **Fail** — "Under the same outer controller": no controller appears in S1–S3, so "the same" has no antecedent |
| S4 → S5 [14] | therefore (gain amplification lowers margin) | "This amplification lowered" | Pass (true cause) |
| S5 → S6 [9] | therefore | "The mechanism is therefore verified" | Pass (S4–S5 are the evidence) |
| S6 → S7 [19] | because | "Because this mechanism acts while the specimen degrades during a test" | Pass (degradation during the test is the true reason the margin must be tracked online) |
| S7 → S8 (paragraph boundary) [24] | purpose | "To estimate the margin online" | Pass |
| S8 → S9 [23] | then | "The estimate then continuously updates" | **Fail** — the nearest "estimate" is "an online stiffness estimate", which S8 says is not used. An estimate is also not the agent that updates λ (the adaptive controller is). |
| S9 → S10 [25] | contrast (counterfactual) | "Without this adaptation" | Pass |
| S10 → S11 [22] | contrast + because | "In contrast" … "because $\lambda$ fell to 0.24" | Pass (λ reduction is the true cause of completion; not swappable) |
| S11 → S12 [18] | so | "This reduction of $\lambda$ weakened … so … lagged" | Pass (reduced outer controller action is the real cause of lag and peak attenuation) |
| S12 → S13 [14] | but (concession) | "Yet" | **Fail** (precision) — "the floor displacements followed the nonlinear reference structure" compares displacements to a structure. "within about 14% RMS error" states a bound, whereas the brief gives normalized RMS errors *of* about 14%. |
| S13 → S14 [14] | therefore | "thus prioritizes stability … while preserving the global response" | Pass (S12 = local cost, S13 = global agreement) |
| S14 → S15 (paragraph boundary) [17] | but (scope of the result) | "These tests, however" | Pass (antecedent = the two tests of S10–S11) |
| S15 → S16 [12] | therefore | "therefore remain to be tested" | Pass (logical cause) |
| S16 → S17 [17] | then + because | "Testing them may require … because the calibration cases combined two identified linear plants" | Pass (hedged; true cause of possible recalibration) |
| S17 → S18 [22] | condition | "With this further work" | Pass |
| Exit (end of manuscript body) | closing implication | "can allow hybrid simulations of degrading specimens to be completed safely" | Pass (hedged with "can" for untested cases) |

Promise check (claims vs. brief):

| Claim | Brief | Verdict |
|---|---|---|
| 25% loss, gain ×2.4, little phase change, margin 0.59 → 0.34 below 0.4 | Fact 2 | Pass |
| OSI uses $u(t)$ and $y(t)$, no online stiffness estimate | Fact 3 | Pass |
| λ continuously scales the outer controller output toward the 0.4 target | Fact 3 | Pass |
| Fixed controller: growing oscillation, stop at about 4.7 s | Fact 4, Test 1 | Pass |
| Adaptive: whole record completed, λ down to 0.24 | Fact 4, Test 2 (λ 0.24–1.0) | Pass |
| Temporary lag and peak attenuation | Fact 4, tradeoff | Pass |
| Floor RMS errors about 14% | Fact 4 | Pass after wording fix (F3) |
| Single actuator, time scale factor 10, calibration on two linear plants without hysteresis | Known limits | Pass |

Banned-token and length scan (draft_v1, scripted): no colons, semicolons, "whose", "describe", "Moreover", "It should be noted", "ideally", "we", "loading" or appendix mention. All 18 sentences ≤ 25 words (maximum 25). Total 324 words, slightly above the ~240–320 benchmark range.

Swap and bare-"and" test: no adjacent pair can trade places without loss. No clause-level bare "and" (S3 and S15 join nouns, S7 joins two verbs of one predicate). Terminology checked against the builder: "transfer system" (21 uses) and "0.4 guideline" (2 uses) are established terms.

## 2. Failures

- **F1 (step 3, "the same" without antecedent).** S4 "Under the same outer controller" — no outer controller is introduced in S1–S3.
- **F2 (step 3, unclear antecedent and wrong agent).** S9 "The estimate then continuously updates the adaptive factor $\lambda$" — S8 ends on "an online stiffness estimate", which the framework does not use, so "The estimate" points to the wrong quantity. The adaptive controller, not the estimate, updates λ (author term "adaptive controller").
- **F3 (precision of claims).** S13 "followed the nonlinear reference structure within about 14% RMS error" — displacements are compared with a structure rather than with its displacements, and "within" states a bound where the brief reports a value.

Judgment calls, not failures (flagged for manager review):
- The output-power inference limits (captures magnitude growth rather than phase shift; frequencies outside Ω not evaluated) and the numerical calibration unsafe-time results are omitted. Adding them would push the section further past ~320 words and add detail that invites reviewer questions (dodo preference "report what supports the message"). Left out.
- Length is 329 words after revision, about 3% above the upper benchmark bound. Further trimming would remove supported findings, so it was not forced.

## 3. Revised prose (draft_v2)

# 5 Conclusions

This agreement completes an experimental study of degradation-induced instability in the outer controller loop. This instability had been attributed, in virtual hybrid simulations, to stiffness loss amplifying the open-loop gain. To verify this mechanism, the plant formed by the transfer system and an anchored steel column was identified before and after anchorage damage. Under an unchanged outer controller, the resulting 25% stiffness loss multiplied the open-loop gain by about 2.4 with little phase change. This amplification lowered the NCF margin from 0.59 to 0.34, below the 0.4 guideline. The mechanism is therefore verified on a physical specimen. Because this mechanism acts while the specimen degrades during a test, the margin must be estimated and maintained online.

To estimate the margin online, the NCF OSI framework uses the reference $u(t)$ and the measured actuator displacement $y(t)$, without an online stiffness estimate. Based on the estimated margin, the adaptive controller continuously updates $\lambda$, which scales the outer controller output, to hold the margin near its 0.4 target. Without this adaptation, the test with a fixed outer controller developed a growing oscillation as the specimen degraded, forcing a stop at about 4.7 s. In contrast, the test with the adaptive outer controller completed the whole record because $\lambda$ fell to 0.24 as the specimen softened. This reduction of $\lambda$ weakened the outer controller action, so the actuator response temporarily lagged with attenuated peaks. Yet the floor displacements followed those of the nonlinear reference structure with RMS errors of about 14%. The adaptive controller thus prioritizes stability and test completion while preserving the global response.

These tests, however, used a single actuator and an earthquake record slowed by a factor of 10. Other specimens, multi-actuator setups and unscaled records therefore remain to be tested. Testing them may require recalibrated parameters, because the calibration cases combined two identified linear plants without hysteresis. With this further work, the NCF OSI framework can allow hybrid simulations of degrading specimens to be completed safely rather than stopped.

Changes from draft_v1 (smallest fixes, all other sentences verbatim):
- S4: "Under the same outer controller" → "Under an unchanged outer controller" (F1).
- S9: "The estimate then continuously updates the adaptive factor $\lambda$, which scales the outer controller output to hold the margin near its 0.4 target." → "Based on the estimated margin, the adaptive controller continuously updates $\lambda$, which scales the outer controller output, to hold the margin near its 0.4 target." (F2)
- S13: "Yet the floor displacements followed the nonlinear reference structure within about 14% RMS error." → "Yet the floor displacements followed those of the nonlinear reference structure with RMS errors of about 14%." (F3)

## 4. Rebuilt link table (draft_v2)

| Pair | Relation | Carrying words | Words (2nd sentence) | Verdict |
|---|---|---|---|---|
| Entry → S1 | closure | "This agreement completes" | 14 | Pass |
| S1 → S2 | explanation | "This instability had been attributed" | 16 | Pass |
| S2 → S3 | purpose | "To verify this mechanism" | 23 | Pass |
| S3 → S4 | then (result) | "Under an unchanged outer controller, the resulting 25% stiffness loss" | 21 | Pass (no unanchored "the same") |
| S4 → S5 | therefore | "This amplification lowered" | 14 | Pass |
| S5 → S6 | therefore | "is therefore verified" | 9 | Pass |
| S6 → S7 | because | "Because this mechanism acts while the specimen degrades" | 19 | Pass |
| S7 → S8 (¶) | purpose | "To estimate the margin online" | 24 | Pass |
| S8 → S9 | then (use of the estimate) | "Based on the estimated margin, the adaptive controller" | 25 | Pass (antecedent = margin estimated in S8) |
| S9 → S10 | contrast | "Without this adaptation" | 25 | Pass |
| S10 → S11 | contrast + because | "In contrast … because $\lambda$ fell to 0.24" | 22 | Pass |
| S11 → S12 | so | "This reduction of $\lambda$ … so" | 18 | Pass |
| S12 → S13 | but | "Yet the floor displacements followed those of" | 17 | Pass |
| S13 → S14 | therefore | "thus prioritizes stability … while preserving the global response" | 14 | Pass |
| S14 → S15 (¶) | but (scope) | "These tests, however" | 17 | Pass |
| S15 → S16 | therefore | "therefore remain to be tested" | 12 | Pass |
| S16 → S17 | then + because | "Testing them … because" | 17 | Pass |
| S17 → S18 | condition | "With this further work" | 22 | Pass |
| Exit | closing implication | "can allow … to be completed safely rather than stopped" | — | Pass |

Final scripted scan: maximum sentence length 25 words (S9, S10); all 18 sentences ≤ 25. Zero colons, semicolons, "whose", "describe", "Moreover", "It should be noted", "ideally", "we", "loading" and appendix mentions. Total 329 words in 3 paragraphs.
