# Contextual review of expanded Paper 2 front matter

Verdict: **ready** for the authorized integration, with no required revisions to the reviewed candidate.

Reviewed 2026-11-03 as a fresh contextual reviewer. No children were used. This review writes only this findings file. No manuscript, main code, prose source, references, or instructions were edited. No writer initial draft, writer self-review, benchmark grades, or previous review verdicts were read. No Scite retry, MATLAB session, or physical workflow was used.

## Review scope and evidence policy

Candidate: `expansion/front_matter_expanded.json`, together with `expansion/new_refs_selected.json` and `selected_sources.json`. Baselines: `expansion/baseline_front_matter_v178.json` and `baseline_v178.html`. All 13 introduction/literature/scope paragraphs were read sentence by sentence and across their boundaries, including the transition into the existing Section 2.1. The subsequent methods, experimental results, 51 equations, and Appendix A were read as context. The five requested writing guides, author steering, monitoring/adaptive source reports, and both EEI reports were read.

The requested filename `main_study_contract.md` was not present in the writing tree. The available `writing/.agent/paper2_front_matter/study_contract.md` supplies the detailed study contract and was read instead. Its fixed/adaptive outcomes, reference provenance, and formulation constraint agree with the baseline manuscript context.

The user's explicit authorization of primary abstracts and trusted citing-paper accounts governs this review. Such support is accepted for claims actually contained in those sources. The table below distinguishes it from original-body reading. The already authorized HTML application has no pending author-approval gate in this review.

## Required findings

None. No unsupported attribution, missing essential causal relation, materially misleading comparison, false equivalence to Paper 1, or transferred formal guarantee was found in the current new wording. The optional refinements below do not change the verdict.

## Checks passed

- The candidate abstract text is exactly equal to the v178 baseline abstract text, including punctuation. It should be carried forward unchanged.
- Exactly **22 distinct citation keys** occur in the introduction/literature/scope. They exactly match the selected 22, with no missing or extra work. Every citation uses the named `{citet:...}` form. No bare `{citep:...}` citation occurs.
- Expanding author names, excluding headings, abstract and citation numbers, and counting each inline mathematical expression as one token gives **1,184 words**. The corresponding baseline is roughly 1,128 words. This is modest variation at essentially the requested length.
- No semicolons or occurrence of `whose` occurs in the introduction/literature/scope. The prose uses an impersonal engineering voice. Attribution verbs describe the cited contribution.
- The plant, outer controller loop, measured-force return, reference displacement and measured actuator displacement retain their distinct roles. The transfer-system inventory includes control–structure interaction in the next sentence.
- Delay-boundary design, tracking assessment, energy-error monitoring, energy warning, updated-model protection, adaptive compensation, and outer-controller robustness remain distinct. There is no blanket assertion that earlier methods cannot operate online or have no physical warning evidence.
- The 2014 stability-switch paper concerns a delay boundary, not controller switching. Wallace is the DDE stability work, DOI `10.1002/eqe.513`. The 2017 PSI work remains a distinct reference.
- Chen 2015 and Chen 2026 are distinct author groups and contributions. The former supports physical adaptive feedforward tracking with an MR damper. The latter supports offline optimized robust design applied in physical single/dual-actuator tests.
- The study scope retains initial loop identification and initial output-power reference. It claims no online stiffness estimate, without claiming no model, no prior identification, no calibration, or absence of force sensing in the experiment.
- Eight numerical calibration cases are described as mixing identified plant outputs. They are not presented as nonlinear physical degradation tests or held-out validation.
- The two physical tests use the same tenfold-slowed El Centro record. Fixed-test stoppage at about 4.7 s and adaptive completion without growing oscillation are stated as observed outcomes. They are not a guaranteed warning time or universal stability result.
- The complete-frame reference is explicitly numerical, driven by the same record, calibrated to the completed test's own measured force–displacement history, and frozen before calculating response errors. No independent whole-structure physical validation is implied.
- Paper 1 receives credit for the degradation-related mechanism, separate-factor NCF framework, stiffness updating and switching. Its virtual demonstration motivates the physical follow-on. No switching theorem is transferred to continuous scaling.
- The baseline bibliography already identifies Paper 1 as a submitted author manuscript, Rev1. No publication year or in-press status is introduced by this candidate.

This is a front-matter review. It does not certify a future integrated HTML diff. The root's version workflow should preserve existing Sections 2–4, Appendix A and all 51 equations apart from citation renumbering.

