# Final draft — P01 / C

Study: An Online Stability Indicator for Real-Time Hybrid Simulation Emphasizing Physical Substructure Degradation

Historical literature cutoff: 2026-10-07. Instruction set: instructions_v0_baseline.md.

## Manuscript prose

### Refined complete introduction

Real-time hybrid simulation (RTHS) evaluates a structure by coupling a physical specimen with a numerical representation of the remaining system. The transfer system imposes the calculated interface motion, and measured restoring forces feed back into the numerical calculation. Silva et al. [1] establish a benchmark for studying this interaction under realistic implementation constraints. When the physical specimen changes during loading, the experiment must both capture that changing behavior and maintain the controlled interaction needed to represent the intended structure. A loss of stability can prevent the test from delivering useful response data. Monitoring the stability robustness of the control system as the specimen evolves is therefore a practical concern for RTHS involving degradation.

In the configuration studied here, the transfer system and specimen form the plant of an outer feedback controller. As specimen stiffness decreases, the plant can produce a larger response to the same control action, reducing the robustness of a controller designed for its initial state. This mechanism directs attention to internal stability of the outer controller–plant loop. It is related to, but distinct from, the stability of the complete hybrid simulation assessed through an assumed interface delay. The model provided by Silva et al. [1] retains specimen stiffness in the plant dynamics. Such a representation permits examination of the changing controller–plant interconnection without reducing every transfer-system effect to a lumped pure delay.

Existing control methods address uncertainty and synchronization through different architectures. Tsokanas et al. [2] combine robust model predictive control, polynomial extrapolation, and a Kalman filter, evaluating tracking through two virtual RTHS case studies with parameter perturbations. Ning et al. [3] estimate time-varying coefficients of a discrete plant model and use the estimates for adaptive compensation, also assessed through virtual benchmark simulations. These studies establish relevant approaches to maintaining interface tracking. Their tracking assessments motivate a complementary question for a degrading specimen: how much robustness remains in the specific outer feedback loop, and when should a different controller be used? This question requires identifying the loop and plant whose stability is being evaluated.

Run-time monitoring under specimen changes already has important precedents. Maghareh et al. [4] integrate parameter estimation, self-tuning robust control, sensitivity indicators, and a stability threshold in REFORM-I. Their virtual examples include stiffness loss; the reported delay-based partition sensitivity can decrease after damage. Thus, degradation does not necessarily worsen every stability measure. Here, the issue is instead whether the altered plant reduces robustness of the outer controller loop. This distinction concerns the interconnection and mechanism being assessed, rather than the mere availability of updated specimen information.

Gálmez and Fermandois [5] address online warning directly through an energy-based indicator, comparing feedback work with numerical dissipation. Their virtual examples give warning before large displacement growth without requiring a transfer-system or specimen model. The demonstrated cases are linear, with nonlinear and physical validation deferred. This work already meets part of the present aim: detecting dangerous behavior during a test. The question pursued here concerns a model-based robustness margin for the outer controller and its use in selecting an intervention.

The objective is to relate estimated stiffness loss to diminishing robustness of that loop and to connect the resulting warning to a stable controller transition. The proposed indicator evaluates the normalized coprime factor (NCF) stability margin from a parametric plant updated using stiffness information estimated from force and displacement measurements. This approach uses estimated physical information to quantify the robustness of the currently applied controller, and the margin supplies the warning used to initiate intervention. The study combines degradation analysis, online margin evaluation, and controller switching. By relating the warning to the controller–plant interconnection, the procedure gives a defined basis for deciding when to move from the initial controller to a more robust alternative in the studied configuration.

The study first analyzes parameterized degradation and presents a procedure for finding the critical damage level for outer-loop stability. For single-input-single-output settings, it derives a closed-form degradation-related stability boundary and simplifies evaluation of the NCF margin. A sensitivity analysis examines the greater susceptibility of more flexible structures within the analyzed configurations. The indicator triggers a switch from a high-performance controller to a high-robustness controller, with a common Lyapunov function used to establish transition stability. A modified benchmark provides virtual RTHS examples under progressive degradation, showing advance warning and smooth transitions that maintain stable operation and response accuracy in those examples. These demonstrations support the proposed monitoring and intervention procedure within its modeled setting; physical experimental validation remains future work.

