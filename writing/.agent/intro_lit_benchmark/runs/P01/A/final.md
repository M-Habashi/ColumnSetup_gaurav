# P01 final record — candidate v1

Study: *An Online Stability Indicator for Real-Time Hybrid Simulation Emphasizing Physical Substructure Degradation*. Literature cutoff: 2026-10-07.

## Refined introduction and integrated literature review

Maintaining stable control as a specimen loses stiffness is necessary for real-time hybrid simulation (RTHS) of degrading structural components. RTHS couples a physically tested component to a numerical representation of the remaining structure through imposed interface motion and measured force feedback. Silva et al. [1] established a benchmark for transfer-system tracking control that incorporates component dynamics, uncertainty and control constraints. During degradation, however, the transfer system operates with a changing specimen. Stiffness loss changes their coupled plant and can amplify its response to the same control action. The controller must therefore be assessed against the evolving plant, alongside the fidelity of the resulting structural response.

Retaining actuator–specimen dynamics is physically justified. Maghareh et al. [2] experimentally validated a controllable canonical model of a servo-hydraulic actuator coupled to a nonlinear specimen, using a damage-controlled device with replaceable coupons. This representation places the specimen within the control plant. A related but distinct stability issue concerns the interaction between the numerical and experimental substructures. Gao and You [3] derived multiple-degree-of-freedom hybrid-system equations and quantified the dependence of delay-induced negative damping on substructure partitioning, with a virtual benchmark comparison. Such assessments explain why tracking errors can have different consequences for different partitions. The present study instead examines internal stability of the outer feedback controller loop around the transfer system and specimen; this loop must be identified explicitly when discussing degradation and robustness.

Online stability warning is already an established research objective. Gálmez and Fermandois [4] formulated a stability warning indicator from experimental feedback work and energy dissipated in the numerical substructure. In virtual tests with constant delays and adaptive actuator compensation, it warned before large responses developed. Its inputs were measured experimental force and numerical-substructure information, without requiring an identified specimen or transfer-system model. The authors' demonstration concerned linear systems, with nonlinear and physical validation left for future work. Their result establishes an energy-based warning capability; it should not be treated as a direct measurement of the robustness margin of a particular tracking-controller feedback loop.

Prior work also addresses changing specimen properties. Maghareh et al. [5] combined model updating, run-time indicators and self-tuning robust control in REFORM-I, including virtual tests with sudden stiffness loss. Importantly, their damaged configurations became less sensitive to interface desynchronization even though the sample linear controller's global performance deteriorated. Thus, degradation need not affect different stability and performance measures in the same direction. Gálmez and Fermandois [6] subsequently demonstrated robustly calibrated adaptive inverse feedforward compensation in virtual cases with stiffness and strength degradation. These studies already connect specimen evolution to online estimation or control. They motivate a more specific question here: how much robustness remains in the selected outer feedback loop as stiffness decreases?

Monitoring must also be connected to a defined intervention. Peiris et al. [7] regulated a virtual damper using energy measurements and experimentally stabilized hybrid tests affected by specimen stiffening and actuator friction. Their experimental comparisons showed that passivity control and model-based compensation have complementary functions: suppressing spurious oscillations does not itself remove actuator lag. This distinguishes stable operation from accurate reproduction of the intended response. For an intervention that switches tracking controllers, both the changing robustness margin and stability during the transition require attention. A warning threshold alone supplies neither the replacement control action nor a stability condition for switching.

The selected studies therefore provide energy-based warning, degradation-aware compensation and integrated test management, rather than evidence for a general absence of online stability assessment. The narrower question pursued here is whether a normalized coprime factor (NCF) stability margin, evaluated for an updated parametric actuator–specimen plant and its outer controller, can warn of diminishing robustness and guide a controller switch during stiffness degradation. This is a different criterion and intervention from the reviewed energy ratio, adaptive feedforward law and REFORM-I boundary-layer threshold. The comparison identifies the specific procedure to be evaluated, without claiming priority for online monitoring, degradation-aware control or robust feedback design.

