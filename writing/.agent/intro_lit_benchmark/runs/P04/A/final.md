# P04/A refined writing trial

## Manuscript prose

### Refined complete introduction and integrated literature review

Assessing infrastructure under earthquake loading requires accounting for the condition of its components when the event occurs. In a building protected by rubber seismic isolators, the relevant question is how much protection the system retains as those components deteriorate. Component tests can characterize a changed condition, but the consequences for the building also depend on interactions with the remaining structure. An assessment must therefore connect deterioration of a selected component to the dynamic response of the coupled system. This problem involves two time scales: the brief loading event and the longer interval over which the component condition evolves.

Real-time hybrid simulation (RTHS) connects physical component behavior to a numerical representation of the remaining structure through interface motion and restoring-force exchange. Silva et al. [1] formulate this coupling for a three-story building benchmark and implement virtual RTHS using models of the specimen and transfer system. They distinguish real-time execution from extended-time testing when loading-rate effects matter. This provides a basis for retaining the relevant dynamic interactions while testing a selected component. Extending the assessment to aging also requires a procedure for generating successive component conditions and interpreting the interval between them.

Existing hybrid methods already address evolving nonlinear response. Ou et al. [2] use measured specimen displacement and restoring force to identify parameters and update similar components represented numerically. Their five-story steel-frame study compares hybrid simulation with shake-table measurements using phenomenological and finite-element models. Updating improves the frequency-domain response, while energy-dissipation errors and residual-drift discrepancies expose limitations associated with model choice. These findings distinguish parameter updating from correcting an inadequate constitutive representation. The study addresses response during seismic loading, providing a useful comparison for an assessment that instead changes environmental exposure between dynamic tests.

Hashemi et al. [3] provide a closer precedent for assessment across altered specimen conditions. They test an initial RC column and the column after earthquake damage and CFRP repair, then use calibrated numerical models to compare collapse fragility. Their extended-time tests do not retain strain-rate effects. This establishes overlap in repeated testing and risk assessment, with a different intervention from accelerated environmental aging.

For long-term deterioration, waiting for natural aging to produce measurable changes can occupy a testbed for months or years. Accelerated degradation (AD) can instead be incorporated as a conditioning stage between short dynamic tests. This arrangement separates the generation of a degraded condition from assessment of its consequences within the coupled system. It also makes the feasibility of producing observable degradation relevant to selection of the experimental substructure. A service-time interpretation requires an acceleration relation appropriate to the material and exposure mechanism. Without that relation, the directly assessed quantity is performance at the imposed degradation states. Keeping this distinction explicit connects the practical advantage of shorter conditioning to the physical meaning of the resulting performance history.

The comparison of degraded states requires consistent performance measures and failure criteria. Vamvatsikos and Cornell [4] formulate incremental dynamic analysis in terms of nonlinear response to scaled earthquake records and variation across records. This provides a foundation for distinguishing excitation intensity, response and capacity. In deterioration assessment, component condition introduces an additional variable, and specimen variability can further affect the distribution of performance. The engineering question is how to connect a sequence of imposed degradation states to coupled dynamic response and a defined loss-of-function threshold.

This study develops a framework combining AD with RTHS and introduces degradability as an additional criterion for selecting the experimental substructure. A nominal-state test is followed by alternating conditioning stages and short-duration loading tests until a specified failure criterion is reached. An illustrative application evaluates a three-story building with rubber seismic isolators through virtual RTHS, with elevated relative humidity considered as the conditioning approach in the proposed workflow. At the reported 120-day state, the virtual results show transmissibility greater than one at the dominant frequencies of the earthquake used, indicating loss of isolation capacity under that excitation. A batch with simulated manufacturing uncertainty illustrates fragility-curve construction and reliability-based assessment. These numerical results demonstrate how the proposed sequence relates component deterioration to system performance.

### Numbered references

