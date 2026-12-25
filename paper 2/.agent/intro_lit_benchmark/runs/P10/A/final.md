# P10/A refined reconstruction

## Refined paragraph outline

1. Explain why a physical specimen does not remove uncertainty from numerical components that can also yield.
2. Establish that transferring specimen information to numerical counterparts is already an established model-updating objective, with weighted alternative models and online parameter updating as neighboring approaches.
3. Describe verified sectional updating and its physical hybrid-test evidence, identifying the actual reference case.
4. Explain why physical parameter bounds motivate constrained estimation while leaving model-form selection as a separate issue.
5. Distinguish a reference calibrated to shake-table data from directly comparing hybrid results with a physical whole-structure experiment.
6. Separate model updating from actuator tracking and execution timing.
7. State the two-model, five-story-frame study and its local and global evaluation against a physical shake-table reference.


## Complete introduction

Seismic response assessment requires models that represent the changes in stiffness, strength and energy dissipation that occur as structural components yield. Hybrid simulation combines physical testing of selected components with numerical analysis of the remaining structure, allowing measured restoring forces to contribute to the system response. The physical specimen, however, represents only part of the structure. When similar components remain in the numerical substructure, their nonlinear response still depends on the selected model and its parameters. The accuracy of the assembled response therefore depends on both the tested component and the numerical representation. Measurements from the physical specimen can also inform numerical counterparts during the test, provided that transferring the identified behavior is justified.

Earlier work already establishes this model-updating objective. Kwon and Kammula [1] described an approach that adjusts the weights assigned to alternative numerical models as hybrid simulation proceeds. Hashemi et al. [2] proposed updating numerical-model parameters from the measured experimental response and reported implementation with a physical frame substructure. These approaches treat the experiment as a source of information for the numerical representation as well as a source of restoring-force feedback. Transferring that information requires attention to the similarity of the physical and numerical components and to their loading conditions. This establishes a basis for evaluating the effect of updating on the assembled response rather than treating parameter identification as an end in itself.

Updating can also be incorporated into a finite-element representation of nonlinear members. Wu et al. [3] formulated a sectional constitutive model accounting for axial-force and bending-moment interaction and used an unscented Kalman filter to identify its parameters from column displacement and force measurements. Their physical hybrid tests used one column of a one-story frame as the experimental substructure, with displacement and force exchanged through a three-actuator setup. The updated case was compared with a fixed nominal-parameter case and a reference case using parameters based on material tests. Improved agreement with that reference demonstrated the usefulness of sectional updating in this configuration. This comparison establishes prior physical validation of sectional updating. Its material-calibrated hybrid reference also differs from a whole-frame shake-table experiment, motivating attention to the reference used to assess structural accuracy.

Parameter estimation must also respect the physical meaning of the quantities being updated. Wu and Wang [4] introduced constrained unscented Kalman filtering for updating numerical counterparts of physical substructures and reported both numerical and hybrid-test evaluations. Their work explicitly addresses parameter bounds rather than treating all parameter values as physically admissible. These bounds are relevant when identifying physically meaningful constitutive parameters from specimen measurements. Selecting admissible parameters and selecting an adequate model form nevertheless remain different tasks. Bounds on an estimator cannot supply a hysteretic mechanism that the chosen constitutive model does not represent, making model selection central to interpreting the benefit of updating.

The reference used for validation determines what that benefit means. Chuang et al. [5] developed gradient-based updating and evaluated simulated hybrid tests using a five-story braced-frame reference model calibrated against shaking-table results. Their reported evaluation also examined transferring identified parameters using component responses derived from physical experiments. This work connects parameter identification with experimentally informed structural assessment. A direct comparison with a physical whole-structure response supplies a complementary basis for evaluating local hysteresis and global dynamics together. Agreement of identified parameters or local force-displacement loops alone does not establish agreement in modal response, peak displacement or permanent deformation.

The execution requirements of the experiment are a separate consideration. Silva et al. [6] formulated a virtual real-time hybrid-simulation benchmark around transfer-system tracking, implementation constraints and structural-response evaluation. Their formulation distinguishes tracking-controller performance from the response of the simulated structure. Accordingly, introducing recursive estimation into a hybrid test should be assessed separately from satisfying the timing and actuation requirements of real-time execution. For a structural model-updating assessment, the central issue is how the updated numerical components influence the response relative to the experimental reference.

This study compares hybrid simulation with model updating against physical shake-table tests of a five-story steel frame with repeated story components. Measured displacement and restoring force from the experimental substructure inform a constrained unscented Kalman filter that updates similar components in the numerical substructure. Two numerical descriptions are examined: a concentrated phenomenological Bouc-Wen model and a finite-element model with bilinear steel constitutive behavior. Local hysteresis is assessed alongside global frequency-domain and time-domain responses under different excitation intensities. The comparison examines how parameter adaptation interacts with model-form error, energy dissipation and residual drift, providing experimental evidence for selecting the numerical representation used in model-updated hybrid simulation.

