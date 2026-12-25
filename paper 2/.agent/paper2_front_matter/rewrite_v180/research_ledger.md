# v180 research ledger

Research date: 3 November 2026. Research only. Citation numbers refer to v179. No manuscript prose, existing file, or main/ file was changed. The sole deliverable is this ledger.

## 1. Summary of verdicts

- **SUPPORTED:** difficult-to-model/nonlinear components motivate physical testing. Instability can damage specimens/equipment. Paper 1 demonstrates degradation-related outer-loop gain amplification, stiffness-updated NCF monitoring and controller switching virtually.
- **SUPPORTED-NARROWER:** damaged components can make repetition costly and require replacement. A stopped test does not invariably require a new specimen.
- **NOT SUPPORTED as a blanket claim:** [4]–[7] represent every transfer-system effect solely as delay. Gao and You explicitly include amplitude error. Maghareh 2014 distinguishes actuator dynamics from pure delay.
- **NOT SUPPORTED:** [9]–[11] only warn/decouple rather than adapt. REFORM contains self-tuning robust control and improved continuing virtual responses after stiffness loss.
- **NOT SUPPORTED:** all [12]–[21] are tracking-only adaptive compensation. Peiris includes stability-directed passivity control. Chen 2026 uses a fixed, offline-designed robust controller.
- **Gap:** a field-wide absence claim is unverified. Narrow the question to online outer-controller robustness-margin estimation driving adaptation during physical stiffness degradation. Bartl 2020 and prior self-tuning robust control are particularly important comparisons.

Evidence standard: original-body passages establish mechanisms, evaluations and limitations. An abstract establishes broad aim only. **UNREAD** means the specific proposition cannot be certified, not that it is false. “Not reported” below concerns the inspected formulation/evaluation, never an inherent inability.

## 2. Claim–source tables

Local roots: **P** = writing/ref_papers/, **E** = writing/.agent/paper2_front_matter/expansion/, **R** = writing/.agent/paper2_front_matter/research/. PDF pages are one-based unless journal pagination is given. “source_library/retest_bank” resolves under writing/.agent/intro_lit_benchmark/. Quotes normalize line breaks/ligatures and contain at most 25 words each. Reused verification comes from literature_evidence.md, E/expanded_ledger.md, E/monitoring_sources.md, E/adaptive_sources.md and E/EEI2009_original_read.md. The latter supersedes historical EEI access failures.

### Item 1: opening and consequences

