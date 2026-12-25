# Independent council rating

**Overall: 4.7/5. Needs two small attribution clarifications.** The revision answers the four author comments in intent and substantially matches the benchmark introductions.

Scope: I1's revised first sentence and I3 NEW are graded. I1's retained sentences, I2, I4's opening and the abstract opening supply context. I read all eleven benchmark introductions before rating: P01 directly from its DOCX, P02–P11 from their archived full texts, including P10 as supplementary. No other council rating was consulted.

## 1. Meaning — partly matches, 4/5

**Benchmarks compared:** P01, Introduction, experimental motivation and the Dyke → modeling → benchmarks paragraph. P07, §1, experimental motivation and actuator–specimen interaction. P09, §1, testing limitations and HS/RTHS development. P10, §1, Hakuno attribution and computation–experiment exchange. P11, §1, transfer system plus specimen as the control plant.

The revised opening expresses limited confidence in predictions rather than declaring predictions inaccurate. The history distinguishes analog computation, digital on-line testing, substructuring and real-time loading. I3 then identifies the physical coupling that makes specimen behavior relevant to controller stability. These meanings fit the benchmarks.

One sentence needs a narrower scope:

> “In this benchmark, the outer controller acts on the tracking error, the difference between a reference derived from the computed displacement and the measured actuator displacement.”

Silva's §3.3 permits multiple controller architectures. The particular PI feedback example and its phase-lead extension appear in §§5.2–5.3. The sentence currently presents that arrangement without distinguishing the example from the general benchmark problem. **Smallest fix:** replace “In this benchmark” with “In the benchmark's PI example”. The reference derived from the computed displacement is supported by the phase-lead extension in Figure 15.

## 2. Citations — partly matches, 4/5

**Benchmarks compared:** P10, §1, original historical sources. P06, §1, Nakashima, Dermitzakis–Mahin, Horiuchi and Carrion–Spencer attributions. P07, §1, Dyke for specimen interaction and Carrion–Spencer for compensation. P01, Introduction, coupling before parametric modeling and benchmarks. P08, §§1, 3.3, 4.2 and 5.2–5.3, the benchmark's purpose, models and controller example.

The citation order and placement are appropriate. Dyke precedes Spencer's RTHS modeling work, and Silva receives credit for a community benchmark rather than the origin of actuator dynamics. No unsupported claim of absolute historical priority is introduced.

One model attribution needs clarification:

> “They used such a model to design an outer controller that improves the tracking of the computed displacement.”

The immediate antecedent is the parametric component model. The supplied Spencer ledger distinguishes that physical model from the fitted command-to-displacement plant transfer function used in the worked controller designs. Chapter 7 supports model-based feedforward and proportional tracking-error feedback, but “such a model” obscures which representation was used. **Smallest fix:** replace “such a model” with “a fitted model of the coupled plant”. This preserves the modeling-to-control connection without implying direct use of the component-model parameters in that design.

The Silva example qualification under criterion 1 also improves citation accuracy.

## 3. Length — matches, 5/5

**Benchmarks compared:** P01, Introduction, first five paragraphs. P07, §1, opening through actuator dynamics. P08, §1, opening experimental motivation and HS/RTHS distinctions. P09, §1, testing methods, facility limits and real-time development. P04, §1, its much shorter application-focused opening.

Excluding reference-number tokens, I1 contains 154 words in eight sentences, I2 contains 157 words in nine sentences, and I3 NEW contains 159 words in seven sentences. I3 OLD contains 149 words in eight sentences. The additional attribution therefore costs ten words while removing a sentence. The 311-word historical opening is proportionate to the extended openings in this archive, although some benchmarks reach their specific problem faster. The archive does not establish one mandatory historical length. **No departing sentence requires shortening.**

## 4. Flow of ideas — matches, 5/5

**Benchmarks compared:** P01, Introduction, limitations → HS → RTHS → interaction/modeling → stability. P03, Introduction, testing need → coupled experiment → control and safety requirements. P05, §1, slow-test limitations → RTHS → tracking control → benchmark. P06 and P11, §1, interface enforcement → plant dynamics → compensation.

I1 and I2 establish why the method developed. I2 ends with actuator dynamics, so I3 appropriately opens with the specimen's feedback into those dynamics. Modeling then enables controller design, and the benchmark supplies a common setting for evaluating controllers. The closing plant dependence prepares I4's degradation problem. The author-requested history does not become an unrelated chronology. **No flow-related departure requires a rewrite.**

## 5. Transitions — matches, 5/5

