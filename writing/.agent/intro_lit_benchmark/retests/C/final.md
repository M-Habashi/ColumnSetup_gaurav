# P11 refined trial — arm C

## Refined concrete outline

1. Explain the coupled numerical–physical interface, the synchronization problem and the two-actuator benchmark.
2. Establish existing Cartesian inverse-based compensation and physical multi-axial validation. Preserve feedback regulation of coordinates held at zero.
3. Establish the original Kalman-filter parameter-adaptation precedent and its discrete-time command-generation mechanism.
4. Compare same-benchmark conditional time-series compensation with decoupled and optimal feedback architectures, distinguishing state and parameter estimation.
5. Compare same-benchmark decentralized RLS compensation, initialization, filtering and uncertainty evaluation.
6. Use the adaptive MPC alternative to distinguish model identification, state filtering and control. Derive the focused estimator/formulation question.
7. State the four estimation cases, shared TF command generation and the virtual evaluation axes once.

## Manuscript prose

Real-time hybrid simulation (RTHS) combines numerical analysis with physical testing to evaluate dynamic structural response while retaining selected components in the laboratory. The numerical substructure supplies desired interface motions, and measured restoring forces from the physical substructure enter the numerical calculation. Actuator dynamics alter the motion transmitted to the specimen, so compensation is needed to maintain compatibility between the substructures. The multi-axial benchmark developed by Condori Uribe et al. [1] represents this interaction through experimentally identified plant models and provides a common setting for evaluating compensation under uncertainty. Its two hydraulic actuators and stiff coupler impose translation and rotation at a frame node, linking actuator tracking to the boundary conditions required by the structural model.

The distinction between actuator and structural coordinates is central to multi-axial compensation. Commands to a coupled loading assembly must reproduce the desired interface motion while limiting unwanted motion in other coordinates. Fermandois Cornejo [2] developed Cartesian inverse-based feedforward compensation with feedback regulation and validated the framework through physical tests of a steel-column substructure, including nonlinear specimen response. Feedback also regulated Cartesian coordinates prescribed to remain at zero, preserving boundary conditions beyond the actively excited direction. These results establish both inverse-based multi-axial compensation and physical validation as prior capabilities. An adaptive extension must therefore be assessed through its identification mechanism and tested operating conditions, as well as through the coordinates used to measure performance.

Kalman-filter-based parameter estimation already provides a relevant adaptive mechanism. Ning et al. [3] represented the control plant with a discrete-time difference equation and updated its coefficients from command and measured displacements. Their feedforward compensator used desired displacement histories for command prediction to reduce the influence of noisy measured displacement on the generated commands. Ning et al. [3] evaluated this approach in virtual RTHS across structural partitionings, earthquake records and perturbed plant parameters. This study directly connects Kalman-filter parameter adaptation to compensation, while leaving a different application setting from the coupled two-actuator structural benchmark considered here.

Adaptive methods on that multi-axial benchmark provide closer comparisons in plant configuration and interface requirements. Aguila et al. [4] combined conditional adaptive time-series compensation with dynamically decoupled proportional-integral-derivative control and with linear quadratic Gaussian or model predictive control. The time-series formulation uses finite-difference derivatives, recursive least-squares adaptation and a displacement threshold. In the optimal-control alternatives, Kalman filters estimate plant states. Aguila et al. [4] reported improvements in different tracking criteria but different performance between the two actuators, illustrating the need to examine both channels within the coupled system. Their results also show that adding an adaptive compensation layer can be investigated alongside several feedback architectures.

Quiroz et al. [5] addressed the same benchmark through robust decentralized adaptive compensation, with an independent recursive least-squares compensator for each actuator. Offline data initialized the adaptive parameters and covariance matrices, and low-pass filtering reduced noise in the adaptation process. Their virtual evaluation included uncertain plant models, three earthquake inputs and synchronization in actuator and frame coordinates. Quiroz et al. [5] therefore established an adaptive alternative that already addresses coupling through its operation on the multi-actuator assembly. This approach provides a relevant baseline for examining different estimator formulations and their interaction with calibration, filtering and uncertainty evaluation.

A related distinction between identification and command generation appears in adaptive predictive control. Tsokanas et al. [6] used real-time autoregressive exogenous model identification to update a model predictive controller, with a separate linear time-varying Kalman filter providing state estimates and filtered outputs. Their virtual motorcycle study examined changing dynamics, disturbances and measurement noise. The separation of these tasks helps frame the present question: within an inverse-dynamics compensator for a coupled structural plant, how do the parameter estimator and its model formulation affect tracking, noise sensitivity and computational demand? This comparison is particularly relevant when estimation involves signal derivatives, since derivative calculations can amplify measurement noise and motivate filtering.

