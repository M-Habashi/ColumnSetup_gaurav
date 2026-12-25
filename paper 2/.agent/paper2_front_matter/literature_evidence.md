# Paper 2 front-matter literature evidence

Research date: 3 November 2026. Research-only handoff, based on checkpoint 93c75c00 and the task's v177 context. No manuscript prose was edited. No main/ or writing/md file was changed. No subagents or new Scite calls were used. This report supplies 15 purposeful citation candidates, including one central source with incomplete method access. Candidate labels below are research identifiers, not proposed manuscript reference numbers.

## Decision for the writer

Build the contribution around physical verification and extension of Paper 1. The prior literature already includes online force-based warnings, run-time indicators with model updating and emergency intervention, adaptive compensation, and physical stabilization of nonlinear hybrid tests. REFORM is especially close because its virtual demonstration includes a 50% stiffness reduction. Do not make a first-online-monitoring, first-degradation-monitoring, first-reference-free, first-adaptive-control, or first-physical-stabilization claim.

The defensible comparison concerns the quantity and loop assessed. Paper 1 examined degradation-related amplification in the outer controller loop and proposed an NCF indicator with stiffness-based plant updating and controller switching. Paper 2 physically tests that line of work and replaces those implementation elements with measured-signal loop estimation and continuous controller-output scaling. The current formulation still uses initial identification, prior information and calibrated parameters. Absence of an independently known complete-structure response during monitoring is distinct from absence of a plant model, specimen model, stiffness estimate, or calibration.

This is a research conclusion about positioning, not a replacement abstract or an independently verified statement of all Paper 2 results. The writer must check the current implementation and saved experiment evidence before attaching result numbers, claiming the estimated margin is the true margin, or generalizing beyond the tested specimens. Keep H(s,k) and lambda C(s) separate in the NCF formulation. Keep the phase-lead compensator outside the outer controller loop.

## Paragraph comparison axis

| Paragraph function and reader question | Proposition to establish | Purposeful sources | Forward relation |
| --- | --- | --- | --- |
| 1. Why does RTHS need interface control? | Numerical and physical substructures must remain synchronized through a transfer system affected by actuator dynamics and control–structure interaction. | P08 and P02. P09 offers synthesis, not original proof of each mechanism. | Establish the actual feedback paths before discussing stability. |
| 2. What can be checked before the test? | Partitioning, specimen properties and transfer-system delay affect the stability of the numerical substructure loop. Predictive calculations guide design. | Maghareh2014, P08. | Changing specimen properties motivate observation during execution. |
| 3. What is already monitored online? | Energy error, energy-based instability warning and run-time sensitivity are established approaches. Compare measured quantity, model requirements and assessed loop rather than declaring monitoring absent. | EEI2009 with access restriction, P07, P03. | Explain precisely the robustness question examined by Paper 1. |
| 4. How has intervention already been demonstrated? | Adaptive compensation and power-based damping address changing transfer behavior. Nonlinear physical hybrid-test stabilization predates Paper 2. | Peiris2020, P05, P06, P11. Use selected adaptive examples, not a catalogue. | Separate tracking compensation from explicit monitoring of the selected outer controller loop. |
| 5. What do the newest close studies add? | Recent work includes virtual adaptive multi-actuator compensation, force correction through model updating, and physical robust control designed offline. | Calayir2025, Uemura2025, Chen2026. | Show current coverage without treating a tested scope as an inherent inability. |
| 6. What exactly did Paper 1 establish? | Its modified-benchmark virtual study showed a degradation-related outer-loop mechanism, NCF monitoring and switching based on stiffness updating. | P01, original body rather than its broad introductory limitation claims. | Identify physical verification as the direct next question. |
| 7. What does Paper 2 test? | Physical verification of the Paper 1 mechanism and an estimator linked to continuous adaptation, within the documented experiment and calibration scope. | P01 plus current Paper 2 methods, code and results checked by the writing agent. | Close with the verified contribution and evaluation, not priority rhetoric. |

For a compact introduction, combine rows 4 and 5 and cite two or three representative adaptive studies. P03, P07, P01 and Peiris2020 deserve direct comparison. The other candidates serve a specific explanatory role and need not all enter the final bibliography. Every numeric manuscript citation must appear beside its author's name. Number by first appearance after drafting.

## Citation candidates and evidence anchors