### Numbered references

[1] Silva, C. E., Gomez, D., Maghareh, A., Dyke, S. J., and Spencer, B. F., Jr. (2020). Benchmark control problem for real-time hybrid simulation. *Mechanical Systems and Signal Processing*, 135, 106381. [DOI](https://doi.org/10.1016/j.ymssp.2019.106381). Original text read in the authors' preprint dated 6 February 2019, pp. 1–3, 8–11, and 16–22, distributed in their [public V23 archive](https://raw.githubusercontent.com/MECHS-RCN/BENCHMARKS/master/RTHS%20code%20RT%20V23.zip), member `Benchmark_Control_Problem_for_Real_time_Hybrid_Simulation_Updated_V23.pdf`. The final publisher full text was inaccessible; the preprint is the evidentiary version used here.

[2] Tsokanas, N., Wagg, D., and Stojadinović, B. (2020). Robust Model Predictive Control for Dynamics Compensation in Real-Time Hybrid Simulation. *Frontiers in Built Environment*, 6, 127. [Original article](https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2020.00127/full). DOI: 10.3389/fbuil.2020.00127.

[3] Ning, X., Wang, Z., and Wu, B. (2020). Kalman Filter-Based Adaptive Delay Compensation for Benchmark Problem in Real-Time Hybrid Simulation. *Applied Sciences*, 10(20), 7101. [Original article](https://doi.org/10.3390/app10207101). Original body text read through Scite; the direct publisher request was rate-limited.

[4] Maghareh, A., Fu, Y., Montoya, H., Condori, J., Wang, Z., Dyke, S. J., and Montoya, A. (2020). A Reflective Framework for Performance Management (REFORM) of Real-Time Hybrid Simulation. *Frontiers in Built Environment*, 6, 568742. [Original article](https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2020.568742/full). DOI: 10.3389/fbuil.2020.568742.

[5] Gálmez, C., and Fermandois, G. A. (2020). Online Stability Analysis for Real-Time Hybrid Simulation Testing. *Frontiers in Built Environment*, 6, 134. [Original article](https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2020.00134/full). DOI: 10.3389/fbuil.2020.00134.

---

## Audit material

### Refined paragraph outline

1. RTHS coupling and the practical consequence of instability during degradation.
2. Stiffness-dependent plant dynamics and the distinction between outer-controller internal stability and delay-based assessment of the hybrid system.
3. Robust and adaptive tracking approaches, their virtual evidence, and the complementary margin/intervention question.
4. Prior run-time estimation and damage monitoring; why the selected stability measure matters.
5. The closest direct online-warning precedent and the bounded distinction from its energy basis.
6. The specific NCF objective and the model-dependent monitoring/intervention contribution.
7. Analytical scope, switching mechanism, virtual demonstration, and outstanding physical validation.

### Compact evidence ledger

Excerpts below are short locators from the original sources, not evidence borrowed from their literature reviews. Scite character positions refer to the body text returned in this session. Equations with imperfect text extraction were not reconstructed or quoted as verified mathematical formulas.

| Ref. / evidence | Source location actually read | Very short excerpt | Use and scope |
| --- | --- | --- | --- |
| [1] Original authors' archived preprint | §4.2, printed p. 20; Fig. 11 and Eqs. (21)–(22), p. 22; §3.1, pp. 9–10 | “control plant consists” | Supports the coupled plant definition and the explicit presence of specimen stiffness in its dynamics. The equation is an original model specification, not a claim that all RTHS instabilities follow one mechanism. |
| [2] Original body | §2.1, publisher lines 359–389; §3 case-study results and Conclusions, Scite character ranges 23000–31000 and 35000–42000 | “model used in the controller remains the same” | Supports the stated MPC architecture and virtual evidence; no physical validation or universal robustness claim is attributed to it. |
| [3] Original body via Scite | §3, character range 14000–22000; §7 Conclusions, within 53000–61000 | “physical tests are also needed” | Supports discrete-model online estimation, adaptive compensation, and the numerical scope of validation. |
| [4] Original body via Scite | Framework Description / Run-Time Sensitivity Indicator and Stability Threshold, 16000–24000; Numerical Validation, 30000–36500 | “stiffness associated with the experimental substructure drops” | Supports prior parameter-updated monitoring and the simulated damage example. The direction of delay sensitivity is reported for those cases, not generalized to every controller loop. |
| [5] Publisher full text | §2.3, lines 375–386; §4.2, lines 486–530; §5, lines 540–545 | “demonstrated for linear systems” | Supports energy-based online warning and the authors' explicitly stated demonstration limits. These limits do not establish incapability for every nonlinear system. |
| Author-provided target specification | `packets/P01/brief.md`: study facts, abstract, closing body | “updated parametric plant” | Supplies the target's NCF procedure, stiffness estimates, SISO boundary, flexibility finding, common-Lyapunov transition, and vRTHS results. These were not independently rerun or checked against the target manuscript. |

The claim that the outer-loop NCF question complements the cited tracking and run-time measures is the present synthesis of those source descriptions and the author-provided loop definition. It is not an exhaustive priority finding. In particular, the available evidence supports distinguishing measures; it does not support saying that all earlier studies use pure delay, ignore degradation, or lack online assessment.

### Three original sentence repairs

The numbering [1] in the supplied opening context is not used to infer any hidden bibliography. The replacements below are new sentences; none was recovered from an original target introduction.

**Opening replacement**

> Assessing a structural system under dynamic loading requires a credible connection between predicted response and observed physical behavior.

**Relation added:** Establishes the purpose of prediction and observation before the next sentence explains why idealized computational models may require experimental calibration and validation. It introduces no unsupported superlative or historical claim. The general motivation is consistent with the supplied brief and the benchmark problem statement [1].

**Middle replacement**

> Such a representation does not directly resolve how specimen stiffness loss changes the plant seen by an outer feedback controller and the robustness of that controller–plant interconnection.

**Relation added:** Moves from the stated modeling assumption to the particular mechanism examined here. It identifies what the present plant-based analysis resolves, rather than claiming that every delay-based analysis is useless or that all prior studies share that assumption. The plant dependence is supported by [1], §4.2, and the target mechanism is author-provided.

**Closing replacement**

> A common Lyapunov function supports stability of the controller transition, which is demonstrated in virtual RTHS while physical experimental validation remains future work.

**Relation added:** Completes the monitoring-to-intervention progression by stating the basis of transition stability and the actual level of validation, both supplied in the brief.

**Limits of the supplied neighboring sentences:** The phrase “aforementioned RTHS stability studies” cannot be verified as a characterization of unnamed studies from the isolated middle passage. The replacement does not endorse a field-wide pure-delay assumption. The closing context's description of degradation as “the most prevalent disruption” is also unverified by the brief or the sources read. For use as manuscript prose, that neighboring phrase should be narrowed to degradation being the disruption selected for examination. These observations concern the supplied context; they do not change the requested replacements.

### Repaired weak paragraph

RTHS couples numerical and physical substructures through a controlled interface, whose behavior must be assessed as the specimen changes [1]. Prior work already includes parameter-updated run-time monitoring with simulated damage [4] and an energy-based online warning indicator [5]. The objective here is to assess the internal stability robustness of the outer controller loop under stiffness degradation and connect that assessment to intervention. The proposed NCF indicator uses an updated parametric plant, and the controller transition is supported by a common Lyapunov function. Its demonstration uses virtual RTHS; physical validation remains future work.

### False and unverified assertions in the supplied weak paragraph

| Original assertion | Status and correction |
| --- | --- |
| “revolutionary” | Unsubstantiated evaluative language; removed. |
| Guarantees accurate and stable testing for every structure | False as a universal claim: [5], §4.2, includes unstable virtual RTHS cases; its §5 also distinguishes a warning from assurance of response accuracy. Replaced with a need to assess the controlled interface. |
| All previous studies treat delay as the only instability cause, so none recognize degradation | False as stated. [1], §4.2, models the coupled plant; [4] explicitly updates specimen parameters and studies damage. No exhaustive history is implied by these counterexamples. |
| The proposed indicator is entirely model-free | False relative to the author-provided specification: it evaluates an updated parametric plant. |
| Already validated in full-scale physical experiments | False relative to the supplied evidence: the demonstrations are virtual and physical validation is pending. |
| Smooth switching for every nonlinear specimen | Unverified universal extrapolation. The brief supports a transition established through a common Lyapunov function and demonstrated in specified virtual cases. It supplies no every-specimen result. |
| Eliminates the need for further stability studies | Unsupported and inconsistent with the method's explicit transition-stability analysis. Removed; no universal nonlinear guarantee follows from the demonstration. |
| First complete solution to the RTHS problem | Unverified priority and completeness claim with no defined technical scope. Removed. |

### Material revisions from the frozen initial draft

- Recast the tracking-literature transition as a complementary margin-and-intervention question, avoiding an inferred blanket limitation of the cited controllers.
- Made the distinction between the outer controller loop and the full hybrid interaction explicit before stating the gap.
- Added the source-specific observation that a damage event can reduce a delay-based sensitivity measure. This prevents a universal assertion that degradation worsens every stability assessment.
- Replaced general novelty language with the specified combination of a stiffness-updated plant, NCF evaluation, and a common-Lyapunov-supported controller transition.
- Kept all reported target results conditional on the supplied analytical configurations and virtual examples; no numerical values, physical tests, estimator details, or continuous adaptive factor were invented.
- Added the sentence repairs, claim-status explanations, source locations, and access limits separately from the complete introduction. The initial file remains unchanged.

### Unresolved evidence and access limits

- Direct ScienceDirect requests for the supplied Maghareh et al. (2018), Gao and You (2019), and Silva et al. (2020) papers returned HTTP 403. Scite also returned `contentDenied: true` and no readable body for those DOIs. Search previews supplied some abstract/section snippets, but these were not treated as full-paper verification. The first two papers are omitted from the substantive review; [1] was recovered through the authors' lawful public archive.
- The evidence for [1] is the full archived preprint, not a comparison against the final typeset publication. Publication metadata was checked separately. Selected relevant pages, rather than every page, were read.
- The MDPI page for [3] returned HTTP 429. Scite subsequently served original body text with `source: fulltext` and `contentDenied: false`; this is a successful alternative access path, not a claim that the publisher request succeeded.
- The PMC page found for [4] returned a browser-check/reCAPTCHA page. A later direct Frontiers request timed out. Original body text was successfully read through Scite, including the indicator definition and numerical damage results.
- A later Frontiers request for the [2] conclusions timed out after the initial publisher full-text access succeeded. The relevant results and conclusions were successfully read through Scite.
- Glover and McFarlane (1989), DOI 10.1109/9.29424, was explored as foundational NCF literature. Scite served only an abstract and marked full text denied. It is not used as verified full-paper evidence. A search-discovered unaffiliated PDF mirror was not opened. An author-hosted Osinuga et al. (2010) PDF request timed out; that paper is not cited. No claim of inventing the NCF margin is made.
- Scite metadata responses did not expose an explicit `editorialNotices` array for the cited papers. Retraction- and correction-filtered checks returned zero matches with an inconsistent message claiming these already-retrieved DOIs were absent from the index. This leaves the editorial-notice check inconclusive; it is not reported as a clean record.
- Neither a comprehensive priority claim through the cutoff nor a field-wide prevalence ranking of instability mechanisms is established by this search. All five cited works predate the cutoff; no later work is used to establish the gap.
- No target original, target full text, hidden introduction, answer key, other candidate output, or existing project writing guide was read. No incidental target-introduction exposure was observed. Only the assigned brief and, after saving the initial draft, the assigned repair context supplied target text.
