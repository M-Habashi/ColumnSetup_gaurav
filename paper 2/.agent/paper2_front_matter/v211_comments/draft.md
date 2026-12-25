# Drafter output: v211 comment fixes (I1 first sentence, I3)

Word counts exclude reference placeholders. "et al." counts as two words.

## A. I1, revised first sentence and full paragraph

**Old first sentence:** Simplified models make analytical predictions of inelastic seismic response uncertain, so experiments remain the most reliable means to evaluate it, as {citet:shing1984} noted.

**New first sentence:** Simplified models reduce confidence in predictions of inelastic seismic response, so experiments remain the most reliable means to evaluate it, as {citet:shing1984} noted.

**Full revised I1 (only sentence 1 changed):**

Simplified models reduce confidence in predictions of inelastic seismic response, so experiments remain the most reliable means to evaluate it, as {citet:shing1984} noted. They pointed out, however, that the shake tables used for these experiments limit the size, weight and strength of the tested structure. Such tests are therefore often run at significantly reduced scales. Hybrid simulation addresses this limitation by calculating the dynamic response numerically while actuators, instead of a shake table, load the tested structure. This approach was applied as early as 1969, when {citet:hakuno1969} used an analog computer to calculate the dynamic response of a cantilever beam. This calculation used the restoring force measured from the beam instead of an assumed hysteresis law. {citet:takanashi1975} then coupled a digital computer on-line to hydraulic actuators. At each time step, the actuators imposed the computed displacement, and the measured response returned to the calculation of the next step.

Notes on the choice:
- "reduce confidence in" follows the source (Shing and Mahin 1984, §1.1: confidence in analytical predictions is limited because idealizations introduce uncertainty). It states a degree, not that every prediction is wrong, which answers "strong statement".
- "limit confidence" was avoided because sentence 2 uses "limit the size". "introduce uncertainty into" was avoided because it keeps the word family the author flagged.
- "analytical" was dropped to stay at 25 words. Predictions from models are analytical by definition. If the author wants it back: "Simplified models reduce confidence in analytical predictions of inelastic seismic response, so experiments remain the most reliable means to evaluate it, as … noted." (26 words).

## B. I3, full revised paragraph

{citet:dyke} showed that a natural velocity feedback couples these actuator dynamics with those of the loaded structure, a coupling termed control–structure interaction. {citet:carrion2007} included this interaction in a parametric model of the transfer system, which comprises the inner-loop controller, servo-valve and hydraulic actuator. They used this model to design an outer controller that improves the tracking of the computed displacement. Building on this work, {citet:silva} presented a benchmark problem that provides the community with realistic models for designing such controllers in virtual tests. Such a controller acts on the tracking error, the difference between a reference derived from the computed displacement and the measured actuator displacement. Feedback of the measured displacement closes the outer controller loop around the transfer system and specimen, which together form its plant. The behavior that motivates the physical testing of the specimen therefore also changes the dynamics that the outer controller must stabilize.

Seven sentences, 154 words (current I3: eight sentences, 148 words). The closing sentence is kept verbatim.

## C. Reader questions, proposition chains, link tables, word counts

### I1

**Reader question (opening of the Introduction):** Why does structural earthquake engineering need hybrid simulation, and where did it come from?

**Proposition chain**
1. Simplified models reduce confidence in predictions of inelastic seismic response, so experiments remain the most reliable means (Shing and Mahin).
2. **but** shake tables limit the size, weight and strength of the tested structure.
3. **therefore** tests are often run at reduced scales.
4. **to do this (address the limitation)** hybrid simulation computes the response numerically while actuators load the structure.
5. **for example** Hakuno et al. applied it in 1969 with an analog computer on a cantilever beam.
6. **which means** the calculation used the measured restoring force instead of an assumed hysteresis law.
7. **then** Takanashi et al. coupled a digital computer on-line to hydraulic actuators.
8. **which means (how the coupling works)** at each step the actuators imposed the computed displacement and the measured response returned to the next step.

**Link table**