This study analyzes parameterized specimen degradation and derives a closed-form SISO outer-loop stability boundary, together with a procedure for locating the critical degradation level. Its sensitivity analysis examines the greater susceptibility of more flexible configurations within the analyzed setting. Force and displacement measurements provide stiffness estimates for updating the parametric plant and evaluating the NCF margin online. As robustness diminishes, the indicator triggers a transition from a high-performance controller to a high-robustness controller; a common Lyapunov function establishes stability of the transition under the formulated conditions. Modified-benchmark virtual RTHS evaluates the warning, controller transition and response accuracy under progressive degradation. These results demonstrate the procedure computationally; they do not establish its performance in physical experiments.

## Numbered references

[1] Silva, C. E., Gomez, D., Maghareh, A., Dyke, S. J., and Spencer, B. F., Jr. (2020). Benchmark control problem for real-time hybrid simulation. *Mechanical Systems and Signal Processing*, 135, 106381. https://doi.org/10.1016/j.ymssp.2019.106381

[2] Maghareh, A., Silva, C. E., and Dyke, S. J. (2018). Parametric model of servo-hydraulic actuator coupled with a nonlinear system: Experimental validation. *Mechanical Systems and Signal Processing*, 104, 663–672. https://doi.org/10.1016/j.ymssp.2017.11.009

[3] Gao, X. S., and You, S. (2019). Dynamical stability analysis of MDOF real-time hybrid system. *Mechanical Systems and Signal Processing*, 133, 106261. https://doi.org/10.1016/j.ymssp.2019.106261

[4] Gálmez, C., and Fermandois, G. (2020). Online stability analysis for real-time hybrid simulation testing. *Frontiers in Built Environment*, 6, 134. https://doi.org/10.3389/fbuil.2020.00134

[5] Maghareh, A., Fu, Y., Montoya, H., Condori, J., Wang, Z., Dyke, S. J., and Montoya, A. (2020). A reflective framework for performance management (REFORM) of real-time hybrid simulation. *Frontiers in Built Environment*, 6, 568742. https://doi.org/10.3389/fbuil.2020.568742

[6] Gálmez, C., and Fermandois, G. (2022). Robust adaptive model-based compensator for the real-time hybrid simulation benchmark. *Structural Control and Health Monitoring*, 29(7), e2962. https://doi.org/10.1002/stc.2962

[7] Peiris, L. D. H., Plummer, A. R., and du Bois, J. L. (2021; first online 28 September 2020). Passivity control for nonlinear real-time hybrid tests. *Proceedings of the Institution of Mechanical Engineers, Part I: Journal of Systems and Control Engineering*, 235(6), 914–928. https://doi.org/10.1177/0959651820959003

---

## Evidence audit

### Claim-to-source ledger

“Direct” identifies a finding reported in the opened original, not independent reproduction. “Scope comparison” identifies the trial author's inference from explicit methods. Publisher previews are partial original-source access, not verified unrestricted full text. Each excerpt below is deliberately short.