## Unified references

1. Kwon, O.-S., and Kammula, V. (2013). Model updating method for substructure pseudo-dynamic hybrid simulation. Earthquake Engineering & Structural Dynamics, 42, 1971–1984. https://doi.org/10.1002/eqe.2307
2. Hashemi, M. J., Masroor, A., and Mosqueda, G. (2014). Implementation of online model updating in hybrid simulation. Earthquake Engineering & Structural Dynamics, 43, 395–412. https://doi.org/10.1002/eqe.2350
3. Wu, B., Chen, Y. S., Xu, G. S., and Zeng, C. (2015). Application of unscented Kalman Filter to Sectional Model Updating in Hybrid Simulation of Frame Structures. Proceedings of the 6th International Conference on Advances in Experimental Structural Engineering and 11th International Workshop on Advanced Smart Materials and Smart Structures Technology, University of Illinois, Urbana-Champaign, August 1–2. https://sstl.cee.illinois.edu/papers/aeseancrisst15/261_Wu_Application.pdf
4. Wu, B., and Wang, T. (2014). Model updating with constrained unscented Kalman filter for hybrid testing. Smart Structures and Systems, 14(6), 1105–1129. https://doi.org/10.12989/sss.2014.14.6.1105
5. Chuang, M.-C., Hsieh, S.-H., Tsai, K.-C., Li, C.-H., Wang, K.-J., and Wu, A.-C. (2018). Parameter identification for on-line model updating in hybrid simulations using a gradient-based method. Earthquake Engineering & Structural Dynamics, 47, 269–293. https://doi.org/10.1002/eqe.2950
6. Silva, C. E., Gomez, D., Maghareh, A., Dyke, S. J., and Spencer, B. F., Jr. (2019). Benchmark control problem for real-time hybrid simulation. Author preprint, February 6, Updated_V23 in the official companion-code archive. Article DOI: https://doi.org/10.1016/j.ymssp.2019.106381

## Source and revision audit

### Evidence status and comparison boundary

The complete introduction and repairs are supplied. Detailed central-method evidence remains incomplete. Wu et al. [3] provides a complete original-body comparison on sectional identification and physical hybrid validation. The numerical-model adaptation objectives in Kwon and Kammula [1] and Hashemi et al. [2], the bounded-estimation scope in Wu and Wang [4], and the validation design in Chuang et al. [5] are verified only at the level explicitly stated in their own publisher summaries. No claims about their detailed derivations, comparative performance or unreported limitations are inferred.

The gap is a bounded evaluation question: how two selected model forms, updated from a similar specimen, reproduce a particular physical five-story shake-table response. It is not an assertion that earlier work lacked model updating, nonlinear finite elements, parameter bounds, physical hybrid tests or experimentally informed validation.

### Original-section evidence ledger

