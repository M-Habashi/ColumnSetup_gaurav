# Checker output: v211 comment fixes (I1 first sentence, I3)

Independent check of sections A and B of draft.md. The drafter's link table was not used. Word counts include author names ("et al." = two words) and exclude reference numbers.

## 1. Link table for the draft

### I1, sentence 1 (draft: "Simplified models reduce confidence in predictions of inelastic seismic response, so experiments remain the most reliable means to evaluate it, as {citet:shing1984} noted.")

| Pair | Relation | Words that carry it | Verdict |
| --- | --- | --- | --- |
| Entry (section start → S1) | opens at the high level: why experiments | "Simplified models … so experiments remain the most reliable means" | Pass |
| Inside S1 | so (true cause: idealized models limit trust in predictions, so experiments are relied on) | "reduce confidence in predictions … so experiments remain" | Pass |
| Exit (S1 → S2) | but | "They pointed out, however, that the shake tables used for these experiments" ("They" = Shing and Mahin, the nearest plural noun) | Pass |

Source check: Shing and Mahin (1984, §1.1) say confidence in analytical predictions is limited because idealizations introduce uncertainty. "reduce confidence in" states a degree of trust, which is true to that and answers "strong statement … not yet trustworthy". 25 words. "it" (= inelastic seismic response) is inherited from the approved sentence and reads correctly. No change needed.

### I3 (draft)

| Pair | Relation | Words that carry it | Verdict |
| --- | --- | --- | --- |
| Entry (I2 "The dynamics of the actuator … must therefore be accounted for" → S1) | which means: the dynamics to be accounted for are not the actuator's alone | "couples these actuator dynamics with those of the loaded structure" | Pass (link by "these actuator dynamics", relation implicit but clear) |
| S1 → S2 | then (the coupling is put into a model) | "included this interaction in a parametric model" | Pass |
| S2 → S3 | to do this (purpose of the model) | "They used this model to design" | Pass, but see F4 |
| S3 → S4 | built on | "Building on this work, … for designing such controllers" | Pass |
| S4 → S5 | none stated | "such controllers" → "Such a controller" (both point back to S3) | **Fail** (F5) |
| S5 → S6 | which means (acting on an error that contains the measured displacement feeds it back) | S5 ends "the measured actuator displacement" → S6 "Feedback of the measured displacement closes the outer controller loop" | Pass |
| S6 → S7 | therefore (true cause: the specimen is part of the plant, so its behavior changes the plant) | "which together form its plant" → "therefore also changes the dynamics" | Pass |
| Exit (S7 → I4) | then: what happens when the specimen degrades | "changes the dynamics that the outer controller must stabilize" → I4 "the changed loop dynamics" | Pass |

## 2. Failures

**F1. I3 S1, unexplained source term and awkward article.** "a natural velocity feedback". This is Dyke et al.'s term ("a natural velocity feedback link") used without explanation. The reader has not read Dyke et al. and does not know what "natural" means here or what velocity is fed back. Without "link", the indefinite article reads awkwardly. The physical content (the velocity of the loaded structure feeds back into the actuator) is short enough to state directly.

**F2. I3 S1, stilted appositive and word echo.** "couples these actuator dynamics … , a coupling termed control–structure interaction". "couples … a coupling" repeats the word, and "termed" is stilted. "termed" can also suggest that Dyke et al. coined the term, which the brief does not support.

**F3. I3 S2, incomplete definition of the transfer system.** "a parametric model of the transfer system, which comprises the inner-loop controller, servo-valve and hydraulic actuator". The "which comprises" clause reads as the complete inventory and leaves out control–structure interaction. The interaction is attached to the model, not to the transfer system. paper2.md and the brief define the transfer system with four parts, including control–structure interaction, and Sections 2–4 use it in that sense. This is the one place the term is defined.

**F4. I3 S3, citation precision.** "They used this model to design an outer controller". The ledger (Q2 and Q4) records that Chapter 6 derives the parametric component model, while the Chapter 7 designs use a fitted rational transfer function of the complete plant, and it states that "the distinction matters". "this model" ties the design to the Chapter 6 model itself. This is a small overclaim with a one-word fix.

**F5. I3 S4 → S5, swap test and link carried by a repeated noun.** "… for designing such controllers in virtual tests." / "Such a controller acts on the tracking error …". Both "such" phrases point back to the outer controller of S3, so S4 and S5 can trade places without loss. That makes them a list. The Silva sentence interrupts the chain from the outer controller (S3) to its definition (S5), so S5 reads as the old outer-controller sentence added after the citations, which author comment 3 objected to.