| Pair | Relation | Words that carry it |
| --- | --- | --- |
| Entry (Introduction heading → S1) | opens the section at the high level (why experiments) | "Simplified models … so experiments remain the most reliable means" |
| S1 → S2 | but | "They pointed out, however, … these experiments" ("They" = Shing and Mahin, "these experiments" = experiments in S1) |
| S2 → S3 | therefore | "Such tests are therefore … reduced scales" |
| S3 → S4 | to do this (addresses) | "Hybrid simulation addresses this limitation" |
| S4 → S5 | for example (earliest application) | "This approach was applied as early as 1969" |
| S5 → S6 | which means | "This calculation used the restoring force measured from the beam" |
| S6 → S7 | then | "{citet:takanashi1975} then coupled a digital computer" (analog → digital) |
| S7 → S8 | which means (operation of the coupling) | "At each time step, the actuators imposed the computed displacement" |
| Exit (S8 → I2) | to do this (purpose) | I2: "To reduce the size of the physical test, … substructuring for on-line tests" picks up the on-line test of S7–S8 |

**Word count per sentence:** 25, 22, 10, 22, 25, 16, 12, 22 (total 154). Only S1 changed. No semicolons, no "whose", no "ideally".

**Claims about later sections:** none.

### I3

**Reader question (after I2 ends with "The dynamics of the actuator that imposes the computed displacement must therefore be accounted for in displacement control."):** How have these actuator dynamics been modeled and compensated, and what does that make the outer controller depend on?

**Proposition chain**
1. Dyke et al. showed that a natural velocity feedback couples the actuator dynamics with those of the loaded structure (control–structure interaction). Relation to I2: **which means** accounting for the actuator dynamics also means accounting for the structure it loads.
2. **then (next step, built on 1)** Carrion and Spencer included this interaction in a parametric model of the transfer system (inner-loop controller, servo-valve, hydraulic actuator).
3. **to do this (purpose of the model)** they used this model to design an outer controller that improves tracking of the computed displacement.
4. **built on** Silva et al. presented a benchmark problem that provides the community with realistic models for designing such controllers in virtual tests.
5. **which means (what such a controller acts on)** the outer controller acts on the tracking error, the reference derived from the computed displacement minus the measured actuator displacement.
6. **so (consequence of feeding back the measured displacement)** feedback of the measured displacement closes the outer controller loop around the transfer system and specimen, which form its plant.
7. **therefore** the behavior that motivates physical testing of the specimen also changes the dynamics the outer controller must stabilize.

**Link table**

| Pair | Relation | Words that carry it |
| --- | --- | --- |
| Entry (I2 last sentence → S1) | which means (specifies what accounting for the actuator dynamics involves) | I2 "The dynamics of the actuator … must … be accounted for" → S1 "couples these actuator dynamics with those of the loaded structure" |
| S1 → S2 | then / built on (the coupling is put into a model of the whole transfer system) | "included this interaction in a parametric model of the transfer system" |
| S2 → S3 | to do this (purpose of the model) | "They used this model to design an outer controller" |
| S3 → S4 | built on | "Building on this work, … for designing such controllers" |
| S4 → S5 | which means (what such a controller acts on) | "Such a controller acts on the tracking error" |
| S5 → S6 | so (feeding back the measured displacement closes the loop) | S5 ends "the measured actuator displacement" → S6 opens "Feedback of the measured displacement closes the outer controller loop" |
| S6 → S7 | therefore | "which together form its plant" → "The behavior that motivates the physical testing of the specimen therefore also changes the dynamics" |
| Exit (S7 → I4) | then (consequence when the specimen degrades) | S7 "changes the dynamics that the outer controller must stabilize" → I4 "When the specimen degrades …, the changed loop dynamics make the hybrid simulation susceptible to instability" |

**Causal-word check (step 7)**
- S7 "therefore": the real cause is S6. The specimen sits inside the plant of the outer controller loop, and S1 established through control–structure interaction that its dynamics couple with the actuator. A change in specimen behavior therefore changes the plant. Adjacent and true.
- S3 "to design": purpose of a design choice, not stated as a cause.
- No "so", "because" or "thus" elsewhere.

**Swap test (step 6):** S1/S2 cannot swap ("this interaction" needs S1). S2/S3 cannot swap ("this model"). S3/S4 cannot swap ("this work", "such controllers"). S4/S5: S5 depends on "such controllers", and S5 must sit before S6 because S6 opens with the measured displacement that S5 ends on. S6/S7 cannot swap ("therefore" needs S6). No bare "and" joining clauses.