1. Silva, Christian E., Daniel Gomez, Amin Maghareh, Shirley J. Dyke, and Billie F. Spencer Jr. (2019). *Benchmark control problem for real-time hybrid simulation*. Author preprint dated February 6, 2019, Updated_V23, official companion archive. Associated journal publication: *Mechanical Systems and Signal Processing*, 135 (2020), 106381. [DOI](https://doi.org/10.1016/j.ymssp.2019.106381). Version read: the 2019 preprint.
2. Ou, Ge, Ge Yang, Shirley Dyke, and Bin Wu (2020). Investigation of Hybrid Simulation With Model Updating Compared to an Experimental Shake Table Test. *Frontiers in Built Environment*, 6, 103. [Publisher original](https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2020.00103/full). DOI: 10.3389/fbuil.2020.00103. Version read: publisher version of record.
3. Hashemi, M. Javad, Yassamin Al-Ogaidi, Riadh Al-Mahaidi, Robin Kalfat, Hing-Ho Tsang, and John L. Wilson (2017). Application of Hybrid Simulation for Collapse Assessment of Post-Earthquake CFRP-Repaired RC Columns. *Journal of Structural Engineering*, 143(1), 04016149. [DOI](https://doi.org/10.1061/(ASCE)ST.1943-541X.0001629). [Original article copy read](https://pdfs.semanticscholar.org/2dd0/fb278db71b108d2d90efd2c53be599aaab9f.pdf). Version distinction is recorded below.
4. Vamvatsikos, Dimitrios, and C. Allin Cornell (2002). Incremental dynamic analysis. *Earthquake Engineering & Structural Dynamics*, 31(3), 491–514. [DOI](https://doi.org/10.1002/eqe.141). [Accepted preprint read](https://www.researchgate.net/profile/Dimitrios-Vamvatsikos/publication/227618756_Incremental_Dynamic_Analysis/links/5acf9d59aca2723a334694ac/Incremental-Dynamic-Analysis.pdf). First online publication: December 19, 2001. Print publication: March 2002.

### Sentence repairs

**Opening replacement:** Real-time hybrid simulation (RTHS) couples a physical component to a numerical representation of the remaining structure through interface motion and restoring-force exchange, as formulated by Silva et al. [1].

**Middle replacement:** For degradation assessment, the additional question is how the coupled system responds as the condition of its physical component evolves between loading events.

**Closing replacement:** The present study develops a framework linking accelerated changes in a selected component to repeated RTHS assessments of system performance.

### Repaired weak paragraph

RTHS couples experimental component behavior to the response of a numerical substructure, as formulated by Silva et al. [1]. Ou et al. [2] demonstrate that hybrid simulation with model updating can incorporate evolving nonlinear behavior, while also showing that parameter updates do not eliminate errors associated with an inadequate constitutive model. The question considered here is how to generate successive deterioration states within a practical testing period and assess their consequences for the coupled system. This study combines accelerated degradation with RTHS and illustrates the sequence through virtual tests of rubber seismic isolators in a three-story building. The evidence concerns the simulated application and manufacturing variability represented in that application.

---

## Separate research and revision audit

### Refined proposition outline

| Paragraph | Reader's question | Supported propositions | Forward relation |
|---|---|---|---|
| 1 | What must an aging assessment explain? | Component condition and system interaction jointly define the present assessment problem. The brief supplies the isolator application. | Establish why coupled dynamic testing is relevant. |
| 2 | What does RTHS supply? | Interface coupling, appropriate execution time scale and a virtual implementation are documented by the original benchmark. | A dynamic coupling scheme still needs a conditioning sequence. |
| 3 | What can model updating already do? | Measurements update numerical counterparts. Model-form limitations remain distinct from parameter identification. | Compare a method that changes specimen condition between tests. |
| 4 | Does the nearest accessed comparison already overlap the aim? | The source establishes a relevant precedent. Its intervention and execution time scale define the scope distinction. | Motivate accelerated environmental conditioning without claiming all prior methods omit degradation. |
| 5 | How can slow condition changes be studied within practical laboratory time? | AD is a proposed intervention between dynamic tests. Observable change informs specimen selection. Mapping exposure to service time is a separate requirement. | Define a consistent endpoint for the sequence. |
| 6 | How do response and uncertainty become an assessment? | Intensity-dependent nonlinear analysis provides a foundation. Condition and specimen variability are additional assessment variables. | State the present contribution and evaluation once. |
| 7 | What is proposed and what evidence is actually supplied? | AD plus RTHS, degradability, repeated tests to a threshold, and the virtual isolator example with its stated numerical result and simulated variability. | Close on the demonstrated scope. |

### Compact original-source evidence ledger

All quoted excerpts below are deliberately short. Locations refer to the actual article body, not a review's description or a citing-paper snippet.

| Ref. | Original locations actually read | Short excerpt | Supported use and limit |
|---|---|---|---|
| 1 | Local `writing/ref_papers/P08/fulltext.txt`, title page and abstract, introduction opening p. 2, section 2.4 pp. 7–9, section 3.1 pp. 9–10, sections 5.3–6 pp. 27–30 | “feedback force vector associated with the experimental substructure” | Coupling and virtual implementation. A three-story benchmark for tracking-control evaluation, not evidence for accelerated aging. Models include the transfer system. The example compares virtual and reference responses. |
| 2 | Local `writing/ref_papers/P10/fulltext.txt`, title page and abstract, sections 1–3 pp. 1–4, global results pp. 9–12 and conclusions p. 13 | “the model error introduced by the model selection overruled the parameter updating improvement” | Measured displacement and restoring force support constrained-UKF parameter updating. Steel-frame hybrid tests and shake-table comparison support the updating/model-form distinction. Hard real-time execution is not established by the passages read. This is not an environmental-aging protocol. |
| 3 | Original article PDF, article pp. 6–12, especially initial testing, repaired testing and comparative risk assessment | “the strain-rate effects were not captured” | Repair, retesting and calibrated-model fragility are verified. This is a scope comparison, not proof of absence elsewhere. |
| 4 | Accepted preprint, summary p. 1, section 2 pp. 3–4 and Fig. 1 p. 2. Publisher metadata and abstract also opened | “a dynamic analysis study of a given structural model parameterized by the scale factor” | Original definition of record scaling, intensity and response variables. Illustrative numerical frame responses support the methodological account. This source does not verify the target's aging or manufacturing distributions. |
| Supplied target body | Assigned `brief.md`, section 2, application excerpt and conclusion only | “transmissibility factor above 1” | Author-supplied evidence for AD plus RTHS, degradability, the virtual three-story isolator example, reported 120-day result and simulated manufacturing uncertainty. No target original, fulltext or introduction was opened. |

### Reference identity, version and notice verification

The four cited originals were read beyond their abstracts. Four references were retained because each has a distinct role. Control and benchmark papers were not added merely to reach five to seven citations.

| Ref. | Identity verification | Version and date boundary | Editorial status |
|---|---|---|---|
| 1 | Original title page supplies all five authors in order. DOI-specific Crossref metadata independently matches title, author order and journal coordinates. | The actual body is the February 6, 2019 preprint identified in the eligible index. The related journal publication is January 2020. No claim of reading its final body. | Scite unavailable. Crossref returned no `update-to` entry. This does not establish absence of notices. |
| 2 | Original first page supplies complete title, all four authors, DOI and September 10, 2020 publication date. Crossref corroborates identity. | Publisher original, volume 6, article 103. Eligible before cutoff. | Corpus README reports an earlier notice-field check. No fresh Scite check was possible and that earlier report is not independent current verification. |
| 3 | Original first page supplies complete author order and DOI. Crossref confirms 2017, 143(1), 04016149 and the bibliographic title. | Swinburne cover labels the file an accepted manuscript/final version and gives 2016. Article pages visibly carry “PROOF ONLY.” Cited as the repository original article copy, not a verified publisher version of record. No thesis summary is used. | No fresh Scite notices available. Crossref returned no `update-to` entry. |
| 4 | Accepted-preprint title page supplies both authors. Publisher landing page and Crossref verify DOI, author order, volume, issue and pages. | Accepted preprint says 2002. Publisher records December 19, 2001 online publication and March 2002 print publication. These describe one work. | No fresh Scite notices available. Crossref returned no `update-to` entry. |

### Repair relations and scope corrections

| Repair | Relation added | Support and boundary |
|---|---|---|
| Opening | Introduces the method and gives “This approach” in the next supplied sentence a concrete antecedent. | Original coupling formulation in Silva et al. [1]. The following supplied contrast with traditional testing is broader than the replacement establishes. It should be qualified if the surrounding passage is revised. |
| Middle | Moves from examples of loading applications to the new assessment variable, component condition. | A study-question transition supported by the brief. It does not classify all listed applications as brief events or independently verify their citations. |
| Closing | Converts the long-duration difficulty into the study objective and prepares the next sentence's partitioning/AD explanation. | Assigned framework-overview evidence. It does not make a historical “first” claim. |

The middle and closing contexts contain the supplied assertion that environmental and fatigue effects have remained underexplored. That field-wide assertion was not independently established. The replacement sentences do not endorse it as verified evidence. A broader contextual edit should replace it with the specific practical difficulty of observing slow deterioration in a finite testing period.

The weak paragraph's guarantee of accuracy and stability for every structure is false as a universal statement. Its claim that prior studies consider delay alone is contradicted by the accessed model-updating original. “First complete solution,” validation for every nonlinear specimen and full-scale physical proof are unsupported. The supplied study evidence is virtual. The assertion that uncertainty and the need for validation have disappeared is also unsupported. The repaired paragraph replaces these claims with the actual coupling principle, a verified prior capability, the conditioning question and the demonstrated scope. It creates no unrequested future-work commitment.

### Material revisions from the preserved initial draft

1. The opening now states the component-condition/system-response question directly and removes the redundant closing phrase about “a testing problem.”
2. The RTHS paragraph ties execution time scale to rate effects before discussing aging, without turning the paper into controller-margin monitoring.
3. The closest accessed comparison is distinguished by intervention and by its documented extended-time execution. No claim is made that previous hybrid testing lacked changes in specimen condition or risk assessment.
4. The AD paragraph separates the practical conditioning sequence from calibration of equivalent service time. This avoids interpreting chamber exposure automatically as elapsed infrastructure life.
5. The final paragraph calls the reported point a “120-day state.” It preserves the supplied number and excitation-frequency qualification without inventing an acceleration factor, humidity value or field-life interpretation.
6. Model-form and parameter errors remain distinct. A hybrid method is not silently called hard real-time, and the illustrative virtual tests are not presented as physical validation.
7. Repeated statements of the objective and generic benefits were removed. Citations retain author names beside reference numbers, and reference numbering follows first appearance.

### Unresolved evidence and access audit

- **Aging evidence incomplete.** The original sources behind Gu et al. (2005) and McPherson (2019) in the supplied target body were not acquired or verified. No external attribution to those works is made. The introduction describes the proposed conditioning workflow, rather than asserting a universally verified humidity-aging mechanism or acceleration law.
- **Meaning of 120 days unresolved.** The permitted excerpts do not establish the calendar/exposure conversion, specimen model, humidity level, acceleration factor, manufacturing distribution, batch size or exact reliability calculation. These quantities were not inferred. The target's supplied numerical result is preserved with its stated virtual scope.
- **Historical gap coverage incomplete.** Scite was attempted with a strict `date_to` of 2024-04-01, but every attempt failed because the account had reached its monthly allowance. No Scite result, fulltext or notice field was counted as verified. The accessed comparisons support a scoped engineering question, not an exhaustive first-in-field claim. No new recent environmental-aging competitor was verified.
- **Other original-access failures.** Whyte, Mackie and Stojadinovic's *Hybrid Simulation of Thermomechanical Structural Response* was selected from the eligible review's bibliography. ASCE returned 403, and the university metadata record marks it closed. Zárate, Caicedo, Yu and Ziehl's *Bayesian model updating and prognosis of fatigue crack growth* was selected from the REFORM original's references, but ScienceDirect returned 403. Neither supplies a detailed claim or appears in the cited references. The Baber–Wen source was a discovery lead, not a verified original body.
- **Discovery guard deviations.** Raw Scite and web-search responses were retained inside code. However, an early web metadata filter applied target matching without a publication-date test. A second filter incorrectly treated a cited DOI anywhere in a result block as identifying the result itself. Consequently some later or date-unverified titles, URLs and generic carrier metadata were displayed. Three unverified carrier pages were then attempted. One returned a browser-check challenge, one returned 403 and one returned 429. No article body was obtained from them. Those records were excluded from evidence. Later filtering required the result's own title to match a selected eligible work, withheld unresolved blocks, and strengthened repeated percent/entity decoding. These deviations prevent a claim of perfect source-guard compliance.
- **Exposure report.** No target original, fulltext, answer key or other run output was opened. No target introduction was displayed or used. A retrospective normalized target-family scan of all stored web responses found zero matching blocks. This is an observation about the actual responses, not a guarantee of isolation. The corpus README was read as an index and exposed target version metadata already permitted by the packet, not target prose. The assigned repair contexts were opened only after the immutable initial draft had been saved.
- **Notice verification incomplete.** Complete bibliographic identity and the cited method support were checked as recorded above. Current editorial-notice verification remains limited by Scite access. A null Crossref update field is not proof that no notice exists.

No manuscript, existing guide, target corpus file or file under `main/` was edited. No simulations or physical tests were run. No self-grading was performed.
