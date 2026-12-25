# Council rating: Opus member, v211 comment fixes (I1 first sentence, I3)

Benchmark introductions read before rating: P01 §1 (paras 1-6), P02 §1, P03 Introduction, P04 §1, P05 §1, P06 §1, P07 §1, P08 §1 (preprint lines 1-77), P09 §1, P10 §1 (supplementary), P11 §1. Evidence checked: history_research/ledger.md (P1), history_research/spencer_ledger.md (Q1-Q5), P08 fulltext §1, §3.3 (lines 267-273), §4.2 (lines 350-373), §5.2 (lines 462-483).

Counts used (reference numbers excluded): I1 8 sentences / 154 words, I2 9 / 157, I3 7 / 159. History opening I1-I3 = 24 sentences / 470 words.

## 1. Meaning: matches, 5/5

Compared with P01 §1 para 5 ("Dyke et al. [8] ... explained control-structure interaction ... Carrion [6] and Maghareh et al. [9] ... developed a parametric model ... benchmark problems were proposed ... shared testbed"), P07 §1 ("This effect not only depends on the actuator properties but also on the interaction with the physical specimen (Dyke et al., 1995)"; "model-based compensation (Carrion and Spencer, 2007)"), P06 §1 ("higher-order transfer functions are used for model-based techniques (Carrion and Spencer, 2007)"), P05 §1 and P02 §1 (Silva et al. as the benchmark that serves the community).

The new I3 says the same kind of thing as these benchmarks in the same order: CSI as a physical coupling (Dyke), a parametric transfer-system model used for controller design (Carrion and Spencer), then a community benchmark (Silva). The new I1 opening keeps the P01/P08/P09 move "experiments remain essential because models are idealized" and now uses the source's own idea of limited confidence. No departing sentence.

## 2. Citations: partly matches, 4/5

Compared with P01 §1 para 5, P07 §1, P06 §1, P08 §1 and §4.2.

Kind and placement match P01 closely: one author-named attribution per contribution, Dyke 1995 (oldest body-read CSI source) before Carrion and Spencer 2007 before Silva 2020. No recent review is used for a general statement. Citation-claim check:

- [1] "Simplified models reduce confidence in predictions ... as Shing and Mahin [1] noted." Supported. Ledger P1: S84 §1.1 "explicitly limits confidence in analytical predictions because structural/member idealizations introduce uncertainty". "Most reliable means" is close to S83 "best accumulated through experimental testing" and was already accepted in the old sentence.
- [8] "Dyke et al. [8] showed that the velocity of the loaded structure feeds back into these actuator dynamics, a coupling known as control–structure interaction." Supported. Spencer ledger Q1: piston motion adds a velocity-proportional flow term, "Notice the presence of the 'natural' velocity feedback", and the model is compared with experiments, so "showed" fits.
- [9] "Carrion and Spencer [9] included this interaction in a parametric model of the transfer system ..." Supported (Q2: Ch. 6 parametric model of servocontroller, valve, actuator and specimen with piston-velocity feedback).
- [9] "They used such a model to design an outer controller that improves the tracking of the computed displacement." Supported, and "such a model" correctly reflects that the worked designs use fitted rational transfer functions guided by the parametric model (Q2, Ch. 7; §7.3 feedback "works to reduce the error between desired and measured signals").
- [10] "Building on this work, Silva et al. [10] presented a benchmark problem ..." Partly supported. "This work" reads as Carrion and Spencer alone. Silva et al. name the Carrion-Spencer architecture only as one option for participants (§3.3, lines 270-271) and attribute their transfer-system identification to Maghareh et al. [73] and the second-order valve to Kim and Tsao [75]. What Silva explicitly builds on is Dyke: "the CSI is fully accounted for in each of the models [74]" (§4.2). Smallest fix: "Building on these studies, Silva et al. [10] ..." (covers Dyke and Carrion, and matches author comment 3).
- [10] "... provides the community with realistic models and common virtual tests to compare such controllers." Supported (§1 lines 59-72: "Participants are supplied with the framework, models, and computational codes"; "Realistic models of the hydraulic components").
- [10] "In this benchmark, the outer controller acts on the tracking error, the difference between a reference derived from the computed displacement and the measured actuator displacement." Supported for the benchmark's sample PI (§5.2, Fig. 13, "implemented as an outer loop to the built-in servo controller") but the benchmark's tracking-controller block is general (§3.3, Eq. 11). Acceptable as written; see optional preference O2.
- [10] "Feedback of the measured displacement closes the outer controller loop around the transfer system and specimen, which together form its plant." Supported (§4.2: "The control plant consists of the transfer system and the experimental substructure"). Also supported by Carrion and Spencer Ch. 7 (plant G_xu).