| Ref. | Claim and role in the argument | Location actually read; short excerpt | Evidence type and access limit |
| --- | --- | --- | --- |
| [1] | Benchmark supplies a realistic tracking-control setting, not proof of the target method. | [Publisher preview](https://www.sciencedirect.com/science/article/pii/S0888327019306028), highlights, abstract, introduction and section previews including “Benchmark problem statement” and “Closure”; “parametric uncertainties”. | Direct problem definition. Article body unavailable; no equation-level claim is made. |
| [2] | Coupled nonlinear actuator–specimen modeling has experimental support. | [Publisher preview](https://www.sciencedirect.com/science/article/pii/S0888327017305915), abstract, introduction, “Controllable canonical model,” “Experimental validation,” and conclusion snippets; “damage-controlled nonlinear device”. | Direct experimental validation claim within preview scope. Full equations/results unavailable; no universal accuracy or robustness inference. |
| [3] | Delay-induced negative damping depends on partitioning. | [Publisher preview](https://www.sciencedirect.com/science/article/abs/pii/S0888327019304765), abstract and stability-analysis/benchmark snippets; “partition between the numerical and experimental substructures”. | Direct source-reported analytical/virtual result. Full introduction and conclusion were not obtained; no claim that this method models every effect as pure delay. |
| [4] | Energy warning predates this study; its demonstrated scope is linear virtual testing. | [Original full article](https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2020.00134/full), §§2.2–2.3, Eq. (10), §4 and Figs. 7/13, §5; “demonstrated for linear systems”. Scite full text also read. | Direct method/result; source-reported validation boundary. Its lack of plant identification is explicit in §5, not inferred from the abstract. |
| [5] | Degradation-aware integrated management already exists; damage changes distinct measures differently. | [Publisher PDF](https://www.frontiersin.org/articles/10.3389/fbuil.2020.568742/pdf), “Framework Description,” run-time indicators/emergency stop, “Numerical Validation,” Studies 2–3, Figs. 13–17, conclusion; “less sensitive to desynchronization”. Also Scite full text. | Direct virtual findings. Comparison with the target's NCF criterion is a scope inference. |
| [6] | Robust adaptive compensation already accommodates degrading nonlinear models in virtual tests. | [Original full HTML](https://onlinelibrary.wiley.com/doi/full/10.1002/stc.2962), §2.1 Eqs. (1)–(8), §4 calibration, nonlinear case D Eqs. (23)–(26)/Table 5/Figs. 15–18, §6; “both strength and stiffness degradation”. | Direct virtual finding. Feedforward adaptation differs from the target's two-controller switch; this is a scope comparison, not a defect attributed to [6]. |
| [7] | Energy-dissipating intervention can stabilize nonlinear physical tests; lag compensation remains distinct. | Scite original full text, “Theory and method,” experimental comparisons Figs. 11–17, conclusion; [lawful Bath peer-reviewed manuscript](https://purehost.bath.ac.uk/ws/portalfiles/portal/211333559/PC_for_Nonlin_RtHT.pdf), title/version and abstract/introduction checked; “does not compensate lag directly”. | Direct physical experimental findings and source-reported qualification. No claim of unconditional stability across specimens. |
| Author specification | Stiffness-loss amplification, SISO boundary, updated parametric plant, NCF indicator and common-Lyapunov switching are target facts. | Assigned brief.md, “Study facts,” supplied abstract and closing body. No externally sourced excerpt required. | Author-provided technical specification, not independently reproduced. Target validation is virtual only. |

### Comparison on common axes

| Method | Evidence/test condition | Signals or information | Identification/uncertainty treatment | Criterion | Intervention |
| --- | --- | --- | --- | --- | --- |
| SW [4] | Linear virtual tests; delay/compensation scenarios | Experimental force; numerical motion/damping | No specimen/transfer model identification required | Feedback work relative to numerical dissipation | Proposed stopping threshold |
| REFORM-I [5] | Virtual stiffness-loss cases | Plant measurements and model states | Particle-filter updating; bounded uncertainty | Sensitivity envelope; tracking-error boundary layer | Self-tuning robust control; emergency decoupling |
| rAMBC [6] | Virtual nonlinear degradation | Commanded/measured displacement and derivatives | Initial transfer model; online gradient updates; offline robust gain calibration | Tracking/compensation metrics | Adapt inverse feedforward parameters |
| Passivity [7] | Physical nonlinear hybrid tests | Force/velocity on both sides | Energy calculation; plant characterization unnecessary for passivity action | Spurious transfer-system energy | Variable virtual damping |
| Present specification | Modified-benchmark virtual degradation | Measured force/displacement for stiffness | Updated parametric plant | Outer-loop NCF margin | Two controllers; common-Lyapunov-qualified transition |

The bounded gap is a question about the selected plant, loop, robustness measure and switching procedure. It is not a conclusion that these prior methods cannot detect degradation. Nor does the table establish that no other publication has combined similar elements. A decreasing NCF margin of an updated plant is not by itself a proof of stability for an arbitrary time-varying nonlinear experiment; the supplied transition analysis has its own conditions.

## Contextual sentence repairs

The bracketed citation [1] in the opening repair packet belongs to that packet's unprovided bibliography. It cannot automatically be mapped to reference [1] of this trial. The replacements below use the supplied contexts, not hidden original wording.

1. **Opening replacement:** “Assessing a new structural component requires evidence that its predicted response represents its behavior under the loads of interest.”

   **Relation added:** Establishes the engineering purpose for prediction before the next sentence identifies idealizations in computational models. The following calibration/validation sentence can then explain how confidence in prediction is developed. This is a framing proposition, not an attributed finding or a cost claim. The packet's existing [1] still needs its own bibliography checked.

2. **Middle replacement:** “Such a representation does not retain the stiffness-dependent gain and dynamics of the coupled actuator–specimen plant that determine the internal stability of the outer feedback controller loop.”

   **Relation added:** Explains why the stated pure-delay idealization is insufficient for the present mechanism, connecting a modeling choice to the quantities needed for outer-loop analysis. This follows the supplied plant specification and the coupled-model scope in Maghareh et al. [2]. It does not endorse the preceding sentence as a characterization of every cited study: the unavailable ‘aforementioned’ reference set must be checked. In particular, [3] distinguishes inherent phase lag from communication delay, and [5]–[7] retain richer dynamics. The final introduction avoids that blanket premise.

3. **Closing replacement:** “Virtual RTHS under progressive stiffness degradation is used to evaluate the warning and the controller transition, whose stability is established through a common Lyapunov function under the formulated conditions.”

   **Relation added:** Converts the proposed monitoring/intervention sequence into a defined evaluation and names the transition criterion. It does not imply physical validation or unrestricted nonlinear guarantees. Two neighboring claims in the supplied context remain unverified: that degradation is the ‘most prevalent’ disruption, and that a generally described ‘transfer system’ loop is the same as the specified outer controller loop. Those claims should be narrowed in an actual manuscript; no manuscript was edited here.

## Repaired weak paragraph

Specimen degradation changes the actuator–specimen plant and can reduce the robustness of the outer feedback controller loop. Existing work already provides online energy-based warning, as demonstrated by Gálmez and Fermandois [4], and adaptive compensation for degrading specimens, as demonstrated in their later virtual study [6]. The present objective is to evaluate an NCF margin using a parametric plant updated from force- and displacement-based stiffness estimates, and to use this indicator to trigger a switch between high-performance and high-robustness controllers. A common Lyapunov function establishes stability of the transition under the formulated conditions. Modified-benchmark virtual RTHS evaluates the procedure during progressive degradation; physical experimental validation remains future work.

### Corrections to the weak assertions

| Original assertion | Status | Correction and reason |
| --- | --- | --- |
| “revolutionary” | Unsupported evaluative language | Removed; it supplies no engineering proposition. |
| “guarantees accurate and stable testing for every structure” | Unverified universal, contradicted as a general guarantee by the reported instability/error scenarios | State the test/control problem and retain separate accuracy and stability assessments. |
| “All previous studies assume that delay is the only cause of instability” | False blanket characterization of the opened literature | Coupled nonlinear modeling [2], integrated control [5], degradation-aware compensation [6] and nonlinear physical tests [7] supply counterexamples. |
| “none can recognize degradation” | False | [5] explicitly updates changing specimen parameters; [6] explicitly tests stiffness/strength degradation. |
| “entirely model-free” | False relative to the supplied target specification | The target evaluates the margin using an updated parametric plant. [4]'s absence of plant identification must not be transferred to this target. |
| “validated in full-scale physical experiments” | False relative to the supplied target specification | Evidence is virtual RTHS; physical validation is pending. |
| “switches smoothly for every nonlinear specimen” | Unverified universal | Restrict smooth transitions to the supplied virtual demonstration and stability to its formulated conditions. |
| “eliminating the need for further stability studies” | Unverified and unjustified inference | The stated demonstration cannot establish arbitrary specimen behavior; physical validation remains open. |
| “first complete solution to the RTHS problem” | Unverified priority and completeness claims | Remove both; identify the particular loop, indicator and intervention instead. |

## Material revisions and argument review

- The opening now begins with stable control during stiffness loss, placing the practical problem before the benchmark. The paragraph closes on assessment of the evolving plant, enabling the next paragraph to distinguish the two feedback interactions.
- The plant-model paragraph now states which loop the target analyzes. The contrast is between explicitly defined questions, without assigning a pure-delay-only assumption to all prior work.
- The online-warning paragraph credits [4] directly, then separates its energy criterion from the target's margin. Its linear validation boundary is source-reported, not inferred from an omission.
- The degradation paragraph adds [5]'s differing trends in delay sensitivity and global performance. This prevents an unsupported inference that stiffness loss necessarily worsens every stability measure, and makes [6]'s overlapping degradation cases explicit.
- The intervention paragraph distinguishes response fidelity from stability and states why a switch needs its own transition criterion. This is engineering reasoning, not a finding attributed to the passivity experiment.
- The gap now asks a bounded question about the NCF outer-loop criterion and specified intervention. It removes any suggestion that absence of this feature makes the earlier work deficient or proves historical priority.
- NCF is defined before the closing methods paragraph. The closing distinguishes author-supplied analytical contributions from virtual evaluation and physical validation. No model-free estimator, continuously varying adaptive factor, or Paper 2 method is imported.

## Unresolved evidence and retrieval limitations

1. Unrestricted originals for [1]–[3] were not obtained. Scite read_fulltext returned no readable text/contentDenied, and direct ScienceDirect opens returned HTTP 403. Search retrieval exposed substantive original publisher previews, not only one-line snippets; the claims retained are restricted to those passages. Full introduction/conclusion/method/result inspection could not be completed for [3]. Neither access failure is treated as full-text verification.
2. Scite returned abstract-only/contentDenied for [6]. The lawful Wiley full HTML subsequently supplied its introduction, method, degradation results and conclusion. The initial access failure remains part of the record, although source-specific verification was possible through the fallback.
3. REFORM publisher HTML repeatedly timed out, and PMC served a browser check. Scite full text and the publisher PDF resolved the evidence need. The SAGE direct page timed out; Scite original full text and the lawful Bath manuscript provided the cited material for [7].
4. Additional falsification searches found time-varying vehicle–bridge stability prediction (Liu, Tang and Enokida, 2024, 10.1016/j.ymssp.2024.111463) and multi-axial H-infinity loop-shaping compensation (Xie et al., 2025, 10.1002/eer2.70003). Original publisher preview/abstract material was read, but full methods were not obtained for these leads. They reinforce the decision to avoid saying prior stability work is exclusively time-invariant or purely delay based. They are not evidence of an absence of NCF monitoring or switching.
5. The NCF margin is an adopted robustness concept, not an invented contribution of this study. The foundational original by Glover and McFarlane (1989), “Robust stabilization of normalized coprime factor plant descriptions with H-infinity-bounded uncertainty,” *IEEE Transactions on Automatic Control*, 34(8), 821–830, https://doi.org/10.1109/9.29424, was available through Scite only as its abstract; direct DOI access failed. The draft therefore makes no detailed theorem, exact uncertainty-radius, or original derivation claim about NCF theory. Its target-specific use follows the supplied author specification. A full theoretical citation check remains needed before manuscript submission.
6. Scite returned no indexed matches for retraction, correction, erratum or concern when each filter was applied to the seven numbered references. Missing editorialNotices fields are not interpreted as affirmative certification. Complete author order and publication metadata were checked against original publisher material; [7] is cited by its 2021 issue year with 2020 first-online timing disclosed. [3]'s publisher rendering uses Shawn You, whereas Scite adds a middle initial; the publisher form is used.
7. No target original, target full text, target introduction, answer key, other candidate output or existing project writing guide was opened. No known target-introduction exposure occurred. The masked repair contexts are authorized supplied input. Claims about the target are accepted author specifications, not independent computational verification.
