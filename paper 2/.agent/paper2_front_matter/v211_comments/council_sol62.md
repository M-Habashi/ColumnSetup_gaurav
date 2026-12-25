# Council review of Paper 2 v211

## 1. Meaning — partly matches, 4/5

**Benchmarks compared.** P01 §1, opening through the transfer-system literature, and P10 §1, opening paragraph, establish the need for experiments and trace hybrid simulation to its early development. P07 §1, opening and synchronization discussion, and P09 §1, lines 67–112, connect limitations of conventional testing and slow loading to hybrid simulation and real-time execution. P03 Introduction, RTHS and control paragraphs, and P11 §1, opening, then connect specimen–actuator interaction with tracking and stability. I1 and I2 follow that progression. I3 adds the outer controller loop that the degradation problem in I4 requires.

- **I1.4** — “Hybrid simulation addresses this limitation by calculating the dynamic response numerically while actuators, instead of a shake table, load the tested structure.” P03 and P10 include shake tables among possible transfer systems. Scope the statement to actuator-based hybrid simulation and present it as an alternative to conventional shake-table testing.
- **I3.7** — “The behavior that motivates the physical testing of the specimen therefore also changes the dynamics that the outer controller must stabilize.” The preceding sentence establishes that specimen dynamics affect the plant. The draft blurs that dependence with a change during the test and leaves the object of stabilization vague. The smallest repair is “Specimen stiffness therefore affects the dynamics of the outer controller loop.” I4 can then explain what happens when stiffness changes.

## 2. Citations — partly matches, 4/5

**Benchmarks compared.** P10 §1 opens with original historical attribution, P06 §1 credits early work on substructuring, real-time execution, and model-based compensation at the corresponding claims, and P07 §1 cites Dyke et al. for the specimen’s effect on actuator tracking and Carrion and Spencer for model-based compensation. P01 §1, transfer-system literature paragraph, similarly separates the physical coupling, model development, and benchmark purposes. The draft generally follows this practice.