| Reference and actual version read | Actual location read | Supported use and boundary | Very short original excerpt |
|---|---|---|---|
| Kwon and Kammula [1], publisher version-of-record record and SUMMARY. First online May 6, 2013, issue 2013. [Publisher](https://onlinelibrary.wiley.com/doi/10.1002/eqe.2307). | Own title/authors/date and SUMMARY, web lines 18–62 and 90–93. Reference list inspected for original-source discovery. Full article body unavailable. | The original summary explicitly describes weighting alternative models during hybrid simulation and reports numerical and experimental implementation. It does not verify the two specific questions in the masked middle passage or detailed performance comparisons. | “applying calibrated weighting factors” |
| Hashemi et al. [2], publisher version-of-record record and SUMMARY. First online August 14, 2013, issue March 2014. [Publisher](https://onlinelibrary.wiley.com/doi/10.1002/eqe.2350). | Own identity/date and SUMMARY, web lines 20–71 and 97–101. | Explicit scope: numerical parameters updated from measured experimental response, comparable component configuration/material/loading, and actual frame hybrid implementation. No attribution of an estimator algorithm or quantified improvement from this summary. | “a physical substructure in the laboratory” |
| Wu et al. [3], original 2015 conference paper hosted by the University of Illinois. Visually checked title page. Not an accessed copy of Wu et al.'s distinct 2016 journal article. | All eight PDF pages. Section 2, pp. 2–3, sectional yield/kinematic-hardening formulation. Sections 3.1–3.3, pp. 3–6, force-based element and parameter/joint estimation. Section 4, pp. 6–8, test setup, case definitions, results and figures. | Direct original support for sectional updating, specimen displacement/force inputs, UKF identification, a physical one-column hybrid test, and an improvement relative to the stated reference. Case A is a hybrid reference using material-test-based fixed parameters. It is not an independent whole-frame shake-table reference. In the implemented case, out-of-bounds estimates are replaced by limits. This is not evidence that the implementation uses the same constrained sigma-point procedure as Wu and Wang [4]. | “Case A served as the reference solution.” |
| Wu and Wang [4], publisher version-of-record record and Abstract. December 2014, OpenAlex date December 25, 2014. [Publisher](https://www.techno-press.com/papers/18786). | Own title/authors/volume/DOI/date and Abstract, web lines 0–11, publisher citation metadata. | Explicit scope: bounded CUKF updating of numerical counterparts from physical measurements and reported numerical, real-time and slower hybrid tests. The full derivation and experimental results were not read. Main-text use is limited to this declared scope. No numerical superiority result is imported. | “confined within certain ranges” |
| Chuang et al. [5], publisher version-of-record record and Summary. First online August 30, 2017, issue February 2018. [Publisher](https://onlinelibrary.wiley.com/doi/abs/10.1002/eqe.2950). | Own authors/title/date and Summary, web lines 20–145 and 169–173. References inspected, especially entries 14–20. | Explicit scope: gradient-based updating, simulated hybrid tests with a reference model calibrated against E-Defense shaking-table results, and parameter-transfer assessment with experimentally derived component responses. This does not establish a directly executed physical hybrid versus whole-frame shake-table comparison. No method/results details beyond the summary are claimed. | “In the simulated hybrid tests” |
| Silva et al. [6], complete local author preprint dated February 6, 2019, Updated_V23. Article identity DOI is provided, but this is not the published article version. | Abstract/title page and introduction. Section 2.2 and the beginning of Section 2.3, printed pp. 4–5. Section 3.3, printed pp. 13–14. Section 3.4 and the opening of Section 3.5 through the first global-response criteria, printed pp. 16–18 and the immediately following extracted text. The end of Section 4.3 and Sections 4.4–4.5, pp. 23–25. Source PDF title and relevant page identities checked. | Direct body support for a virtual RTHS tracking benchmark, controller execution constraints and separate tracking/global-response metrics. Its virtual results do not validate the timing of the present physical model-updating study. | “first three evaluation criteria” |

The supplied brief provides the target-specific method and evaluation facts. Its formulation/implementation excerpt supplies displacement and restoring-force use, the constrained estimator, repeated-component transfer and five-story setup. Its closing-body excerpt supplies both model classes, changing excitation intensities, local hysteresis assessment, modal improvement, opposite peak-response biases and remaining residual-drift error. These are supplied study facts, not external prior-literature evidence. The main introduction describes the evaluation rather than claiming uniform improvement.

### Three masked-sentence repairs

**Opening replacement**

“Hybrid simulation combines physical component testing with numerical analysis to evaluate structural response under earthquake excitation, as described by Hashemi et al. [2].”

Relation added: introduces the combined experimental and numerical method before explaining which components are selected for physical representation.

Corrected surrounding passage:

“Hybrid simulation combines physical component testing with numerical analysis to evaluate structural response under earthquake excitation, as described by Hashemi et al. [2]. Components expected to exhibit significant nonlinearity or to be difficult to model accurately are selected for physical testing as the experimental substructure, while the remaining components are represented numerically.”

The second sentence expresses the supplied selection rationale as a selection practice rather than a universal requirement for every hybrid partition.

**Middle replacement**

“Updating numerical counterparts from specimen measurements offers a way to extend the use of experimental information beyond the physically tested components, as proposed by Hashemi et al. [2].”

Relation added: connects the limited number of tested components to the mechanism of online identification and numerical updating.

Corrected surrounding passage:

“Kwon and Kammula [1] addressed the limited physical representation of repeated components by assigning calibrated weights to alternative numerical models during hybrid simulation. Updating numerical counterparts from specimen measurements offers a way to extend the use of experimental information beyond the physically tested components, as proposed by Hashemi et al. [2]. Hybrid simulation with model updating combines physical testing with online identification to adapt the numerical representation.”

The two questions attributed to Kwon and Kammula in the supplied neighboring passage were not independently verified in the accessible original summary. The corrected passage retains the supported problem and mechanism without that quotation-like attribution.

**Closing replacement**

“Global assessment compares the updated hybrid responses with the physical shake-table reference in terms of modal characteristics and time-domain structural response.”

Relation added: complements local updating/parameter assessment with the whole-structure validation basis and prepares the time- and frequency-domain analyses.

Corrected surrounding passage:

“Local assessment examines the estimated parameters and the agreement of model and specimen hysteresis under different excitation intensities. Global assessment compares the updated hybrid responses with the physical shake-table reference in terms of modal characteristics and time-domain structural response. The time- and frequency-domain comparisons are used to interpret the effects of model selection and parameter updating.”

The supplied brief does not give a computational-cost metric, so “efficiency” was removed from the surrounding passage. An unknown section map is not invented.

### Repaired weak paragraph

“Hybrid simulation uses measured component response together with numerical analysis to assess structural behavior under earthquake loading. Kwon and Kammula [1] and Hashemi et al. [2] already incorporated model updating, and Wu et al. [3] demonstrated sectional parameter identification in physical frame hybrid tests. Wu and Wang [4] also introduced bounded estimation for numerical-substructure updating. These approaches establish that changes in the numerical representation can be addressed during a test. The question pursued here is how model selection and parameter adaptation affect agreement with a physical whole-structure reference. This study compares updated Bouc-Wen and bilinear steel finite-element representations in hybrid simulations of a five-story frame with shake-table measurements, examining both local hysteresis and global structural response.”

False or unverified assertions corrected:

- Calling all of the experiments RTHS exceeded the supplied timing evidence. This is a structural hybrid-simulation/model-updating study. Recursive or online estimation alone does not establish hard-real-time execution.
- Universal accuracy and stability guarantees were unsupported. Tracking quality, loop stability and reference-response agreement are distinct.
- The assertion that all prior work addresses delay alone is contradicted by the model-updating scope of Kwon and Kammula [1], Hashemi et al. [2], Wu et al. [3] and Wu and Wang [4].
- “First complete solution” had no verified basis. Earlier physical hybrid validation is explicitly acknowledged.
- Full-scale validation for every nonlinear specimen was not supplied. The study concerns a specific five-story steel frame and two numerical descriptions.
- Declaring all uncertainty resolved contradicts the supplied model-form, dissipation and residual-drift discrepancies.

### Material revisions from initial.md

1. Made the first paragraph's dependence on both physical and numerical behavior more explicit and stated the assumption behind transferring identified behavior.
2. Recast the prior-work synthesis around the assembled structural response, avoiding a second aim statement.
3. Added the verified three-actuator context to Wu et al. [3] and made its material-calibrated hybrid reference precise.
4. Tightened the distinction between admissible parameter estimates and constitutive mechanisms without claiming that constraints cure model-form error.
5. Kept the complete local preprint of Silva et al. [6] as a limited timing/tracking comparison rather than a substitute for model-updating originals.
6. Repaired the unsupported neighboring attribution in the middle task, removed unprovided computational efficiency from the closing context, and replaced the weak paragraph's priority and universality assertions.
7. Retained six useful references. Broad stability/aging/multi-axis originals were not added to fill the bibliography.

### Exact unresolved evidence and access record

- Detailed comparison with the CUKF hybrid-testing formulation of Wu and Wang [4] needs the complete 2014 original, particularly the constrained transformation, parameter/state definition and physical test results. Undermind reported its PDF unavailable. The publisher supplied the abstract and citation metadata, not the full article body.
- The supplied brief cites Ou et al. (2017) for the detailed HSMU derivation. Its exact eligible original identity and body were not established from the permitted originals. No independent claim about its algorithmic contribution, novelty or prior validation is made here.
- Full-body access to Kwon and Kammula [1], Hashemi et al. [2] and Chuang et al. [5] would be needed to compare detailed assumptions and quantitative performance, or to assert that none previously used the same validation arrangement. Their own summaries suffice only for the restricted positive scope statements used.
- The exact prior originals and derivations behind the brief's Kandepu et al. (2008) attribution were not accessed. That attribution is omitted from the manuscript prose.
- The distinct 2016 journal paper by Wu et al., DOI 10.1002/eqe.2706, was checked only through its own publisher summary and metadata. Its PDF was unavailable. It is not substituted for the complete 2015 conference version actually read.
- Shao et al.'s 2016 online-model-updating paper, DOI 10.1061/(ASCE)EM.1943-7889.0000987, and the 2017 HyTest platform paper, DOI 10.1016/j.advengsoft.2017.05.007, remain unread neighboring-method leads. Exact metadata lookup succeeded, publisher retrieval failed and Undermind PDFs were unavailable. They do not support manuscript claims.
- New Scite discovery and editorial rechecks were unavailable because the monthly quota was already exhausted, with reset reported December 1, 2026 UTC. No retry was made.
- Crossref update/relation metadata was obtained for Hashemi et al. [2] and Chuang et al. [5], with no update-to/relation entries returned. Three other Crossref requests returned non-JSON responses. This is a partial metadata check, not evidence that no editorial notices exist.
- Discovery returned later-dated collateral records despite exact-title queries, including queries with a pre-cutoff operator. Their own metadata was occasionally displayed with an unverified-date label. None was opened for original body evidence, cited or used to establish the historical comparison. Target-family whole blocks were withheld before metadata display.
- No target original, target fulltext, target introduction, answer key, other arm, other output, assembled guide or prohibited writing guide was read. Only the authorized brief and, after initial preservation, repairs supplied target prose.