Note for the author, not a correction: comment 4 calls the Spencer citation "the oldest that describes parametric dynamics of the actuator". The ledger (Q4) finds the earliest body-read parametric actuator derivation in Dyke et al. 1995 itself (Spencer is a coauthor). Carrion and Spencer 2007 is the earliest located RTHS source that uses a parametric plant model for outer tracking-control design. The draft correctly makes no "oldest" or "first" claim.

## 3. Length: matches, 5/5

Compared with P01 §1 paras 1-5 (684 words, 26 sentences before its stability literature), P01 para 5 alone (168 words, 8 sentences), P09 §1 history (about 4 paragraphs), P08 §1 (3 paragraphs before the benchmark motivation).

The I1-I3 history is 470 words in 24 sentences. I3 (159 words, 7 sentences) matches P01's equivalent Dyke-Carrion-benchmark paragraph (168 words, 8 sentences). Sentences are 18-26 words in I3, within the benchmarks' range and the 25-word guide except S4 and S5 at 26 (counting "control–structure" as one word); not a departure worth fixing.

## 4. Flow of ideas: partly matches, 4/5

Compared with P01 §1 (experiments indispensable → full-scale infeasible → HS late 1960s → partitioning → RTHS → transfer-system performance and instability → Dyke CSI → Carrion parametric model → benchmarks → stability literature) and P07 §1 (shake table → RTHS → transfer-system dynamics depend on the specimen (Dyke) → delay as negative damping → compensation (Carrion and Spencer) → online indicators).

The draft follows the P01 order almost exactly and moves from history to the specific problem (the specimen inside the outer controller plant), which then hands off to degradation in I4. One departure: the definition of the outer controller loop (S5-S6) is attached to the benchmark, so the reader meets "outer controller" in the Carrion-Spencer sentence (S3) but learns what it acts on only after the Silva sentence. P01 keeps the model-based controller work together and places the benchmark after it.

- Departing: "In this benchmark, the outer controller acts on the tracking error, ..." Smallest fix: see required correction R2 (move S5-S6 directly after S3, before the Silva sentence).

## 5. Transitions: partly matches, 4/5