**F6. I3 S4, author comment 1 only partly answered (generic benefit).** "provides the community with realistic models for designing such controllers in virtual tests". Designing controllers from models is what Carrion and Spencer already did in S3. The sentence does not say what a benchmark gives a community, which is why the author wanted it credited. Silva et al. state it: a common, realistic tracking problem on which "the community could explore a variety of solution methodologies" (preprint lines 61–64), with participants reporting performance and robustness on common evaluation criteria J1–J9 (lines 70–71, §3). The specific benefit is that controllers can be compared on the same problem.

Checked and passing:
- Redundancy removed. The impose-measure-compute step loop that I1 (Takanashi et al.) and I2 already gave is gone.
- Order Dyke → Carrion and Spencer → Silva, with "Building on this work" in place of "However" (comment 2).
- Outer controller arrives through the Carrion and Spencer model (comment 3), S3.
- No "first" or "oldest" claim for Carrion and Spencer. No claim that their earthquake tests used the feedback path.
- Closing "therefore": the real cause is in S6 (transfer system and specimen together form the plant, and S1–S2 give control–structure interaction as the reason the specimen dynamics enter it). True and adjacent.
- No repetition of I1 or I2 points. No semicolons, "whose" or "ideally". All sentences ≤ 25 words.
- Outer controller loop and plant (S6) and tracking error (S5) defined once in the brief's terms.
- Minor, not a failure: I2 and I3 both close on "therefore" with "must" ("must therefore be accounted for" / "therefore also changes … must stabilize"). They are in different roles and not neighboring sentences.

## 3. Revision (smallest changes)

### I1, first sentence (unchanged from the draft)

Simplified models reduce confidence in predictions of inelastic seismic response, so experiments remain the most reliable means to evaluate it, as {citet:shing1984} noted.

### I3, full revised paragraph

{citet:dyke} showed that the velocity of the loaded structure feeds back into these actuator dynamics, a coupling known as control–structure interaction. {citet:carrion2007} included this interaction in a parametric model of the transfer system, which also comprises the inner-loop controller, servo-valve and hydraulic actuator. They used such a model to design an outer controller that improves the tracking of the computed displacement. Building on this work, {citet:silva} presented a benchmark problem that lets the community compare such controllers in common virtual tests with realistic models. Its sample outer controller acts on the tracking error, the difference between a reference derived from the computed displacement and the measured actuator displacement. Feedback of the measured displacement closes the outer controller loop around the transfer system and specimen, which together form its plant. The behavior that motivates the physical testing of the specimen therefore also changes the dynamics that the outer controller must stabilize.

Changes and the failure each fixes:
- S1: "a natural velocity feedback couples these actuator dynamics with those of the loaded structure, a coupling termed" → "the velocity of the loaded structure feeds back into these actuator dynamics, a coupling known as" (F1, F2). Source: Dyke et al. body, "Notice the presence of the 'natural' velocity feedback in the open-loop system". The piston velocity enters the actuator flow equation (ledger Q1).
- S2: "which comprises" → "which also comprises" (F3). The transfer system now holds the interaction plus the three components, the four parts that paper2.md requires.
- S3: "this model" → "such a model" (F4).
- S4: "provides the community with realistic models for designing such controllers in virtual tests" → "lets the community compare such controllers in common virtual tests with realistic models" (F6).
- S5: "Such a controller" → "Its sample outer controller" (F5). This makes S5 depend on S4 (the benchmark) and gives a "for example" relation. Source verified by the checker in the Silva et al. preprint body (writing/ref_papers/P08/fulltext.txt): the sample PI tracking controller "is implemented as an outer loop to the built-in servo controller" (lines 469–471). Its input is the desired displacement minus the measured displacement x_m (Fig. 13, "Tracking feedback loop", lines 475–478). Section 5.3 places a phase-lead compensator "in series with the PI controller before the summing junction" (lines 502–503 and Fig. 15), so the reference is derived from the computed displacement. This matches the paper's own arrangement. The manager should add this fact to the citation evidence because the brief did not list it.
- S6, S7: unchanged.

Optional for the manager, not required: if the author wants the word "useful" itself, a supported S4 is "Building on this work, {citet:silva} presented a benchmark problem, useful to the community because controllers can be compared on it in common virtual tests." That is 25 words, but "useful" adds little beyond the stated reason.