**Antecedent check (step 3):** "these actuator dynamics" → I2 "the dynamics of the actuator". "this interaction" → S1 "control–structure interaction". "They", "this model" → Carrion and Spencer, their parametric model. "this work" → the modeling and design work of S1–S3. "such controllers", "Such a controller" → the outer controller of S3. "its plant" → the outer controller loop.

**Word count per sentence:** S1 24, S2 23, S3 17, S4 25, S5 23, S6 21, S7 21 (total 154). No semicolons, no "whose", no "ideally".

**Claims about later sections and sources (step 8)**

| Claim in draft | What the brief/source supports |
| --- | --- |
| Dyke et al.: natural velocity feedback couples actuator and structure, control–structure interaction | Brief: abstract quote "a natural velocity feedback link … tightly couples the dynamics of the hydraulic actuator" with the structure. Title uses "control-structure interaction". |
| Carrion and Spencer: parametric model of inner-loop controller, servo-valve, actuator, including the interaction | Brief Ch. 6: parametric, linearized model of inner servo-controller, servo-valve, actuator and specimen with piston-velocity feedback. |
| Carrion and Spencer used this model to design an outer controller that improves tracking | Brief Ch. 7 and safe verb "used this model to design": fitted plant model used for feedforward design and to bound the gain of proportional feedback that "works to reduce the error between desired and measured signals". No claim that their earthquake tests used the feedback path, no "first". |
| Silva et al. built on this work, benchmark gives community realistic models for designing such controllers in virtual tests | Brief: CSI "fully accounted for" citing Dyke et al. (1995), Carrion and Spencer (2007) architecture named as an option, "the framework, models, and computational codes", realistic hydraulic models, virtual RTHS, sample tracking controller "implemented as an outer loop to the built-in servo controller". |
| Terms for Sections 2–4: transfer system (with control–structure interaction), outer controller on the tracking error, outer controller loop, plant = transfer system + specimen | All defined once in S2, S5, S6, using the brief's exact terms. |
| Closing hands off to I4 | I4 opens with the changed loop dynamics under degradation. No result of a later section is promised. |

## D. Author comments and how the draft answers them

1. **I1 "uncertain": "strong statement, can be inaccurate, maybe? are not yet trustworthy?"** "make … predictions … uncertain" → "reduce confidence in predictions". This states a degree of trust, as the author suggested, and follows Shing and Mahin's "confidence … is limited".
2. **I3 comment 1, redundancy:** the re-explanation of the step loop ("imposes the computed interface displacement … force is measured and returned … computes the next displacement") is removed. I1 (Takanashi) and I2 already give it.
3. **I3 comment 1, Silva as a benchmark useful to the community:** S4 credits Silva et al. for a benchmark problem "that provides the community with realistic models for designing such controllers in virtual tests". The draft states what the benchmark provides rather than asserting "has been useful", because the verified usefulness quote in Silva et al. is about benchmark problems in general. If the author wants the word, a supported form is "… presented a benchmark problem, a format that has helped research communities advance a topic, …", but this adds length.
4. **I3 comment 1, Dyke first because Silva built on it:** Dyke et al. now opens the paragraph and Silva et al. follows with "Building on this work".
5. **I3 comment 1, Spencer parametric model of actuator and servo-valve:** S2 cites Carrion and Spencer for the parametric model of the inner-loop controller, servo-valve and hydraulic actuator that includes control–structure interaction.
6. **I3 comment 2, "However" is the wrong connection:** "However" is gone. Dyke → Carrion and Spencer → Silva are linked by "included this interaction", "used this model" and "Building on this work".
7. **I3 comment 3, combine the outer controller with the Spencer citation:** the outer controller now arrives through Carrion and Spencer's model (S3: "They used this model to design an outer controller …"), instead of being bolted on after the citations. Its tracking error and loop are then defined from it (S5, S6).
   - Note for the manager: the author calls the Spencer source "the oldest that describes parametric dynamics of the actuator". Dyke et al. (1995) already linearized the valve flow and actuator equations. The draft therefore makes no "oldest" or "first" claim and credits Carrion and Spencer only for the transfer-system model and the controller design.