## Adjacent-sentence and paragraph-boundary review

Every internal adjacent sentence pair was checked for the next needed explanation, comparison or consequence. The following records the actual progression and next boundary, rather than treating a repeated word as a transition.

| Paragraph | Internal progression and relation into the next paragraph |
| --- | --- |
| `sec1-p1` | Partition roles lead to imposed displacement, returned force and structural coupling. The next paragraph explains the hardware that imposes the motion. |
| `sec1-p2` | Hardware roles lead to actuator/specimen coupling, plant/controller definition, displacement feedback and changing dynamics. The final distinction between error and stability prepares the benchmark assessment. |
| `s11-p1` | Tracking and structural-response criteria are distinguished, broadened to translation/rotation, and bounded by unavailable actual complete-structure response. This motivates assessment without that response. The next paragraph takes the system-analysis branch. |
| `s11-p2` | Critical-delay modelling leads to partition-dependent boundaries, MDOF extension and the negative-damping mechanism. The ending states their common output, configuration-specific delay tolerance. The next paragraph explicitly adds measurements during loading. |
| `s11-p3` | Frequency-domain tracking assessment is distinguished from combined numerical/experimental energy error. EEI inputs, demonstrated scope and application-specific warnings precede SW's different comparison of injected work and numerical damping. Its linear virtual evidence is bounded. Model updating then supplies another route to an evolving assessment. |
| `s11-p4` | Updated specimen parameters and uncertainty feed critical-delay sensitivity, tracking thresholds and emergency decoupling. Virtual sudden-loss evidence and the closing synthesis connect the estimate to a protective decision. The next paragraph uses measurements for compensation instead. |
| `s11-p5` | Regression and least-squares updates adapt commands. Low-displacement noise supplies a reason for conditional updating, followed by CATS and its multi-axial application. The next paragraph develops the prediction use of estimated dynamics. |
| `s11-p6` | KF and nonlinear KF estimation are tied to inverse command generation, followed by constrained prediction and physical adaptive feedforward evidence. These are related uses of updated descriptions, rather than unrelated source summaries. The next paragraph broadens the physical intervention mechanisms. |
| `s11-p7` | Passivity-based virtual damping and a fixed robust controller provide distinct physical interventions. The next paragraph turns to the specific outer-controller degradation mechanism motivating this study. The transition does not assert that the earlier interventions fail. |
| `s11-p8` | Vulnerability leads to the Paper 1 mechanism, assessed quantity, stiffness-based updating, intervention and virtual evaluation. This establishes the physical follow-on stated at the start of the scope section. |
| `s12-p1` | Physical follow-on and displacement inputs precede the lack-of-excitation reason for the three branches. Initial information and fusion then lead to continuous controller scaling. The next paragraph explains how this implementation is evaluated. |
| `s12-p2` | Endpoint identification, calibration cases and physical tests are introduced in evaluation order. Same-record input precedes the fixed/adaptive outcome. The next paragraph states the separate response comparisons and their reference basis. |
| `s12-p3` | Tracking and floor-response agreement lead to the calibrated numerical reference and frozen parameters, followed by the section map and limitations location. Existing Section 2.1 then expands the safety motivation and physical-verification question already announced. This expected introduction-to-methods overlap does not require changing the protected section. |

The literature is organized around assessed quantities and decisions, with specific physical examples. The compact prediction paragraph contains several papers but remains connected by what identified dynamics are used to calculate. No selected source appears solely to increase the reference count.

## Scientific support and source purpose

Original-body entries below refer to the original source text actually inspected, not the source ledger alone. Only the relevant passages were read unless otherwise stated. An available complete original is not a claim that every page was read.