## 4. Link table for the revision

| Pair | Relation | Words that carry it | Verdict |
| --- | --- | --- | --- |
| I1 entry (section start → S1) | high-level opening: why experiments | "Simplified models reduce confidence … so experiments remain" | Pass |
| I1 exit (S1 → S2) | but | "They pointed out, however, … these experiments" | Pass |
| I3 entry (I2 → S1) | which means: the actuator dynamics to be accounted for receive feedback from the structure they load | I2 "The dynamics of the actuator … must … be accounted for" → "feeds back into these actuator dynamics" | Pass |
| S1 → S2 | then: the coupling is built into a model | "included this interaction in a parametric model of the transfer system" | Pass |
| S2 → S3 | to do this (purpose of the model) | "They used such a model to design an outer controller" | Pass |
| S3 → S4 | built on | "Building on this work, … compare such controllers" | Pass |
| S4 → S5 | for example (the benchmark's own outer controller) | "Its sample outer controller" ("Its" = the benchmark problem) | Pass. S5 cannot move before S4. |
| S5 → S6 | which means: acting on this error feeds back the measured displacement and closes a loop | "… the measured actuator displacement." → "Feedback of the measured displacement closes the outer controller loop" | Pass |
| S6 → S7 | therefore (true cause: the specimen is inside the plant) | "which together form its plant" → "therefore also changes the dynamics" | Pass |
| I3 exit (S7 → I4) | then: the case in which the specimen degrades | "changes the dynamics that the outer controller must stabilize" → "the changed loop dynamics make the hybrid simulation susceptible to instability" | Pass |

Swap test: every adjacent pair depends on a backward reference ("these actuator dynamics", "this interaction", "such a model", "this work"/"such controllers", "Its", "the measured displacement", "therefore"). No two clauses are joined by a bare "and".

Antecedents: "these actuator dynamics" → I2 "the dynamics of the actuator". "this interaction" → S1 "control–structure interaction". "They" → Carrion and Spencer. "such a model" → a parametric model of the transfer system. "this work" → Dyke et al. and Carrion and Spencer (Silva et al. cite both). "such controllers" → outer controllers designed from such models. "Its" → the benchmark problem. "its plant" → the outer controller loop.

Claims against sources:

| Claim | Support |
| --- | --- |
| Dyke et al. showed that the velocity of the loaded structure feeds back into the actuator dynamics (control–structure interaction) | Abstract "is shown to exist which tightly couples the dynamics of the hydraulic actuator". Body Fig. 4, natural velocity feedback. Title uses control-structure interaction. |
| Carrion and Spencer included this interaction in a parametric model of the inner-loop controller, servo-valve and actuator | NSEL-006 Ch. 6, piston-velocity feedback, specimen dynamics enter the command-to-displacement function. Safe verb per brief. |
| They used such a model to design an outer controller that improves tracking | Ch. 7, fitted plant model for feedforward design and to bound the feedback gain, feedback "works to reduce the error between desired and measured signals". No "first" and no claim about the earthquake runs. |
| Silva et al. built on this work, a benchmark that lets the community compare such controllers in common virtual tests with realistic models | CSI "fully accounted for" citing Dyke et al. (1995). §3.3 names the Carrion and Spencer architecture. Lines 61–71: common realistic tracking problem, virtual RTHS, realistic hydraulic models, participants report performance and robustness on J1–J9. |
| Its sample outer controller acts on the tracking error (reference from the computed displacement minus measured displacement) | Preprint lines 469–478, Fig. 13, §5.3 lines 496–503 and Fig. 15 (checker read). |
| Terms for Sections 2–4 | Transfer system with four parts (S2). Outer controller (S3) on the tracking error (S5). Outer controller loop with plant = transfer system + specimen (S6). Each defined once. |
| Hand-off | No later result is promised. I4 opens with the changed loop dynamics under degradation. |

Word counts per sentence:
- I1 S1: 25.
- I3: S1 23, S2 24, S3 18, S4 25, S5 24, S6 21, S7 21. Total 156 words in 7 sentences (current I3: 148 words in 8 sentences, draft: 154). This is within "about the current length". If the manager wants it shorter, "the tracking of" → "tracking of" in S3 saves one word without loss.

No semicolons, no "whose", no "ideally". Every sentence ≤ 25 words.