- **[1] Shing and Mahin.** “Noted” is supported. The 1984 report §1.1, pp. 1–2, explicitly links structural and member idealizations to limited confidence and uses “most reliable means” for experimental evaluation of inelastic behavior. It also supports the size, weight, and strength limits and significantly reduced test scales in I1.2–3. [Original report](https://nehrpsearch.nist.gov/static/files/NSF/PB84190644.pdf)
- **[2] Hakuno et al. and [3] Takanashi et al.** The historical ledger verifies the 1969 analog cantilever test and measured restoring-force substitution on pp. 1–2, and the 1975 digital computer, hydraulic actuators, and stepwise feedback on p. 83. “As early as” and “then” avoid a priority claim. [Historical evidence ledger](<C:/Users/Victus/Desktop/folder_working/a purdue/aa reasearch/Gaurav Setup/ColumnSetup_gaurav/writing/.agent/paper2_front_matter/history_research/ledger.md>)
- **[8] Dyke et al.** “Showed” is supported by the hydraulic model and the experimental comparisons. In Fig. 4 and Eqs. (5)–(12), piston velocity enters the hydraulic continuity relation and affects actuator force. [Dyke et al.](https://doi.org/10.1061/%28ASCE%290733-9399%281995%29121%3A2%28322%29)
- **[9] Carrion and Spencer.** I3.2 is supported by Ch. 6, which includes the inner servocontroller, servo-valve dynamics, hydraulic actuator, and specimen coupling. The wording in I3.3 overstates the link between that component model and the actual design. “They used such a model to design an outer controller that improves the tracking of the computed displacement.” Ch. 7 uses fitted command-to-displacement models for modified-inverse feedforward and to bound the proportional tracking-error feedback gain. The feedback was tested with prescribed references, and the earthquake run in §8.3 used zero outer feedback gain. Name the fitted model and the two design roles. [Carrion and Spencer, NSEL-006](https://hdl.handle.net/2142/3629)
- **[10] Silva et al.** “Presented” and the benchmark’s realistic models and common virtual tests are supported by P08 §1. The wording in I3.4 overstates the lineage. “Building on this work, Silva et al. [10] presented a benchmark problem that provides the community with realistic models and common virtual tests to compare such controllers.” P08 §4.2 explicitly credits Dyke et al. for control–structure interaction. P08 §3.3 lists Carrion and Spencer’s feedforward–feedback architecture as an option for participants. Tie the benchmark to the shared coupling and preserve its scope for comparing different tracking controllers. Also narrow I3.5, quoted under criterion 5, to Silva’s sample controller. The PI example uses desired minus measured actuator displacement in §5.2 and an optional phase-lead prefilter is added in §5.3. The coupled plant in I3.6 is supported by §§3.3 and 4.2. [P08 author preprint](<C:/Users/Victus/Desktop/folder_working/a purdue/aa reasearch/Gaurav Setup/ColumnSetup_gaurav/writing/ref_papers/P08/fulltext.txt>)
- **Fixed context [4]–[7] and [11].** The historical ledger supports the substructuring development and shear-wall example [4], the slow-loading caveat [5], and the negative-damping result [7]. The original abstract for [6] supports the named real-time hardware. The ledger’s access to [6] stops at the abstract. For [11], P07 §1 supports the damage hazard using a conditional formulation. In “Gálmez and Fermandois [11] pointed out that instability produces excessive displacements that can damage the specimen or the laboratory equipment,” use “can produce” if I4 is reopened. [P07, §1](https://doi.org/10.3389/fbuil.2020.00134)

## 3. Length — matches, 4/5

**Benchmarks compared.** I1–I2 together have 17 sentences and 311 words, excluding citation markers. P01 §1, first four paragraphs through real-time control, has about 18 sentences and 508 words. P08 §1, opening through the variants of hybrid simulation, has about 8 sentences and 236 words. P09 §1, lines 67–99, has about 10 sentences and 276 words. P04 §1 takes about 183 words and seven sentences to move from the definition to its degradation framework, with minimal history. The draft uses short sentences to provide a more granular chronology. The benchmark range supports keeping that chronology.

I3 drops from eight sentences to seven and grows from 148 to 159 words. Its fourth and fifth sentences, quoted under criteria 2 and 5, are the longest at 26 words each. The attribution and controller-scope fixes can shorten both.

## 4. Flow of ideas — matches, 4/5

**Benchmarks compared.** P01 §1 moves from experiment feasibility through hybrid simulation and actuator control to stability. P02 §1 moves from realistic testing and actuator coupling to the resources and purpose of the benchmark. P05 §1 connects the need for tracking control to Silva’s benchmark, and P11 §1 connects the coupled plant to desynchronization and compensation. The proposed sequence fits these moves. Dyke now establishes the coupling before Carrion and Spencer model it, Silva supplies a common test problem, and the specimen-dependent plant leads into I4.

The local departure is I3.5, quoted below. The paragraph moves from what the benchmark gives the community to a controller introduced as if it characterized the benchmark as a whole. Identify the sample PI controller so the sentences that follow can establish the plant and explain why specimen stiffness matters.

## 5. Transitions — partly matches, 3/5

**Benchmarks compared.** P07 §1 links the test procedure to synchronization and then to compensation and online safety monitoring. P06 §1 links the need for synchronization to model-based and then adaptive compensation. P10 §1 moves from the limited number of physical specimens to the modeling problem created by similar components. Their transitions name the relation that makes the next point necessary.

- The facility limit carries I1 into hybrid testing, and the early digital experiment leads naturally to substructuring in I2. I2’s actuator dynamics lead directly to Dyke in I3. I3.2–4 need the more specific model and lineage links in criterion 2. “Such a model” obscures the shift to fitted plant models, and “Building on this work” leaves the shared coupling unnamed.
- **I3.5** — “In this benchmark, the outer controller acts on the tracking error, the difference between a reference derived from the computed displacement and the measured actuator displacement.” “In Silva et al.’s sample PI controller” is the needed scope. The error definition can then lead directly to I3.6, where measured displacement closes the outer loop around the coupled plant.
- The exit from I3 needs the physical link in I3.7. Naming specimen stiffness gives “the changed loop dynamics” in I4 a specific antecedent.

## 6. Author comments — partly matches, 4/5

**Benchmarks compared.** P01 §1, transfer-system literature paragraph, provides the closest precedent for the Dyke–modeling–benchmark order. P02 §1 reports actual community use of Silva’s benchmark, P08 §1 states what participants receive, and P07 §1 gives a concrete example of adopting it. P07 §1 and P08 §1 also ground the opening motivation in practical testing and modeling limits.

1. **Answered.** “Reduce confidence” states the limit on confidence in model predictions. The testing conclusion reflects the cited report.
2. **Answered in substance.** The repeated interface and force-feedback description is gone. Dyke comes first, Carrion and Spencer supply the parametric model, and Silva is credited for supplying realistic models and shared virtual tests. P02 and P07 support the intended community value.
3. **Partly answered.** “no the correct connection here, silvas work was built on it” The draft removes the false contrast and fixes the order. Naming the inherited control–structure interaction would state the supported technical connection and resolve the broad referent of “this work.”
4. **Partly answered.** “think again about this connection. this should be combined with the spencer citation, the oldest that describes parametric dynamics of the actuator” The Carrion and Spencer citation now connects modeling and control. I3.3 still obscures the fitted model used for controller design and I3.5 assigns the feedback architecture too broadly to the benchmark. Carrion and Spencer is the earliest body-verified Spencer-coauthored source located in the supplied evidence for the combined RTHS modeling and outer tracking-control role. Dyke provides earlier parametric actuator modeling with a static valve relation. The draft appropriately leaves absolute priority open. [Spencer evidence ledger](<C:/Users/Victus/Desktop/folder_working/a purdue/aa reasearch/Gaurav Setup/ColumnSetup_gaurav/writing/.agent/paper2_front_matter/history_research/spencer_ledger.md>)

## Overall — 3.8/5

Equal-weight mean of all six criteria. The comparison covers all eleven archived introductions, including the supplementary P10. The rating uses the archived source versions, including the P08 author preprint.

**Required corrections**

1. Scope I1.4 to actuator-based hybrid simulation.
2. In I3.3, identify the fitted command-to-displacement models and distinguish feedforward design from the outer feedback gain calculation.
3. In I3.4–5, name control–structure interaction as the link to the earlier work and identify Silva’s tracking-error loop as the sample implementation.
4. In I3.7, connect specimen stiffness to the dynamics of the outer controller loop, which I4 then links to instability. If the fixed I4 text is reopened, preserve the conditional wording of [11].

**Optional preferences**

- Add “in 1975” to I1.7 to make the transition from the 1969 analog work to the documented digital implementation explicit.
- In I3.1, specify “actuator force dynamics” to name the part of the hydraulic model affected by velocity feedback.