| Work | Evidence actually inspected in this review | Purpose supported in the candidate |
| --- | --- | --- |
| Silva et al. 2020 | `P08/fulltext.txt`, author preprint dated 2019, single-actuator feedback diagram and evaluation-criteria passages, especially Section 3.5 | Displacement/force coupling, tracking versus structural-response criteria, and generally unavailable reference response in actual tests. |
| Dyke et al. 1995 | Primary ASCE abstract and author-institution abstract, DOI `10.1061/(ASCE)0733-9399(1995)121:2(322)`. Body not read | Hydraulic-actuator model and natural velocity feedback establish actuator/structure coupling. |
| Condori Uribe et al. 2023 | `P02/fulltext.txt`, original abstract, physical implementation, plant uncertainty and evaluation passages | Coupled translation/rotation benchmark, experimental plant and uncertainty. |
| Wallace et al. 2005 | `expansion/evidence/Wallace2005_DDE_author_repository.txt`, correct author-hosted original, Summary and Sections 2–3 and 4–5 passages | Delayed restoring-force feedback, critical delay and experimental compensation assessment. This is not the separate polynomial-prediction paper. |
| Maghareh et al. 2014 | `expansion/evidence/Maghareh2014switch_local_original.txt`, Sections 3, 5.1 and conclusions | Delay-dependent stability diagrams, partition design, and physical/numerical demonstration. |
| Maghareh et al. 2017 | Primary Wiley Summary, DOI `10.1002/eqe.2775`. Body not read | Extension of predictive stability assessment to linear MDOF systems. |
| Gao and You 2019 | Primary ScienceDirect abstract/highlights, DOI `10.1016/j.ymssp.2019.106261`. Body not read | Delay-related negative damping depends on motion control and mass/stiffness partitioning. |
| Guo et al. 2014 | Trusted citing original `P07/fulltext.txt`, Introduction, FEI passage | Frequency-domain actuator-tracking assessment. No moving-window online implementation is incorrectly assigned to Guo. Original Guo body not read. |
| Ahmadizadeh and Mosqueda 2009 | Supplied 10-page native `supporting/EEI2009/original.pdf` opened directly, relevant PDF pages 3–4 and 7–9. Also read the corresponding original text and nonlinear-study discussion in `fulltext.txt` | Combined numerical/experimental error, measured work plus numerical energies, no exact complete-structure response, nonlinear virtual examples and useful warnings in physical test records, with application-specific levels. |
| Gálmez and Fermandois 2020 | `P07/fulltext.txt`, Sections 2.2–2.3, 3 and results/conclusion passages | Positive feedback work versus numerical dissipation, required numerical information, linear virtual warnings including adaptive compensation, and distinction between large error and instability. |
| Maghareh et al. 2020, REFORM | `P03/fulltext.txt`, particle-filter discussion, sensitivity/threshold and emergency-stop passages, numerical-validation description | Updated specimen parameters/uncertainty link to critical-delay assessment and specified decoupling intervention, with virtual sudden stiffness loss. |
| Chae et al. 2013 | Original-author Summary reproduced at Seoul National University, DOI `10.1002/eqe.2294`. Body not read | Time-series compensation with online linear-regression transfer-function coefficient updates. |
| Calayir et al. 2025 | Primary MDPI original indexed body, Introduction, virtual benchmark and controller-application passages, DOI `10.3390/act14110525` | Online least-squares discrete feedforward updates for the virtual multi-axial benchmark. The failed local retrieval file was not treated as body evidence. |
| Palacio-Betancur and Gutierrez Soto 2019 | Original-author abstract at Penn State, DOI `10.1016/j.ymssp.2019.106345`. Conditional-noise rationale checked in the trusted later coauthored `P05` body, Section 2.3.3 | CATS with RLS, and reason to condition adaptation at high noise-to-signal ratio. Original 2019 body not read. |
| Aguila et al. 2024 | `P05/fulltext.txt`, Section 2.3.3 and conditional displacement-threshold/tuning passages | Conditional adaptation and coupled translation/rotation application. |
| Ning et al. 2020 | Complete original text `source_library/retest_bank/Ning2020.txt`, Sections 3.1–3.3 and virtual-evaluation description | KF estimates discrete plant coefficients from displacement data for predicted commands. Evaluation is virtual. |
| Ruiz and Song 2024 | `P11/fulltext.txt`, original abstract, Sections 2.1–2.3 and virtual benchmark passages | EKF/UKF estimation supports coupled multi-actuator inverse-dynamics command generation. |
| Tsokanas et al. 2022 | Complete repository-original text `source_library/retest_bank/Tsokanas2022.txt`, Introduction and Sections 2.1–2.3 | Online ARX identification updates MPC prediction while accounting for actuation constraints. |
| Chen et al. 2015 | Original-author abstract at Illinois Experts, DOI `10.1007/s10518-014-9681-2`. Body not read | Online parameter estimation for adaptive feedforward and physical hybrid tests involving a full-scale MR damper. No physical nine-story building is claimed. |
| Peiris et al. 2020 | `research/Peiris2020_paged.txt`, peer-reviewed author version with Bath cover, passivity formulation and physical stiffening/step-change tests | Adaptive filtering plus numerical virtual damping dissipates actuator-induced spurious power in physical tests. |
| Chen et al. 2026 | `research/new_sources/Chen2026/complete_publisher_pdf_text.txt`, original publisher text with page labels, optimization diagram and physical test passages | Offline optimized H-infinity design, then fixed robust controller in single/dual-actuator nonlinear-damper tests. No binary PDF facsimile was opened for this work. |
| Gomaa et al., submitted Rev1 | `P01_Gomaa_online_stability/fulltext.txt`, Sections 2, 4–6 and conclusion | Gain amplification from stiffness loss, separate controller/plant factors, stiffness updating, switching and virtual degrading-specimen evidence. |