Locations are one-based PDF pages unless explicitly identified as printed pages, HTML sections, or DOCX paragraphs. Quotes below normalize PDF line breaks and ligatures. There is one short quotation per source, each below 25 words. Complete local availability does not mean every line was reread. The stated sections delimit this research pass.

### 1. P03 — run-time monitoring, adaptation and degradation

**Metadata.** Amin Maghareh, Yuguang Fu, Herta Montoya, Johnny Condori, Zixin Wang, Shirley J. Dyke and Arturo Montoya (2020). *A Reflective Framework for Performance Management (REFORM) of Real-Time Hybrid Simulation*. Frontiers in Built Environment 6:568742. [DOI](https://doi.org/10.3389/fbuil.2020.568742). Published 25 September 2020.

**Version and anchor.** Complete publisher PDF at `../../ref_papers/P03/original.pdf`. Framework body pp. 4–7, virtual studies pp. 8–12. At p. 6: “use updated parameters and associated uncertainties of the physical substructure”.

**Contribution and comparison.** REFORM combines particle-filter model updating, run-time sensitivity and its envelope, a tracking-error boundary-layer stability threshold, robust adaptive control, and emergency decoupling. The sensitivity calculation uses critical delays. Studies 2–3 impose a sudden 50% stiffness loss. The reported integrated validation is virtual RTHS.

**Fair boundary.** Credit both run-time monitoring and intervention under evolving specimen properties. Compare its updated parametric specimen model and control-dependent threshold with Paper 2's specified outer-loop NCF estimate. Its virtual evidence does not establish that the framework cannot be physically implemented. Do not characterize all its monitoring as merely an offline delay calculation.

**Notice check.** Saved Scite/source record returned no editorialNotices field. No independent absence claim is supported.

### 2. P07 — online force-based stability warning

**Metadata.** Cristóbal Gálmez and Gastón Fermandois (2020). *Online Stability Analysis for Real-Time Hybrid Simulation Testing*. Frontiers in Built Environment 6:134. [DOI](https://doi.org/10.3389/fbuil.2020.00134). Published 25 August 2020.

**Version and anchor.** Complete publisher PDF at `../../ref_papers/P07/original.pdf`. Sections 2.2–2.3, pp. 3–4, implementation p. 5, results pp. 7–13. At p. 13: “does not require a model of the experimental substructure or the transfer system”.

**Contribution and comparison.** SW compares feedback-force work with numerical-substructure dissipated energy. Inputs include measured force and numerical-substructure response and damping information. It does not need the complete-structure response used to assess simulation accuracy. The study demonstrates early warning in linear virtual benchmark cases with constant delay and adaptive compensation.

**Fair boundary.** This is a direct counterexample to novelty based on online monitoring or absence of an experimental-plant model. Its evidence concerns energy growth in the coupled numerical/physical system, rather than an identified NCF robustness margin of Paper 2's outer controller loop. Its own conclusion limits the demonstrated validation to linear systems. Do not convert that evidence scope into a universal inability to monitor nonlinear systems.

**Notice check.** Saved source record reports no notice field returned, not proof of no notice.

### 3. P01 — the immediate scientific antecedent

**Metadata.** M. Gomaa, E. D. Patino, J. N. Villamizar, J. W. Condori Uribe and S. J. Dyke. *An Online Stability Indicator for Real-Time Hybrid Simulation Emphasizing Physical Substructure Degradation*. Author-provided submitted manuscript Rev1. Publication year, acceptance and DOI are not established.

**Version and anchor.** Complete DOCX at `../../ref_papers/P01_Gomaa_online_stability/paper1_full_manuscript.docx`, file modified 7 October 2026. Direct body paragraphs 54–56, 143–159, 214, 222–225, 241 and 259–263. Paragraph 259: “the effective specimen stiffness is estimated using a moving least-squares fit”. Paragraph indices are reproduced in `research/P01_paragraphs.txt`.

**Contribution and comparison.** Its modified benchmark demonstrates outer-loop amplification as stiffness falls, NCF monitoring using a parametric plant updated from stiffness, and a transition between two controllers. The demonstration is virtual. Native DOCX equations govern mathematical details.

**Fair boundary.** Treat physical verification as the direct Paper 2 advance. Distinguish measured-signal estimation and continuous output scaling from Paper 1's stiffness updating and controller switching. Do not transfer its Lyapunov switching guarantee to Paper 2's adaptive controller. Do not inherit broad claims about all earlier delay or monitoring methods from its introduction.

**Notice check.** No established publication record, so no journal editorial status is asserted. Saved title lookup found no Scite record.

### 4. P02 — a physical benchmark and evaluation separation

**Metadata.** Johnny W. Condori Uribe, Manuel Salmeron, Edwin Patino, Herta Montoya, Shirley J. Dyke, Christian E. Silva, Amin Maghareh, Mehdi Najarian and Arturo Montoya (2023). *Experimental benchmark control problem for multi-axial real-time hybrid simulation*. Frontiers in Built Environment 9:1270996. [DOI](https://doi.org/10.3389/fbuil.2023.1270996).

**Version and anchor.** Complete publisher PDF at `../../ref_papers/P02/original.pdf`. Evaluation criteria pp. 14–16 and example physical implementation pp. 20–25. At p. 22: “These measurements contain very large inertial forces associated with the coupler”.

**Contribution and comparison.** A two-actuator benchmark supplies realistic interface coupling, identified plant uncertainty, performance criteria, companion code and an experimental LQG example. Tracking and overall RTHS-response criteria are separated.

**Fair boundary.** Credit the physical example. Its illustrative feedback force is estimated to remove coupler contributions. Do not describe it as an uncorrected measured-force implementation or an independent whole-structure physical validation. Its criteria help distinguish tracking from reference-response accuracy and neither is identical to an online stability margin.

**Notice check.** Saved Scite/source record returned no editorialNotices field.

### 5. P08 — benchmark provenance and the unavailable response reference

**Metadata.** Christian E. Silva, Daniel Gomez, Amin Maghareh, Shirley J. Dyke and Billie F. Spencer Jr. (2020). *Benchmark control problem for real-time hybrid simulation*. Mechanical Systems and Signal Processing 135:106381. [DOI](https://doi.org/10.1016/j.ymssp.2019.106381).

**Version and anchor.** The complete file at `../../ref_papers/P08/original.pdf` is the author preprint dated 6 February 2019, Updated_V23, from the official companion archive. It is not the final journal PDF. Read pp. 9–20 and 26–31. At p. 17: “the responses of the reference model would typically not be available for an RTHS”.

**Contribution and comparison.** The benchmark standardizes a structure, partitioning cases, plant uncertainty, control task, sample controller and tracking/global evaluation criteria. Its independently calculated reference response supports benchmark evaluation.

**Fair boundary.** Use this source to define the response reference absent during an actual test. Absence of that response does not imply absence of a numerical substructure, initial plant identification, or calibration. Preserve the preprint/final-version distinction when citing a specific passage.

**Notice check.** Saved Scite metadata returned no notice field. This does not independently clear the final publication.

### 6. Maghareh2014 — predictive design with physical evidence

**Metadata.** Amin Maghareh, Shirley J. Dyke, Arun Prakash and Jeffrey F. Rhoads (2014). *Establishing a stability switch criterion for effective implementation of real-time hybrid simulation*. Smart Structures and Systems 14(6):1221–1245. [DOI](https://doi.org/10.12989/sss.2014.14.6.1221). Crossref dates the issue publication to 25 December 2014.

**Version and anchor.** Complete journal-layout original at `../intro_lit_benchmark/runs/P07/A/sources/Maghareh2014.pdf`. Formulation pp. 4–13, physical demonstration pp. 18–21, conclusion p. 22, printed pp. 1238–1242. At printed p. 1242: “serves as an experimental design guideline”.

**Contribution and comparison.** Delay differential equations and stability-switch calculations link critical delay to structural properties, partitioning and transfer-system/sampling requirements. A physical RTHS example and numerical cases illustrate the design diagram.

**Fair boundary.** This supports the predictive-design paragraph. Do not call all prior stability work purely numerical. This exact PDF is not the separate *Establishing a predictive performance indicator* paper by Maghareh, Dyke, Prakash and Bunting, also dated 2014.

**Notice check.** New Crossref metadata returned no update-to field and an empty relation object. Publisher notice status was not independently verified.

### 7. Peiris2020 — physical stabilization and tracking under nonlinear conditions

**Metadata.** H. Peiris, A. Bartl, J. L. du Bois and A. R. Plummer (2020). *Passivity control with adaptive feed-forward filtering for real-time hybrid tests*. IFAC Journal of Systems and Control 12:100081. [DOI](https://doi.org/10.1016/j.ifacsc.2020.100081).

**Version and anchor.** Complete peer-reviewed author manuscript with Bath cover at `../intro_lit_benchmark/runs/P07/A/sources/Peiris2020.pdf`. [Repository original](https://purehost.bath.ac.uk/ws/portalfiles/portal/204588868/Pure_Submission_Final_Manuscript.pdf). Sections 2.1–2.3 and experiments, especially PDF pp. 8–9 and 17–18, printed pp. 7–8 and 16–17. At printed p. 8: “It acts on the numerical substructure”.

**Contribution and comparison.** Measured force and displacement-derived velocity determine power imbalance. A variable virtual damper dissipates spurious power, while adaptive feedforward filtering improves synchronization. Physical tests include a stiffening specimen and a step change in numerical-substructure stiffness.

**Fair boundary.** This is physical adaptive stabilization before Paper 2. The introduced damping acts in the numerical substructure, unlike scaling Paper 2's outer-controller output. The demonstrated stiffness discontinuity is in the numerical substructure. Do not relabel it as physical specimen degradation or assume the two interventions preserve the same dynamics.

**Notice check.** New Crossref metadata returned no update-to and empty relations. No independent publisher notice clearance.

### 8. P05 — conditional time-series compensation

**Metadata.** Andrew J. Aguila, Hongliang Li, Alejandro Palacio-Betancur, Kamal A. Ahmed, Ilya Kovalenko and Mariantonieta Gutierrez Soto (2024). *Conditional adaptive time series compensation and control design for multi-axial real-time hybrid simulation*. Frontiers in Built Environment 10:1384235. [DOI](https://doi.org/10.3389/fbuil.2024.1384235).

**Version and anchor.** Complete publisher PDF at `../../ref_papers/P05/original.pdf`. Sections 2.3–2.4, pp. 6–9, results pp. 10–14 and conclusion p. 15. At p. 8: “Conditional adaptation to improve tracking for high noise-to-signal ratio”.

**Contribution and comparison.** CATS compensation is combined with decoupled PID, LQG or MPC control. Conditional adaptation and RLS tuning address time-delay and amplitude errors in a virtual multi-axial benchmark.

**Fair boundary.** Its multiple metrics show that improvements in actuator tracking need not imply better upper-floor global response. Use it as a compensation example. Do not infer a general inability to handle changing properties from this benchmark's scope or equate its tracking criteria with an NCF warning.

**Notice check.** Saved metadata reports no notice field returned. The paper's ordinary publisher disclaimer is not an editorial correction or retraction notice.

### 9. P06 — decentralized RLS adaptation

**Metadata.** María Quiroz, Cristóbal Gálmez and Gastón A. Fermandois (2024). *Robust decentralized adaptive compensation for the multi-axial real-time hybrid simulation benchmark*. Frontiers in Built Environment 10:1394952. [DOI](https://doi.org/10.3389/fbuil.2024.1394952).

**Version and anchor.** Complete publisher PDF at `../../ref_papers/P06/original.pdf`. RLS formulation and initialization pp. 10–12, evaluation pp. 15–17. At p. 17: “a decentralized recursive least squares adaptive compensator is employed”.

**Contribution and comparison.** RoDeAC uses separate actuator compensators, initialized with offline data and adapted online. Virtual benchmark studies include random plant perturbations and three earthquake records.

**Fair boundary.** Credit its adaptive control and robust tested performance. The conclusion explicitly places physical-testbed validation in future work. That is the evidence boundary of this paper, not a claim that decentralized compensation cannot be experimentally validated. It does not report the particular degradation-driven NCF outer-loop monitoring question of Paper 2.

**Notice check.** Saved metadata/source record returned no editorialNotices field. Author accents in the stored JSON are corrupted, so the original PDF governs the names above.

### 10. P11 — online nonlinear plant-parameter estimation

**Metadata.** Santiago Ruiz and Wei Song (2024). *Adaptive compensation for multi-axial real-time hybrid simulation via nonlinear parameter estimation*. Frontiers in Built Environment 10:1477804. [DOI](https://doi.org/10.3389/fbuil.2024.1477804). Published 17 December 2024.

**Version and anchor.** Complete publisher PDF at `../../ref_papers/P11/original.pdf`. Section 2.3, pp. 4–6, benchmark and results pp. 6–11. At p. 4: “online parameter estimation to update the plant parameters”.

**Contribution and comparison.** EKF and UKF update transfer-function or state-space plant parameters for adaptive compensation. The study compares four formulations and evaluates plant uncertainty through 1,000 virtual runs.

**Fair boundary.** Online identification is established prior work. Here it supports command generation, rather than the same NCF monitoring quantity. Page 11 explicitly distinguishes desktop MATLAB simulation time from a real-time computing environment. Do not use that table to claim verified hardware execution deadlines.

**Notice check.** Saved acquisition record states the Scite quota blocked a new notice check. None was repeated here.

### 11. P09 — a synthesis and reference-discovery map

**Metadata.** Amirali Najafi, Gaston A. Fermandois, Shirley J. Dyke and Billie F. Spencer Jr. (2023). *Hybrid simulation with multiple actuators: A state-of-the-art review*. Engineering Structures 277:115284. [DOI](https://doi.org/10.1016/j.engstruct.2022.115284).

**Version and anchor.** Complete 48-page line-numbered author manuscript at `../../ref_papers/P09/original.pdf`, [NSF repository](https://par.nsf.gov/servlets/purl/10402747/pdf). Acceptance stage is not stated in the PDF. Sections 5–6, particularly pp. 25–27. At p. 25: “closed-loop robustness to uncertainty”.

**Contribution and comparison.** The review organizes multi-actuator boundary control, compensation, uncertainty and future challenges. It recognizes reference-free experimental substructures and run-time decision making.

**Fair boundary.** Use it to organize the introduction or discover originals. It is not primary evidence that a named algorithm has a limitation, nor a basis to claim reference-free monitoring is new. Its version and broad multi-actuator focus differ from a physical single-interface degradation study.

**Notice check.** Saved Scite metadata has no returned notice field. The accessible manuscript is not the publisher's typeset version.

### 12. EEI2009 — essential source, incomplete formulation access

**Metadata.** Mehdi Ahmadizadeh and Gilberto Mosqueda (2009). *Online energy-based error indicator for the assessment of numerical and experimental errors in a hybrid simulation*. Engineering Structures 31(9):1987–1996. [DOI](https://doi.org/10.1016/j.engstruct.2009.03.002). [Publisher original preview](https://www.sciencedirect.com/science/article/pii/S0141029609001096).

**Version and anchor.** Original publisher abstract and Introduction are accessible through indexed publisher passages. Complete formulation and evaluation body was not acquired. Introduction anchor: “captures the effects of both numerical and experimental errors”. Saved at `research/new_sources/publisher_scope_and_version_checks.txt`.

**Permissible contribution.** The original introduction proposes online energy-balance assessment covering numerical and experimental error and signal-correction effects. This supports acknowledgment of earlier online error monitoring.

**Fair boundary.** Do not assert its exact formula, normalization, thresholds, reference requirements, nonlinear scope, or inherent inability to detect instability. P07's criticism and reproduced EEI expression are later-author evidence, not verification of the 2009 formulation. Treat any proposed superiority comparison as unresolved.

**Access/notice check.** Publisher article/abstract requests returned 403. Elsevier API returned coredata only. Targeted UCSD/Buffalo/Sharif and author/repository searches produced no complete original. OpenAlex lists no OA PDF. No reliable current editorial notice check was completed. Scite was not retried.

### 13. Chen2026 — recent physical robust control, designed offline

**Metadata.** Yiming Chen, Xiangjin Meng, Tonghui Gan, Weijie Xu, Changle Peng, Tong Guo and Cheng Chen (2026). *Particle Swarm-Optimized Robust H-infinity Control With Frequency Domain Evaluation for Real-Time Hybrid Simulation*. Structural Control and Health Monitoring 2026:8053214, 18 pages. [DOI](https://doi.org/10.1155/stc/8053214). First published 23 March 2026.

**Version and anchor.** Publisher PDF retrieved in full as paginated text, all lines 0–2100. Section 2.3 pp. 3–5, physical SDOF pp. 7–9, MDOF pp. 9–15. Page 5: “the PSO procedure in this study is performed offline”. Saved complete retrieval: `research/new_sources/Chen2026/complete_publisher_pdf_text.txt`.

**Contribution and comparison.** FEI-based optimization selects robust loop-shaping control parameters before testing. Nonlinear self-resetting viscous dampers are tested in physical single- and dual-actuator configurations.

**Fair boundary.** Credit physical robust control. Its controller design parameters are fixed for real-time application. This differs from continuous NCF-based adaptation during specimen degradation. Do not claim it lacks stability analysis or physical evidence. Its gain adjustments and FEI calculations must not be relabeled as Paper 2's adaptive factor or online margin.

**Notice check.** Publisher metadata/body checked. Direct binary downloads were 403. A reliable current correction/retraction status could not be independently established.

### 14. Calayir2025 — current adaptive multi-actuator compensation

**Metadata.** Muhammet Calayir, Junjie Tao and Oya Mercan (2025). *Application of Adaptive Discrete Feedforward Controller in Multi-Axial Real-Time Hybrid Simulation*. Actuators 14(11):525. [DOI](https://doi.org/10.3390/act14110525). Published 29 October 2025.

**Version and anchor.** Original publisher HTML passages from Sections 2.4, 3 and the coefficient-history discussion after Figure 11 were checked. Complete PDF not saved. Section 3: “Although a formal stability analysis is not presented”. [Publisher body](https://www.mdpi.com/2076-0825/14/11/525).

**Contribution and comparison.** Adaptive discrete feedforward compensation and online least-squares identification are applied to a virtual multi-axial benchmark with 1,000 uncertain-plant runs. Tested commands and coefficient evolution remain bounded.

**Fair boundary.** Preserve its reported numerical stability and tracking improvements. Its own qualification distinguishes observed boundedness from formal stability analysis. That does not establish an inability to manage degradation. It is a current adaptive-control comparison rather than an identical online robustness monitor.

**Version/notice check.** [Official notes](https://www.mdpi.com/2076-0825/14/11/525/notes) list PDF VOR on 29 October 2025, updated VOR on 30 October, and HTML update on 2 September 2026. The nature of those changes is unspecified. Do not call them corrections or assume unchanged text. New Crossref relations are empty, not proof of no notice.

### 15. Uemura2025 — force correction with adaptive specimen modeling

**Metadata.** Keita Uemura, Ryota Tsutaba, Sho Kameda, Yuya Morishita and Yoshikazu Takahashi (2025). *Efficient data assimilation for delay compensation in real-time hybrid simulations*. Structure and Infrastructure Engineering, online 22 October 2025. [DOI](https://doi.org/10.1080/15732479.2025.2575024).

**Version and anchor.** Original publisher HTML Sections 2, 3.1, 3.3 and 4.1 and indexed publisher PDF p. 5 checked. Complete native original not saved. Section 3.1, PDF p. 5: “amplitude errors were not considered”. [Publisher body](https://www.tandfonline.com/doi/full/10.1080/15732479.2025.2575024?af=R).

**Contribution and comparison.** A simplified nonlinear specimen model is updated with UKF to correct the measured-force error caused by actuator delay, retaining measured-force information. Virtual bridge examples examine substantial delays.

**Fair boundary.** This is model-based force correction, not an outer-loop NCF monitor. The omitted amplitude-error axis belongs to the tested virtual actuator representation. Do not claim the compensation method is inherently incapable of amplitude-related applications or mistake reflective-memory and real-time-software use for a physical actuator experiment.

**Notice check.** Publisher dates and original passages checked. Direct full/PDF requests were 403. CrossMark appeared on the publisher page, but its update record was not successfully checked.

## Source-access and editorial-status ledger

| Evidence tier | Sources | What may be claimed |
| --- | --- | --- |
| Complete native original available, selected relevant body reread | P01, P02, P03, P05, P06, P07, P08, P09, P11, Peiris2020, Maghareh2014 | Contributions and boundaries anchored to the listed formulation/evaluation passages, respecting version differences. |
| Complete paginated publisher-PDF text retrieved, relevant body read | Chen2026 | Offline design and actual physical evaluation scope. All 2101 retrieval lines saved. Binary PDF not acquired. No equation derivation is imported. |
| Partial original publisher body verified | Calayir2025, Uemura2025 | Specific described methods and tested scope. No claim of whole-paper reading or saved complete original. |
| Original abstract/introduction available, central formulation/evaluation unread | EEI2009 | Acknowledge prior online energy-error monitoring. Withhold formula and superiority/limitation claims. |

Existing Scite records were read as saved evidence. Their missing editorialNotices fields establish the response received, not a clean editorial record. Frontiers publisher disclaimers, conflicts-of-interest statements, ordinary HTML updates and accepted-manuscript labels are distinct from corrections, expressions of concern or retractions. No source is certified notice-free by this report.

The early discovery filename Maghareh2014 is potentially misleading: the local PDF is the stability-switch article with Rhoads, not the predictive-performance article with Bunting. The verified author list and DOI above must govern. The early new_sources/Liu2025 folder is an unsuccessful provisional access attempt for the later-verified Calayir article and should not supply bibliography metadata.

## Current-literature search and bounded stop

Public web discovery combined real-time hybrid simulation with online stability, monitoring, degradation, passivity, adaptive control, and 2025/2026. Follow-up searches used exact original titles, DOIs, original publisher bodies, and targeted author/institutional repository routes. P03/P07 references, P09's synthesis and saved benchmark evidence guided comparisons. Scite was not called because the existing quota was expressly exhausted until 1 December.

The new body-checked contenders are Chen2026, Calayir2025 and Uemura2025. Other discovery leads were screened by their original publisher abstracts/metadata without importing detailed claims:

- Tao, Mercan, Duan and Xing (2025), *Stability Analysis of Real-Time Hybrid Simulation with an Inerter-Type Experimental Substructure*, [10.1002/eqe.4328](https://doi.org/10.1002/eqe.4328). First online 11 February 2025. Inerter/delay/numerical-damping analysis, not yet body-verified here.
- Malik, Cao and Ricles (2025), *Online Cyber-Physical Neural Network Model for Real-Time Hybrid Simulation*, [10.1002/eqe.70036](https://doi.org/10.1002/eqe.70036). Publisher PDF is available through web retrieval. Selected model-updating passages were inspected, but it was not developed into a central monitoring comparison.
- Mera, Fermandois and Gomez (2025), multirate data-driven transitioning, [10.1155/stc/5991335](https://doi.org/10.1155/stc/5991335), and 2026 offline-iteration convergence and multidimensional-control taxonomy papers were adjacent leads. They are not substitutes for original-body monitoring evidence.
- Salmeron et al.'s degradation-assessment framework has a 2025 journal counterpart, [10.1061/JENMDT.EMENG-8390](https://doi.org/10.1061/JENMDT.EMENG-8390), published 11 June 2025. The existing complete P04 is arXiv v1 from 2024. Do not silently cite that preprint as a journal body that was read, or confuse structural degradation assessment with controller robustness monitoring.

These searches did not change the bounded physical-verification positioning. Stop on that basis, not on a claim of exhaustive discovery or absence of newer monitoring. Reopen the EEI formulation if the writer needs a mathematical comparison. Reopen a new lead if drafting makes its particular capability essential.

## Rhetorical lessons from ref_papers

Use P08/P02 for the progression from a concrete interface-control problem to a defined evaluation task. Use P03 for explaining why a changing physical component needs observation and intervention before listing framework components. Use P07 for distinguishing an online warning from unavailable reference-response accuracy. Use P05/P06/P11 selectively to show how tracking compensation has evolved and what was actually tested. P09 supplies organizing questions across control, uncertainty and validation.

These are paragraph functions, not sentences to copy. Avoid importing the benchmark papers' generic underexplored-field claims or later authors' limitations of third-party sources. For this paper, connect the literature directly to the outer controller loop and the physical verification of Paper 1.

## Handoff verdict

The literature supports a complete, bounded introduction and integrated review centered on physical verification of Paper 1 and the documented estimator/adaptive-controller extension. It does not support universal novelty, superiority over energy indicators, or absence-of-model/calibration rhetoric. The exact remaining central access need is the formulation and evaluation body of Ahmadizadeh and Mosqueda (2009), DOI 10.1016/j.engstruct.2009.03.002. That gap does not prevent the bounded contribution above, provided no claim depends on an unverified EEI limitation.

Research artifacts and source provenance are in `research/README.md` and its `new_sources/` subfolders. No finished manuscript prose is included in this research handoff, and no manuscript editing or author approval step was performed or requested by this role.