| Proposition / verdict | Original-body anchor and access | Exact supported scope |
|---|---|---|
| Physical testing of nonlinear/difficult components: **SUPPORTED** | Ou et al. 2020, P10/fulltext.txt, §1, PDF p.1: “expected to experience significant nonlinearity or (2) difficult to model accurately and are thus tested physically”. [Publisher](https://doi.org/10.3389/fbuil.2020.00103), local publisher original. | Physical components supply nonlinear or difficult-to-model behavior. This does not imply that every physical component must degrade. |
| Instability can damage specimen/equipment: **SUPPORTED** | Gálmez and Fermandois [10], P07, §1 p.2: “excessive displacements in the system that can damage the physical specimen or the laboratory equipment”. [Publisher](https://doi.org/10.3389/fbuil.2020.00134), local publisher original. | Potential damage motivates early warning. No quantified damage probability or economic loss is established. |
| Repetition is costly: **SUPPORTED-NARROWER**. Mandatory replacement after every stop: **NOT SUPPORTED** | Ahmadizadeh and Mosqueda [9], §1, journal p.1987: “repeating a hybrid simulation due to unacceptable accuracy can be costly due to damage to experimental substructures”. P/supporting/EEI2009, complete publisher original. Ou §3, PDF p.4: “all columns with any evidence of yielding are replaced with new ones”. | Repeating tests **can** be costly when specimens are damaged. Ou reports replacement of yielded columns between tests, not a universal rule triggered by stopping. |

These three works suffice for the opening. Prefer “may require replacement of damaged components” to “must be repeated with a new specimen.”

### Item 2: predictive delay analyses

| Reference / verdict | Original location, quote and access | Permissible limitation |
|---|---|---|
| Wallace [4]: **SUPPORTED-NARROWER** | E/evidence/Wallace2005_DDE_author_repository.txt, §2, PDF pp.3–4, Eq.(2): “In our modelling we take τ to be constant”. Complete author manuscript, [author repository](https://empslocal.ex.ac.uk/people/staff/js543/documents/MSNWK05.pdf). §§3–4 establish critical delay and physical compensation assessment. | The worked mass–spring model delays spring restoring force, with x(t)=z(t−τ). It does not identify a separate evolving C(s)H(s,k) robustness margin. This is an inference from the model boundary, not a universal failure theorem. Physical substructure is a spring. |
| Maghareh [5]: **SUPPORTED-NARROWER** | E/evidence/Maghareh2014switch_local_original.txt, §§2–3, journal pp.1225–1230: “under certain conditions, the phase of the actuator frequency response function can be approximated as linear and modeled as a pure time delay”. Local journal-layout original, [author PDF](https://engineering.purdue.edu/~jfrhoads/Publications/SSS_2014.pdf). | Critical-delay/partition diagrams use an approximation. §§2.3–2.4 explicitly distinguish dynamics from delay. §4 considers weak nonlinearity. §5.1, pp.1238–1240 provides physical evidence. Do not call it exclusively linear, purely virtual, or controller switching. |
| Maghareh [6]: **UNREAD** for the requested loop/gain limitation | [Publisher Summary](https://doi.org/10.1002/eqe.2775), no original-body quote available. Broad aim only: “PSI is extended to any linear multi-degree-of-freedom (MDOF) system.” Full-text link returned abstract. | Linear-MDOF predictive assessment is supported as aim. Exact feedback representation and exclusion of degradation-driven gain amplification remain unverified. 2017 issue, online 2016. |
| Gao and You [7]: **NOT SUPPORTED** for “delay only”, **UNREAD** for full mechanism exclusion | [Publisher Introduction, final paragraph](https://www.sciencedirect.com/science/article/abs/pii/S0888327019304765): “desynchronization errors (delay and amplitude)”. Partial original body/section previews, complete formulation unavailable. | EOM treats linear arbitrary partitions and includes amplitude as well as delay. Virtual benchmark evaluation is reported. No verified basis for saying it excludes every gain effect or proving it cannot detect this mechanism. |

**Synthesis verdict: SUPPORTED-NARROWER.** These studies support configuration-level predictive stability assessment. The inspected formulations do not supply Paper 2’s online, separately identified outer-controller NCF margin. Do not equate a force-feedback critical delay with the classical delay margin of an already selected outer loop. Paper 1’s example cannot certify every limitation of [4]–[7].

### Item 3: Gomaa [22], Paper 1

| Proposition / verdict | Original-body anchor and access |
|---|---|
| Stiffness loss amplifies outer-loop response and reduces robustness: **SUPPORTED** | P01_Gomaa_online_stability/fulltext.txt, §2, Figures 4–5: “instability triggered by the degradation is closer to being caused by a gain amplification in the outer controller loop”. Complete submitted Rev1 DOCX and extraction. |
| Delay margins miss the illustrated gain vulnerability: **SUPPORTED-NARROWER** | §2 margin trends, §§3–4 classical/NCF comparison: “the DM fails to indicate potential low robustness against gain amplifications”. This is the studied degradation mechanism and controllers, not proof that all delay-based analyses fail. |
| Stiffness-updated NCF and controller switching, virtual evaluation: **SUPPORTED** | §§4–6, especially §6.4: “the effective specimen stiffness is estimated using a moving least-squares fit”. §5 establishes the switching construction. §6 states: “A vRTHS is presented to demonstrate the practical application of the proposed stability indicator”. It uses vRTHS with degrading Bouc–Wen behavior and high-performance/high-robustness PI controllers. |

Year, acceptance and DOI remain unestablished. Native DOCX governs equations. Its switching guarantee depends on its stated linear-model assumptions and does not transfer to Paper 2’s continuous scaling.

### Item 4: online indicators and intervention

| Reference / verdict | Body anchor and access | Evaluation and measured limitation |
|---|---|---|
| EEI [9]: **SUPPORTED-NARROWER** | §7, journal pp.1993–1995: “the simulation could have been stopped at 4 s”. Local complete publisher original. §§4.1–4.2 define combined experimental/numerical energy error. | Nonlinear virtual studies (§6), physical low-amplitude SDF/two-DOF records (§7). Warns of excessive error without an indicator-driven controller update in these demonstrations. “Could” refers to a retrospective warning comparison, not an automatically implemented stop. Thresholds are application dependent (§8). |
| SWI [10]: **SUPPORTED-NARROWER** | P07, §5, p.13: “effectiveness of the SW indicator is demonstrated for linear systems”. §§2.2–2.3 pp.3–4 define work/dissipation comparison. Local publisher original. | Linear virtual benchmark with constant delay and adaptive compensation. Nonlinear/physical validation remains future work. SW monitors rather than directly updating compensation. Adaptive compensation is present, so do not claim no adaptive controller was used. |
| REFORM [11]: “only warns/ends test”: **NOT SUPPORTED** | P03, “Virtual RTHS Studies and Results,” p.12: “significant improvements due to the built-in adaptation and robustness capabilities within REFORM-I”. Local publisher original. | Self-tuning robust control pp.4–6, particle-filter updating pp.4–6, delay-based sensitivity and tracking-error threshold pp.6–7. Emergency decoupling p.7 ends the coupled earthquake test **when activated**. Studies 2–3, pp.8–12 impose 50% stiffness loss. Integrated framework evaluation is virtual, not evidence that adaptation always terminates loading. |

Energy monitors may register consequences of outer-controller instability. Their different assessed quantity does not establish blindness to that instability.

### Item 5: each compensation/control study

For body-verified tracking methods, **SUPPORTED-NARROWER** means command compensation is the demonstrated task and no explicit online NCF-margin regulation is reported in the inspected sections. It does not mean stability is ignored.

| Work / verdict | Body quote, location and basis | Evaluation/specimen boundary |
|---|---|---|
| Chae [12]: **UNREAD** for detailed limitation/evaluation | No body quote. [Wiley Summary](https://doi.org/10.1002/eqe.2294) establishes broad ATS aim. Publisher/full-text and author-repository searches yielded abstracts. | Tracking/nonlinear combined-system compensation is the stated aim. Regression mechanism, physical configuration, specimen class and absence of margin regulation cannot be certified from body here. |
| Calayir [13]: **SUPPORTED-NARROWER** | §3: “Although a formal stability analysis is not presented”. Reused original publisher-body verification in literature_evidence.md §14, [publisher](https://doi.org/10.3390/act14110525). §2.4 covers online least squares. | Virtual multi-axial linear benchmark, uncertain plants, bounded observed commands/coefficients. No physical degrading specimen or explicit outer-loop-margin regulation demonstrated. Current retrieval was rate-limited. |
| Palacio-Betancur [14]: **SUPPORTED-NARROWER** for tracking/virtual scope, **UNREAD** for original low-signal mechanism | [Original Introduction, final paragraph](https://www.sciencedirect.com/science/article/abs/pii/S0888327019305667): “limitations for low intensity simulations”. Partial publisher body only. Method preview identifies PID plus CATS. | Virtual three-story linear benchmark. Full conditional/RLS equations and low-displacement noise mechanism remain unread. Aguila’s later account is corroboration, not original-body access to 2019. |
| Aguila [15]: **SUPPORTED-NARROWER** | P05, §2.3.3, pp.7–8: “Conditional adaptation to improve tracking for high noise-to-signal ratio”. Local publisher original, tuning p.9. | Virtual multi-axial linear-elastic steel frame, translation/rotation. Displacement threshold xtr=0.05 mm restricts updates. Supports conditional noise-sensitive estimation context, not a universal low-amplitude failure theorem. |
| Ning [16]: **SUPPORTED-NARROWER** | Local publisher original, source_library/retest_bank/Ning2020.txt, §§3.2–3.3 pp.8–9: “the discrepancy between the desired displacement and the measured displacement is minimized”. | KF coefficient updating/predicted command. 252 virtual linear-benchmark runs, no degrading physical specimen. Slow variation assumed between steps. |
| Ruiz and Song [17]: **SUPPORTED-NARROWER** | P11, §2 p.2: “only the transfer function model is used during the command generation (control law)”. Local publisher original, §§2.1–2.3 pp.2–6 and §3 pp.6–11. | Coupled inverse dynamics with EKF/UKF updating, virtual uncertain linear-plant benchmark. Nonlinear parameter estimation is not nonlinear degrading-specimen experimentation. |
| Tsokanas [18]: **SUPPORTED-NARROWER** | Local publisher article with ETH cover, source_library/retest_bank/Tsokanas2022.txt, §2.1, printed p.4: “an ARX polynomial model of the plant is identified and used to adapt the prediction model of MPC”. | Online constrained command prediction. §§3.2–3.3: 200 virtual motorcycle/electric-actuation evaluations with varying dynamics. No physical degrading structural specimen. |
| Chen 2015 [19]: **UNREAD** for detailed limitation | No original-body quote. [Springer abstract](https://doi.org/10.1007/s10518-014-9681-2) establishes adaptive tracking aim. | Abstract reports physical full-scale MR damper/numerical nine-story building, Routh criteria and parameter projection. Thus “no stability treatment” is unsafe. Actual update/guarantee/evaluation sections remain unread. |
| Peiris [20]: tracking-only claim **NOT SUPPORTED** | R/Peiris2020_paged.txt, §2.2 printed p.8: “The passivity damping force is a control signal in the hybrid test to ensure stability.” Complete peer-reviewed author manuscript with Bath cover. | Physical cubic-stiffening spring, adaptive feedforward plus power-based virtual damping in numerical substructure. §§3.1–3.2, PDF pp.12–18 include numerical-stiffness step. This is stability-directed intervention, not physical specimen degradation or outer-loop NCF regulation. |
| Chen 2026 [21]: online-adaptive classification **NOT SUPPORTED** | [Publisher PDF](https://onlinelibrary.wiley.com/doi/pdf/10.1155/stc/8053214), §2.3 p.5: “The optimization is conducted prior to RTHS”. R/new_sources/Chen2026/complete_publisher_pdf_text.txt, pp.3–5, 7–15. | Fixed offline PSO/H∞ design with stability treatment. Virtual and physical single-/dual-actuator nonlinear self-resetting viscous dampers. No online degradation-driven margin adaptation demonstrated. |

## 3. Gap test: closest competitors

Search combined hybrid simulation/RTHS with degradation, failure, online stability, robustness margin, adaptive control, passivity, and physical/experimental verification. Exact-title and author/repository follow-ups included Chen/Ricles, model updating, and 2025–2026 studies. Scite quota failed once, then lawful alternatives were used.

| Closest work | Original evidence and effect on gap |
|---|---|
| **Bartl et al. 2020** | [Repository publisher-layout PDF](https://mediatum.ub.tum.de/doc/1548714/1548714.pdf), “Power-flow Supervision,” PDF pp.7–8, Eqs.(12)–(16), “Experimental Validation,” pp.10–13. Body p.11: “After the stabilization, the adaptation continues”. Power-flow threshold adjusts LMS adaptation gain and leakage/regularization. Physical nonlinear spring tests stabilize and synchronize. **Direct counterexample** to absent experimental monitoring-linked adaptation for nonlinear specimens generally. No degrading specimen or explicit outer-controller NCF margin is demonstrated in these sections. |
| **Maghareh et al. 2020 SRCSys / Maghareh 2017 dissertation antecedent** | Journal body unavailable. Author dissertation, §4.3.6, printed p.173/PDF p.192: “the specimen yields and fails during the course of trajectory tracking experiment”. Physical coupons fail while tracking continues. This is prescribed-motion evidence, not automatically degrading-specimen RTHS. Later §4.3.7 hybrid-test details were not recovered in the follow-up retrieval and remain unresolved. Printed pp.168–170 show compact tracking error relative to a boundary layer, not an NCF margin. The journal abstract reports two experiments. Strong prior adaptive/robust failure-tolerant control, but not verified online NCF-margin-driven intervention. |
| **Chen et al. 2009 / Chen and Ricles lineage** | [Original 2009 conference paper](https://apps.peer.berkeley.edu/events/2009/icaese3/cd/files/pdf/CHEN_Cheng_etal_16.pdf), pp.3–4, Eqs.(2)–(4): “TI is the tracking indicator based on the enclosed area of the hysteresis”. The paper is *Real-time hybrid simulation with adaptive actuator control for structural engineering research*, by Chen, Ricles, Sause and Karavasilis. Physical MR-damper RTHS, pp.4–8. Tracking indicator drives delay-compensation adaptation. This is not a stability-margin estimator. Journal 2010 article remains body-unread and is not substituted for the conference original. |
| **Sepulveda et al. 2024** | [Publisher body](https://onlinelibrary.wiley.com/doi/full/10.1002/eqe.4149), §§2.3, 3–5: “HS were conducted 200 times slower that real-time”. Full-scale yielding/buckling steel subassembly, observed beam-weld fracture. OMU updates numerical hinges. Selective fracture updating was evaluated virtually after fracture was not reproduced in later physical tests (§5.4). Establishes physical nonlinear/damaged HS and online identification, not controller-margin regulation. |
| **Ma, Park and Kwon 2026** | [Publisher abstract](https://doi.org/10.1061/JSENDH.STENG-15985) reports adaptive kinematic transformation and physical hybrid fire tests. **UNREAD** methods/evaluation. Abstract supports broad aim only. Whether thermal degradation and an explicit online stability quantity drive adaptation is unresolved. Prevents treating broad “hybrid simulation” coverage as closed. |

**Recommended gap wording, bounded to verified coverage:** “Among the body-verified studies examined here, experimental verification remains open for online estimation of the outer controller loop’s robustness margin coupled to controller adaptation during physical specimen stiffness degradation. This is the specific experimental extension of Gomaa et al.’s virtual demonstrations considered here.”

Do not replace this scoped statement with “has never been verified experimentally.” Unread central comparisons prevent a categorical priority claim.

## 4. References recommended for addition or follow-up

Priority additions:

- Bartl, A., Peiris, L. D. H., du Bois, J. L., Rixen, D. J., and Plummer, A. (2020), “Power-Flow-Based Stabilization for Adaptive Feedforward Filters in Hybrid Testing,” Experimental Techniques, 44(6), 837–848. DOI: [10.1007/s40799-020-00377-6](https://doi.org/10.1007/s40799-020-00377-6). Basis: repository publisher-layout author’s personal copy with cover sheets, method/experimental body read. Publisher abstract and Crossref metadata checked.
- Maghareh, A., Dyke, S. J., and Silva, C. E. (2020), “A Self-tuning Robust Control System for nonlinear real-time hybrid simulation,” Earthquake Engineering & Structural Dynamics, 49(7), 695–715. DOI: [10.1002/eqe.3260](https://doi.org/10.1002/eqe.3260). Journal abstract/metadata only. Body evidence above belongs to Maghareh’s 2017 Purdue dissertation, *Nonlinear Robust Framework for Real-time Hybrid Simulation of Structural Systems*, §4.3.6, [author-hosted original](https://mechs.designsafe-ci.org/media/filer_public/07/8a/078a55de-a545-4f1d-b2b3-6c1de36df610/amaghareh_2017_nonlinear_robust_framework_forrths.pdf), not the journal version.
- Ou, G., Yang, G., Dyke, S. J., and Wu, B. (2020), “Investigation of Hybrid Simulation With Model Updating Compared to an Experimental Shake Table Test,” Frontiers in Built Environment, 6, 103. DOI: [10.3389/fbuil.2020.00103](https://doi.org/10.3389/fbuil.2020.00103). Basis: local publisher original, §§1–3 and results.

Optional coverage/follow-up:

- Sepulveda, C., Cheng, M., Becker, T., Mosqueda, G., Wang, K.-J., Huang, P.-C., Huang, C.-W., and Uang, C.-M. (2024), “Selective online model updating in hybrid simulation of a full-scale steel moment frame,” Earthquake Engineering & Structural Dynamics, 53(10), 3071–3092. DOI: [10.1002/eqe.4149](https://doi.org/10.1002/eqe.4149). Publisher body §§2–6.
- Ma, R., Park, J., and Kwon, O.-S. (2026), “Development and Validation of Multi-DOF Hybrid Fire Testing Methodology,” Journal of Structural Engineering, 152(7), 04026069. DOI: [10.1061/JSENDH.STENG-15985](https://doi.org/10.1061/JSENDH.STENG-15985). Publisher abstract/Crossref only. Retrieve body before attributing mechanisms.

## 5. Corrections to v179 attributions

No inspected v179 sentence warrants an outright factual reversal. Several planned new limitations would introduce errors that v179 currently avoids.

- Keep v179’s REFORM adaptive-control credit. Replace its potentially unconditional “threshold violation triggers” with the specified **negative run-time stability threshold**, i.e., compact tracking error crossing its boundary. RSI sensitivity alone is not the emergency trigger.
- v179’s low-displacement/noise sentence is broader than the original-body evidence for [14]. [15] directly supports high noise-to-signal conditional adaptation and a displacement threshold. Do not imply both complete originals were read.
- [6], [12] and [19] detailed attributions rely on abstracts or later accounts. Their broad aims can stay, but new mechanism exclusions/evaluation details require original bodies.
- Preserve [20]’s **numerical-substructure** stiffness step and physical **stiffening** specimen. Preserve [21]’s **offline fixed** robust design.
- Do not append “delay only” to [7] or “all linear” to [5]. Do not turn [9]’s physical warnings into either automatic adaptive control or inability to warn.
- “Demonstrated only virtually” for [22] concerns the proposed indicator/switching demonstration, not every experimental observation mentioned in Paper 1.

## 6. Access limitations

Scite returned its 250-call monthly quota limit, reset 1 December 2026. It was not retried. No new comprehensive editorial-notice clearance is claimed.

[6], [12], [19] and the SRCSys journal body remained unavailable after publisher and targeted author/repository routes. [7] and [14] supplied partial publisher bodies. Ma 2026 remained abstract-only after publisher/author-publication searches. A second in-memory retrieval of the 54 MB Maghareh dissertation timed out, leaving its later hybrid-test sections unread. Calayir’s current endpoint returned 429, so verified saved body evidence was reused. Chen 2026 was checked against paginated publisher-PDF text, whose extraction drops some ligatures. No damaged extraction was quoted as a new mathematical result.

New PDF bytes were read in memory, with no extra output files. Existing ledgers were reused, not treated as new original versions. Paper 2’s experimental results and computational implementation were outside this literature-only audit.