Online corroboration used primary publisher or author-institution records: [Wiley PSI Summary](https://onlinelibrary.wiley.com/doi/abs/10.1002/eqe.2775), [Gao and You publisher abstract](https://www.sciencedirect.com/science/article/abs/pii/S0888327019304765), [Dyke publisher abstract](https://ascelibrary.org/doi/10.1061/%28ASCE%290733-9399%281995%29121%3A2%28322%29), [Chae author-institution abstract](https://snu.elsevierpure.com/en/publications/adaptive-time-series-compensator-for-delay-compensation-of-servo-/), [Palacio-Betancur author-institution abstract](https://pure.psu.edu/en/publications/adaptive-tracking-control-for-real-time-hybrid-simulation-of-stru/), [Chen 2015 author-institution abstract](https://experts.illinois.edu/en/publications/adaptive-model-based-tracking-control-for-real-time-hybrid-simula-2/), and [Calayir publisher original](https://www.mdpi.com/2076-0825/14/11/525). Direct MDPI open returned 429, but the exact-title search retrieved the publisher's actual body passages. No inaccessible original body was inferred from metadata.

## EEI warning interpretation

Exact candidate sentence: “Its evaluation includes nonlinear virtual studies and physical early warnings of excessive error.”

The original supports the distinction expressed here. Section 7 reports an actual stopped SDF test and shows that a 15% threshold would have indicated excessive error earlier in the record. The two-DOF example also shows the warning limit indicating a problem before displacement makes it clear. Section 8 explicitly summarizes an experimentally demonstrated warning level, qualified by application-specific adjustment.

The candidate does not say the early threshold automatically shut down either physical test. Consequently this is not a required correction. Do not strengthen it during integration to an executed automatic early-stop demonstration. EEI's numerical-state and normalization requirements also prevent replacing the current bounded statement with an unqualified model-free claim.

## Optional preferences

1. For maximum clarity about evidence versus executed intervention, the quoted EEI sentence could end “warnings of excessive error in physical test records.” This removes any possible reading of a separately executed warning/shutdown system. The present sentence remains supported and acceptable.
2. Exact sentence: “Physical adaptive tracking was demonstrated by {citet:chen2015}, who estimated system parameters online for feedforward compensation in hybrid tests of a building coupled to a full-scale magnetorheological damper.” If desired, replace the ending with “in hybrid tests coupling a numerical building to a physical full-scale magnetorheological damper.” This makes the partition explicit. The existing wording says hybrid tests and does not assert that the building was physically tested.

## Unresolved evidence and protected issue

No unresolved source-access issue prevents the candidate's bounded claims under the authorized evidence policy. Several attributions rest on original-author abstracts or the specified trusted citing passages, as recorded above. This review does not claim complete-body reading for those works or an exhaustive editorial-notice search.

The known separate-factor NCF versus implemented chordal-expression issue remains unresolved in the existing methods. The new wording neither asserts equality of those expressions nor transfers gain/phase or switching guarantees. Framework-name continuity is acceptable within this authorized front-matter refinement. No outside-scope method redesign is requested.

## Reviewed file fingerprints

- `front_matter_expanded.json` SHA-256: `f0b62e9ccc9455603f8a7294e5da264a8b47c8f75f56caab0472ca15366a968d`
- `new_refs_selected.json` SHA-256: `35b241aef4b30595d94a6683b23ff1737268b9e2d3eca82077d437e1e81622de`
- `baseline_front_matter_v178.json` SHA-256: `5a36fb26e229719ad2577c2be876092b1beb16739d18a281d440759a4e099690`
- `baseline_v178.html` SHA-256: `3d8c854534c85b1a1ae276cdbc2e407acdd3d9271a0f3f88bfc384985a84f063`