This study formulates adaptive inverse-dynamics compensation for multiple-input multiple-output RTHS and compares extended and unscented Kalman filters with transfer-function (TF) and discrete-time state-space (SS) parameter-estimation formulations. The resulting cases are EKF-TF, UKF-TF, EKF-SS and UKF-SS. All four generate commands through the TF representation, allowing estimation choices to be examined within a shared command-generation framework. Evaluation uses virtual RTHS on the coupled two-actuator benchmark with plant-model uncertainty, measurement and process noise, and three earthquake inputs. Tracking in actuator and structural-interface coordinates is examined together with simulation-time costs and sensitivity to low-pass-filter removal. The evaluation characterizes the practical tradeoffs among the four estimation cases within this specified virtual test setting.

## Unified references

[1] Condori Uribe, J. W., Salmeron, M., Patino, E., Montoya, H., Dyke, S. J., Silva, C. E., Maghareh, A., Najarian, M., and Montoya, A. (2023). Experimental benchmark control problem for multi-axial real-time hybrid simulation. *Frontiers in Built Environment*, 9, 1270996. https://doi.org/10.3389/fbuil.2023.1270996

[2] Fermandois Cornejo, G. A. (2018). *Development and implementation of a multi-axial real-time hybrid simulation framework*. PhD dissertation, University of Illinois at Urbana-Champaign. Original dissertation version. https://mechs.designsafe-ci.org/media/filer_public/74/26/74260133-ea7a-4d6d-8823-b677965e9cde/fermandoiscornejo-dissertation-2018.pdf

[3] Ning, X., Wang, Z., and Wu, B. (2020). Kalman Filter-Based Adaptive Delay Compensation for Benchmark Problem in Real-Time Hybrid Simulation. *Applied Sciences*, 10(20), 7101. https://doi.org/10.3390/app10207101

[4] Aguila, A. J., Li, H., Palacio-Betancur, A., Ahmed, K. A., Kovalenko, I., and Gutierrez Soto, M. (2024). Conditional adaptive time series compensation and control design for multi-axial real-time hybrid simulation. *Frontiers in Built Environment*, 10, 1384235. https://doi.org/10.3389/fbuil.2024.1384235

[5] Quiroz, M., Gálmez, C., and Fermandois, G. A. (2024). Robust decentralized adaptive compensation for the multi-axial real-time hybrid simulation benchmark. *Frontiers in Built Environment*, 10, 1394952. https://doi.org/10.3389/fbuil.2024.1394952

[6] Tsokanas, N., Pastorino, R., and Stojadinović, B. (2022). Adaptive model predictive control for actuation dynamics compensation in real-time hybrid simulation. *Mechanism and Machine Theory*, 172, 104817. https://doi.org/10.1016/j.mechmachtheory.2022.104817

## Source and revision audit

### Original-section evidence ledger

All six cited sources precede the strict discovery cutoff of 2024-12-16. The source identities below were checked from their own title/publication pages before relying on their methods. Local fulltext extractions were read for the five articles. The original dissertation PDF was read directly with pypdf. Descriptive comparisons below concern these original formulations, not an exhaustive survey or a theorem excluding other methods.