**Benchmarks compared:** P07, §1, tracking dynamics → specimen interaction → instability and monitoring. P01, Introduction, Dyke → coupled models → shared benchmarks. P02, §1, control challenges → the purpose and resources of benchmarks. P09, §1, test limitations → the capabilities of HS → real-time requirements.

The adjacent links are intelligible: “these actuator dynamics” picks up I2's ending, “this interaction” carries Dyke's mechanism into the model, and “They used” connects modeling to control. The benchmark then provides the setting for the controller-loop explanation. “The behavior … therefore also changes the dynamics” follows from the established coupling, and I4 specifies degradation as the relevant change. “Building on this work” expresses research continuity rather than the old, incorrect opposition introduced by “However”. **No transition correction is required beyond making the model antecedent precise under criterion 2.**

## 6. Author comments — matches, 5/5

1. **Comment on “uncertain”: matches, 5/5.** “Reduce confidence” gives the intended measured statement and agrees with Shing and Mahin's distinction between prediction and confidence in prediction. The source also supports the retained experimental-testing conclusion.
2. **Redundancy, chronology, Spencer model and benchmark benefit: matches, 5/5.** The repeated transfer procedure is removed. Dyke comes first, Carrion and Spencer supply the coupled model, and Silva supplies realistic models and common virtual tests for controller comparison.
3. **Incorrect “However”: matches, 5/5.** The adversative connection is removed and the historical relationship is constructive.
4. **Combine modeling with the outer-controller connection: matches, 5/5.** Carrion and Spencer's model is immediately connected to outer-controller design. The later benchmark-specific loop explanation has an identifiable source and purpose. The model-representation clarification above is still needed, but the comment's intended connection is present.

No author comment remains unanswered in intent. The draft does not paste the comments literally.

## Citation-claim audit

- **[1], Shing and Mahin:** confidence limited by simplified idealizations, experimental evaluation, shake-table capacity and scaling are supported by the original report, §§1.1–1.2, pp. 1–4. I independently opened these pages in memory. [Original report](https://nehrpsearch.nist.gov/static/files/NSF/PB84190644.pdf).
- **[2], Hakuno et al.:** the 1969 analog-computer cantilever experiment and measured restoring-force substitution match ledger P3. “As early as” appropriately avoids absolute priority. This review checked the publisher record and ledger, not the original Japanese body.
- **[3], Takanashi et al.:** digital computer, hydraulic actuators and stepwise exchange match the original 1975 journal paper, p. 77 and English synopsis p. 83, independently opened in memory. The draft does not substitute an unverified bulletin for this paper.
- **[4]–[7], fixed I2 context:** substructuring and specimen selection match ledger P3–P5. Slow loading and strain-rate limitations match P6. Nakashima's development and hardware claim stays within the reported abstract evidence, without claiming detailed results or first-success priority. Horiuchi's negative-damping statement is also explicit in the [original publisher abstract](https://www.jstage.jst.go.jp/article/kikaic1979/61/584/61_584_1328/_article). The remaining historical originals were not independently reopened in this review.
- **[8], Dyke et al.:** “showed” is supported by the original author full text, Introduction, Hydraulic Actuator Modeling, Figure 4 and Conclusions. Natural velocity feedback couples the actuator and attached structure. [Author copy](https://www.researchgate.net/publication/247981840_Role_of_Control-Structure_Interaction_in_Protective_System_Design).
- **[9], Carrion and Spencer:** component modeling, CSI and model-based outer feedback are supported by the supplied ledger, Q2–Q4. The worked controller-design model needs the distinction identified above. Independent access to the report failed with access/rate-limit responses, so this conclusion is ledger-backed rather than a fresh original-body verification.
- **[10], Silva et al.:** realistic models, shared virtual tests and performance/robustness comparison are supported by archived P08 §1. The plant definition is supported by §4.2. The tracking-error arrangement is supported as the example in §§5.2–5.3, not as the only permitted architecture in §3.3. “Presented” is an appropriate attribution verb. The final sentence is a reasonable inference from the established coupling and plant definition, not an experimental degradation result attributed to Silva.
- **[11], fixed I4 context:** P07 §1 explicitly connects instability with excessive displacements and potential damage to the specimen or laboratory equipment.

## Required corrections

1. In I3 sentence 3, replace “such a model” with “a fitted model of the coupled plant”.
2. In I3 sentence 5, replace “In this benchmark” with “In the benchmark's PI example”.

## Optional preferences

None. Keep the working chronology, opening wording and paragraph handoff.

**Overall score: 4.7/5**, the rounded mean of 4, 4, 5, 5, 5 and 5. The two required corrections are local attribution clarifications. Original-body verification remains incomplete for the sources identified above.