Compared with P01 §1 para 5 ("For instance", "Further", "Recognizing the need for collaborative progress", "These benchmarks have engaged") and P07 §1 (each sentence opens on the previous one's term).

Entry from I2 is strong: "must therefore be accounted for in displacement control" → "feeds back into these actuator dynamics". S1→S2 ("this interaction"), S2→S3 ("They used such a model"), S4→S5 ("In this benchmark"), S5→S6 (measured displacement), S6→S7 ("therefore") and the exit to I4 ("changes the dynamics that the outer controller must stabilize" → "the changed loop dynamics") all carry a real relation. I1 S1→S2 ("They pointed out, however") is unchanged and works. Departures:

- "Building on this work, Silva et al. [10] ..." The singular antecedent is ambiguous and the stated relation is only weakly supported for Carrion and Spencer. Fix: "Building on these studies," (R1).
- "... a parametric model of the transfer system, which also comprises the inner-loop controller, servo-valve and hydraulic actuator." "Also" relative to what is unclear on first reading, and "which" can attach to the model or the transfer system. Smallest fix: "... in a parametric model of the transfer system, together with the inner-loop controller, servo-valve and hydraulic actuator that form it." or drop "also" (O1).
- "Simplified models reduce confidence in predictions of inelastic seismic response, ..." Models do not reduce confidence by themselves; their idealizations limit it. Smallest fix: "The idealizations in analytical models limit confidence in predictions of inelastic seismic response, ..." (O3). Optional because the current wording is understandable and answers comment 1.

## 6. Author comments: partly matches, 4/5

1. "strong statement, can be inaccurate, maybe? are not yet trustworthy? maybe?" Answered. "Uncertain" is replaced by "reduce confidence", which softens the claim and follows the source wording rather than pasting the note.
2. "this is redundancy ... refer to it as a benchmark that has been useful for the community by providing... mention the dyke work first because silva's work was built on it ... citation of the work done by spencer ... parametric model of the actuators and servo valve" Answered. The redundant description of the displacement-controlled arrangement is gone, Dyke comes first, Carrion and Spencer supply the parametric model with servo-valve, and the benchmark is framed as providing the community with models and common tests.
3. "no the correct connection here, silvas work was built on it" Mostly answered. "However" is gone and "Building on this work" states the built-on relation, but "this work" points to Carrion and Spencer, while the comment (and Silva §4.2) points to Dyke. R1 closes it.
4. "think again about this connection. this should be combined with the spencer citation, the oldest that describes parametric dynamics of the actuator" Partly answered. S3 ties the outer controller to Carrion and Spencer, but the old sentences 5-8 (tracking error, outer loop, plant) are now attached to the Silva benchmark ("In this benchmark, ..."), not to the Spencer citation. Carrion and Spencer Ch. 7 supports both: the plant G_xu(s) is the closed inner loop, actuator and specimen, and §7.3 feeds back desired minus measured displacement. R2 closes it.

## Overall score: 4/5

The draft reproduces the benchmark move of P01 para 5 with the right sources in the right order, at the right length, and its citations are supported. Two small changes bring it fully in line with comments 3 and 4.

## Required corrections

- **R1.** "Building on this work, Silva et al. [10] presented ..." → "Building on these studies, Silva et al. [10] presented ...". Reason: Silva et al. explicitly build on Dyke (CSI in every model, §4.2) and cite Carrion and Spencer only as an architecture option (§3.3). Also completes author comment 3.
- **R2.** Answer comment 4 by moving the outer-controller description to the Carrion-Spencer citation. Smallest reorder: S1, S2, S3, then "The outer controller acts on the tracking error, the difference between a reference derived from the computed displacement and the measured actuator displacement." (drop "In this benchmark,"), then S6 unchanged, then the Silva sentence with R1, then the closing sentence with its own cause because "therefore" no longer follows the plant sentence: "Because the specimen forms part of the plant, the behavior that motivates its physical testing also changes the dynamics that the outer controller must stabilize." Exit to I4 is unchanged. The Silva sentence then links back through "such controllers" and can name the plant ("realistic models of the transfer system and specimen") if a firmer link is wanted. Support: Carrion and Spencer Ch. 7 (plant G_xu, §7.3 error feedback); Silva §4.2 (control plant).

## Optional preferences

- **O1.** Drop "also" in "which also comprises", or rephrase as in criterion 5, so the transfer-system inventory reads cleanly.
- **O2.** If S5 keeps "In this benchmark", consider "In the benchmark's sample design" since the benchmark's tracking-controller block is general (§3.3, Eq. 11). Not needed if R2 is applied.
- **O3.** I1 S1: "Simplified models reduce confidence" → "The idealizations in analytical models limit confidence", closer to S84 §1.1 and causally exact.
- **O4.** For the author: if the "oldest parametric actuator model" in comment 4 matters, Dyke et al. 1995 already contains a linearized valve-actuator model (spencer_ledger Q1, Q4). The draft could say "Building on the actuator model of Dyke et al. [8], Carrion and Spencer [9] ..." only if the author wants that credit; the current attribution is accurate without it.