| Source and actual version | Original sections read and decisive location | Supported proposition and short original excerpt |
|---|---|---|
| Condori Uribe et al. [1], publisher version, published 28 November 2023 | Own title/date page. Section 3.1, PDF pp. 4–5, Section 3.2, pp. 5–6, and Section 3.4 transfer-system passage. Section 4.1 overview and the opening assumptions in Section 4.3 were also checked. Overview on p. 1 | Two-actuator coupled benchmark and experimentally identified virtual realization. The body distinguishes a physically actuated implementation from vRTHS. Excerpt, Section 3.1, p. 5: “identified models based on experimental data”. |
| Fermandois Cornejo [2], original 2018 doctoral dissertation, not a journal article | Own title page, PDF p. 2. Chapter 6, printed pp. 143–145, 148 and 151–152. Chapter 7, printed pp. 163–165, 170–172, 174, 176–179, 182, 184–186 and 191–195 | Cartesian inverse feedforward plus feedback. Physical steel-column tests include nonlinear response. Section 7.5, printed p. 178 explicitly assigns zero-target coordinate regulation to feedback, even though Tables 7.2–7.3 quantify the excited ux coordinate. Excerpt: “feedback controller has the main responsibility for ensuring zeroed Cartesian coordinates”. Section 7.6.2, p. 184 supports nonlinear specimen testing. |
| Ning et al. [3], publisher PDF, published 13 October 2020 | Own title/date page. Section 2 and Sections 2.1–2.3, pp. 3–4. Sections 3.1–3.3, pp. 7–9, equations (3)–(17). Section 5, pp. 13–14, and Sections 6–7, pp. 16–17 | KF estimates discrete-model coefficients. Desired rather than measured displacement histories enter the final command predictor. Virtual benchmark study includes uncertainty and multiple inputs in the sense of excitation records, not a claimed coupled multi-actuator validation. Excerpt, Section 3.3, p. 9: “the desired displacements are used to predict the displacement command”. No secondary attribution of a separate paper is treated as verified. |
| Aguila et al. [4], publisher version, published 13 May 2024 | Own title/date page. Section 2.3.1, pp. 5–6, Section 2.3.3, pp. 7–8, equation (20), Section 2.3.4, p. 8, Sections 2.4.1–2.4.2, p. 9, results passage p. 14 and Section 4, p. 15 | Decoupling with PID plus CATS, and CATS with LQG/MPC are prior adaptive same-benchmark designs. Derivatives are finite-difference quantities. RLS and conditional threshold settings appear in Section 2.3.4. KF role in the LQG design is state estimation. Excerpt, Section 2.4.1, p. 9: “Kalman filter is used for full state estimation for LQR.” |
| Quiroz et al. [5], publisher version, published 8 July 2024 | Own title/date page. Section 2.3.2 and Section 3.1, p. 10, equations (9)–(14). Calibration passage p. 11, Section 3.2 and Section 4.1, p. 12, Section 4.2, p. 13, Section 5.2, pp. 15–17, and Section 6, p. 17 | Separate actuator RLS compensators on a coupled plant, initialized offline. Filtering affects adaptation. Virtual uncertain-plant evaluation uses actuator and Cartesian measures and three earthquakes. Excerpt, calibration passage p. 11: “only affects the adaptation process and does not affect compensation directly”. This is the source's filter-delay statement, not a universal filtering claim. |
| Tsokanas et al. [6], publisher article with ETH cover, available online 14 March 2022, issue June 2022 | Own cover/title/date pages. Section 2.1, printed pp. 2–5, algorithm steps 1–6. Section 2.2, p. 5. Section 2.3, pp. 6–7, equations (21)–(25). Section 3 opening and Section 3.2, p. 7. Sections 4–5, pp. 12–14 | ARX parameter identification updates the MPC prediction model. A separate LTV KF filters outputs and estimates states. Virtual motorcycle evidence is retained as such. The general algorithm admits a MIMO state-space model, but the present prose does not claim coupled structural validation. Excerpt, Section 2.3, p. 7: “implemented as two separate blocks”. |
| Supplied P11 brief, controlled input rather than an independently accessed target original | Curated study facts, supplied post-introduction method excerpt and conclusion excerpt | Four estimator/formulation cases, TF-only command generation, virtual benchmark scope, uncertainty/noise, three earthquake inputs, simulation times and filter-removal comparisons. These facts support this study's contribution. They do not establish historical priority. |

### Three sentence repairs

**Opening replacement**

“Real-time hybrid simulation (RTHS), as implemented by Condori Uribe et al. [1], couples physical testing with numerical analysis to evaluate dynamic structural response.”

Relation added: names and defines the technique before “This technique” explains its partition. The supplied following sentence is compatible and can remain.

**Middle replacement**

“The coupled two-actuator benchmark of Condori Uribe et al. [1] requires coordinated actuator motion to reproduce translation and rotation at the structural interface.”

Relation added: supplies a concrete coupling and compatibility mechanism between the motivation for multi-axial loading and its implementation demands.

Corrected surrounding passage, including replacement:

“Moving from single-input single-output to multiple-input multiple-output RTHS expands the interface motions that can be imposed on a specimen. The coupled two-actuator benchmark of Condori Uribe et al. [1] requires coordinated actuator motion to reproduce translation and rotation at the structural interface. Its compensation design must therefore account for coupled dynamics and actuator kinematics within the available computation time.”

The original semicolon was removed to follow the common style. The unqualified larger-solution-space claim was replaced with the supported design requirements. The passage does not assert that every MIMO implementation has a particular solution dimension or computational cost relative to every SISO method.

**Closing replacement**

“The four estimation cases are evaluated through virtual multi-axial RTHS under plant-model uncertainty and noise, using three earthquake inputs to examine actuator and interface tracking, simulation-time costs and sensitivity to low-pass filtering.”

Relation added: connects implementation flexibility to concrete evaluation before the organizational transition. “The remainder of this paper is organized as follows” is only a transition in the supplied fragment. No section map was supplied, so a map is not invented. The complete introduction above ends with the contribution and evaluation.

### Repaired weak paragraph

“Maintaining synchronization in multi-axial RTHS requires compensation for the coupled plant dynamics. Aguila et al. [4] investigated conditional adaptive time-series compensation with several feedback designs, and Quiroz et al. [5] evaluated decentralized RLS compensation under plant uncertainty on the coupled two-actuator benchmark. These methods already establish adaptive multi-actuator compensation as prior capability. The present study examines a different estimation framework by pairing EKF and UKF estimators with TF and discrete-time SS parameter-estimation formulations within an adaptive inverse-dynamics compensator. TF-based command generation is retained in all four cases. Virtual benchmark simulations assess actuator and interface tracking, simulation-time costs and filtering sensitivity under plant-model uncertainty, measurement and process noise, and three earthquake inputs. The objective is to characterize the consequences of these estimation choices for the specified coupled plant.”

Corrections to the supplied weak paragraph:

- Perfect accuracy and stability for every structure are unsupported. Compatibility is a requirement, and compensation performance depends on the system and conditions.
- Fixed-delay, single-actuator-only history is false. Ning et al. [3] estimate time-varying discrete-model coefficients. Aguila et al. [4] and Quiroz et al. [5] directly address the multi-axial benchmark.
- A first complete solution is unsupported. The contribution is the estimator/formulation comparison within an inverse-dynamics framework.
- Equal robustness is contradicted by the supplied study facts. UKF-SS and EKF-SS respond differently to filter removal in the reported cases.
- Full-scale nonlinear physical validation is not supplied for this study. Its evaluation is virtual. Nonlinear estimation and nonlinear physical specimen behavior are distinct matters. Fermandois Cornejo [2] supplies earlier physical nonlinear tests, not evidence that the present study performed them.
- SS estimation does not remove TF command generation. The brief explicitly retains it in all four cases. Elimination of every filtering or calibration need is unsupported. In the supplied filter-removal comparison, degradation is much stronger for EKF-SS than UKF-SS.
- No-uncertainty and no-further-validation conclusions are unsupported. The specified uncertainty/noise studies characterize performance over their tested conditions.

### Material revisions from the preserved initial draft

- Reworked the opening around transmitted interface motion so the physical reason for compensation leads directly into the two-actuator benchmark.
- Removed the initial draft's audit-like instruction about treating multi-axial control as new. The refined text states existing capabilities and derives the comparison positively.
- Connected the physical Cartesian precedent to feedback regulation of zero-target coordinates. A metric reported only for ux is not interpreted as a single-coordinate limitation of the controller.
- Separated KF coefficient adaptation, KF state estimation and ARX parameter identification throughout the review. No distinct SS command-generation law is attributed to the present cases.
- Made derivative-related noise sensitivity the immediate bridge to the study question. The sentence is grounded in the supplied TF-estimation facts and the derivative implementation in Aguila et al. [4], rather than an assumed deficiency of every prior method.
- Preserved the virtual evaluation boundary and replaced broad priority or superiority language with a bounded formulation-and-evaluation contribution.

### Unresolved evidence and access boundaries

The central argument is supported for the scoped comparison presented here. Completion does not imply exhaustive historical coverage or establish first-in-field priority. Two particularly relevant original bodies, Aguila et al. [4] and Quiroz et al. [5], were read and their existing adaptive multi-axial capabilities are preserved.

Gálmez and Fermandois (2022), “Recent developments on robust adaptive compensation in multi-axial real-time hybrid simulation,” is an unresolved original lead identified in the bibliography of Quiroz et al. [5]. An exact-title pre-cutoff web query returned a conference-program lead but did not acquire the original contribution. No independent claim about the 2022 method or priority is made from the later paper's summary. Its original proceedings body would be needed for a separate 2022 attribution or an exhaustive lineage claim.

The target original was not opened. Exact equations, implementation tuning, target section mapping and worst-case real-time deadline compliance were not supplied or independently verified. Simulation-time comparison is retained as a reported evaluation axis, without equating it to a hardware execution guarantee. The 1000-simulation comparison at 0.4-scaled El Centro and the greater filter-removal degradation of EKF-SS than UKF-SS are supplied facts, not independently rechecked target tables.

New Scite discovery and editorial checks were unavailable because of the known exhausted quota, with reset reported as 2026-12-01 UTC. No retry was made. Exact-original web discovery was used with whole-block target-family filtering. No fresh editorial-status verification was completed. No target prose outside the permitted brief and later repair packet was displayed or used. Search results with post-cutoff identity were excluded, including a 2025 two-stage adaptive compensation result.
