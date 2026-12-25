# P11/A refined reconstruction

## Concrete paragraph outline

1. Physical problem: real-time compatibility requires actuator tracking, while structural-response fidelity remains a separate evaluation quantity.
2. Mechanism and established capability: inverse feedforward plus feedback has a physical Cartesian-control precedent, including regulation of coordinates commanded to zero.
3. Information and intervention: distinguish Kalman estimation of plant coefficients from Kalman state estimation and predictive command generation.
4. Closest benchmark alternatives: CATS control combinations and decentralized RLS already address uncertain coupled plants using adaptive compensation.
5. Adjacent nonlinear estimation: distinguish CUKF structural restoring-force updating from transfer-system plant identification, and retain model-form dependence.
6. Bounded comparison need: assess representation, derivative processing, filtering and computation together within a common compensation mechanism.
7. Contribution and evidence: define four estimator/model cases with one TF command law and describe the virtual tracking, timing and filter-removal evaluation.

## Introduction

Real-time hybrid simulation (RTHS) evaluates structural response by coupling a numerically represented substructure with a physically tested component. Actuators impose interface motions calculated by the numerical model, and measured forces feed back into the simulation. The imposed motions must reproduce the intended boundary conditions on the same time scale as the simulated response. With multiple actuators, tracking is complicated by interactions among the actuators, specimen and loading assembly. Condori Uribe et al. [1] established a two-actuator benchmark that reproduces translation and rotation at a structural interface and separates actuator tracking assessment from comparison of the hybrid and reference structural responses. This distinction is necessary because accurate actuator motion and accurate structural response are different evaluation objectives.

Model-based compensation addresses this interface problem by accounting for the dynamics between the commands sent to the actuators and the measured response. An inverse model generates commands intended to counteract the plant dynamics, while feedback can correct residual errors. Fermandois Cornejo [2] developed a Cartesian feedforward-feedback framework and demonstrated it experimentally with a steel column undergoing nonlinear response. The validation prescribed lateral interface motion and tracked the remaining controlled Cartesian coordinates at zero. This provided physical evidence of multi-coordinate control, with the inverse feedforward model identified before the hybrid test. Online adaptation offers a complementary way to accommodate discrepancies between the identified and operating plant.

Parameter adaptation and command generation can be implemented through different mathematical representations. Ning et al. [3] represented the control plant by a discrete difference equation and estimated its coefficients online with a Kalman filter using command and measured displacements. The resulting feedforward compensator used desired displacement histories to reduce the effect of measurement noise on command generation. Their virtual single-actuator benchmark results demonstrated adaptive compensation under plant uncertainty. Tsokanas et al. [4] used recursively identified autoregressive exogenous models to update a predictive controller, with a separate time-varying Kalman filter estimating states. Their virtual motorcycle study considered changing plant dynamics, disturbances and measurement noise. Thus, the presence of a Kalman filter alone does not identify either the estimated quantity or the command law.

Adaptive compensation has also been demonstrated on the coupled structural multi-axial benchmark. Aguila et al. [5] combined conditional adaptive time series compensation with dynamic decoupling and proportional-integral-derivative control, and with linear quadratic Gaussian or model predictive control. Their virtual benchmark results showed reductions in several tracking errors, with performance depending on actuator and response metric. Quiroz et al. [6] developed decentralized recursive least squares compensation with independently adapted actuator parameters. Offline simulations initialized the compensators, which generated commands from tapped target-displacement histories and updated parameters using measured displacement histories. A low-pass filter was used for noise rejection in adaptation. Their virtual evaluation with perturbed plants and three earthquake records demonstrated tracking in actuator and frame coordinates. These methods already address coupling and uncertainty through adaptation, so a further compensation formulation must be assessed against their achieved capabilities rather than against fixed compensation alone.

Nonlinear parameter estimation also has a role distinct from transfer-system compensation. Ou et al. [7] used a constrained unscented Kalman filter to identify nonlinear restoring-force model parameters during hybrid simulation. Updated parameters were transferred to numerical structural components, and the resulting responses were compared with shake table measurements. Their comparison of phenomenological and finite element descriptions also showed that parameter updating remained dependent on the selected model form. This structural-model application establishes relevant nonlinear estimation experience, but it concerns a different input-output relationship from that used to estimate the command-to-motion dynamics of an actuator plant.

For adaptive multi-axial compensation, the estimator must provide useful parameter updates from noisy signals without imposing excessive computation. The mathematical representation used for estimation can change the required signal processing even when the command-generation mechanism is retained. In the formulations considered here, transfer-function parameter estimation requires signal derivatives and can amplify measurement noise. Selecting an estimator therefore requires assessment of the representation, filtering and computational demands together with tracking at the structural interface. Retaining a common command law permits comparison of these estimation choices within the same compensation mechanism.

This study formulates adaptive inverse-dynamics compensation for a multiple-input multiple-output RTHS control plant. Extended and unscented Kalman filters are each combined with transfer-function and discrete-time state-space parameter-estimation formulations, producing EKF-TF, UKF-TF, EKF-SS and UKF-SS. All four cases use the transfer-function representation for command generation. The framework is evaluated through virtual multi-axial RTHS on the coupled two-actuator structural benchmark under plant-model uncertainty, measurement and process noise, and three earthquake inputs. The comparison examines actuator and structural-interface tracking, simulation-time costs and the effect of low-pass filtering. The reported cases identify differences in tracking and computational cost, including substantially greater sensitivity to filter removal for EKF-SS than for UKF-SS. These virtual results inform the selection of estimation formulations for the investigated MIMO compensation problem.

## Unified references

[1] Condori Uribe, J. W., Salmeron, M., Patino, E., Montoya, H., Dyke, S. J., Silva, C. E., Maghareh, A., Najarian, M., and Montoya, A. (2023). Experimental benchmark control problem for multi-axial real-time hybrid simulation. Frontiers in Built Environment, 9, 1270996. https://doi.org/10.3389/fbuil.2023.1270996

[2] Fermandois Cornejo, G. A. (2018). Development and implementation of a multi-axial real-time hybrid simulation framework. PhD dissertation, University of Illinois at Urbana-Champaign.

[3] Ning, X., Wang, Z., and Wu, B. (2020). Kalman Filter-Based Adaptive Delay Compensation for Benchmark Problem in Real-Time Hybrid Simulation. Applied Sciences, 10(20), 7101. https://doi.org/10.3390/app10207101

[4] Tsokanas, N., Pastorino, R., and Stojadinović, B. (2022). Adaptive model predictive control for actuation dynamics compensation in real-time hybrid simulation. Mechanism and Machine Theory, 172, 104817. https://doi.org/10.1016/j.mechmachtheory.2022.104817

[5] Aguila, A. J., Li, H., Palacio-Betancur, A., Ahmed, K. A., Kovalenko, I., and Gutierrez Soto, M. (2024). Conditional adaptive time series compensation and control design for multi-axial real-time hybrid simulation. Frontiers in Built Environment, 10, 1384235. https://doi.org/10.3389/fbuil.2024.1384235

[6] Quiroz, M., Gálmez, C., and Fermandois, G. A. (2024). Robust decentralized adaptive compensation for the multi-axial real-time hybrid simulation benchmark. Frontiers in Built Environment, 10, 1394952. https://doi.org/10.3389/fbuil.2024.1394952

[7] Ou, G., Yang, G., Dyke, S., and Wu, B. (2020). Investigation of Hybrid Simulation With Model Updating Compared to an Experimental Shake Table Test. Frontiers in Built Environment, 6, 103. https://doi.org/10.3389/fbuil.2020.00103


## Source and revision audit

### Evidence status and comparison boundary

The introduction and repair prose are complete. The scoped argument has original-body support for its seven cited references. Coverage of the nearest prior inverse-model and nonlinear-estimation alternatives remains incomplete: the original bodies of Chen et al. (2015), DOI 10.1007/s10518-014-9681-2, and Erazo et al. (2024), DOI 10.1061/JENMDT.EMENG-7482, were not accessible through the attempted routes. Their titles and bibliographic records are discovery leads, not verification of method details. The introduction therefore makes no first-use, field-wide absence, or superiority claim over these methods. It presents a formulation-and-evaluation contribution against demonstrated prior adaptive capabilities. The proposed four cases are compared with each other in the supplied facts, without claiming a new head-to-head comparison against every cited prior controller.

Central comparison axes are: (i) the estimated quantity, plant coefficients versus states or structural restoring-force parameters, (ii) the physical mechanism, command-to-motion compensation versus structural-model updating, (iii) the information used, commands, targets and measured histories, (iv) uncertain plant and noisy measurements, (v) inverse feedforward versus predictive or feedback command generation, (vi) offline identification/initialization and filtering, and (vii) virtual tracking, reference-response accuracy, physical validation and computation. No available source establishes that the present framework removes initialization or model-form error.

### Original-section evidence ledger

Page numbers refer to the actual original PDF, not web line numbers. Short excerpts anchor the reading location and are not substitutes for the original sections. Each attribution in the introduction is based on original body text, not an abstract fallback.

| Ref. and actual version/date | Original sections actually used | Supported proposition and scope | Very short original excerpt |
|---|---|---|---|
| [1] Condori Uribe et al., publisher version of record, published 2023-11-28. Local `writing/ref_papers/P02/original.pdf` and corresponding extraction. | Abstract/overview p. 1, §3.4-3.5 p. 7, §3.7 p. 13, §4.4 p. 18 and §5.4 p. 22. | Two actuators and a coupler enforce translation and rotation. Tracking and global structural-response criteria differ. The benchmark includes plant uncertainty and a physical LQG example. These properties support use of a realistic virtual benchmark, not a physical test of the new compensator. | “two hydraulic actuators”; “global RTHS experiment performance” |
| [2] Fermandois Cornejo, original 2018 University of Illinois PhD dissertation. Source-bank `Fermandois2018_dissertation/original.pdf`. | Title pp. 1-2 and contents p. 7, Ch. 6 §§6.1-6.3.2, printed pp. 143-148 (PDF 150-155), §§6.4.1-6.4.3, printed pp. 152-154 (PDF 159-161), Ch. 7 §§7.1-7.2 printed p. 163 (PDF 170), §7.6.3 printed p. 192 (PDF 199), §7.7 printed p. 193 (PDF 200), §7.8 printed p. 204 (PDF 211). | Identified inverse feedforward plus feedback in Cartesian coordinates. Physical nonlinear-column validation used one nonzero interface coordinate and regulated remaining coordinates at zero. Regulation of those coordinates is preserved as an achieved capability. Severe loading encountered hydraulic capacity limits. | “all the controlled Cartesian coordinates simultaneously”; “commanded a zero signal” |
| [3] Ning et al., publisher version of record, published 2020-10-13. Publisher PDF, 19 pages. | Title/overview p. 1, §2 overview p. 3 and selected §2.3 plant-description passages pp. 4-5, §2.5 p. 6, §§3.1-3.3 pp. 7-9, §4.1 p. 9 and §7 p. 17. | Linear-in-parameter discrete plant model. KF updates coefficients from command/measurement data. Command generation uses desired histories. The study provides virtual single-actuator compensation evidence under uncertainty and noise, not new physical validation. Its estimator-convergence discussion is not adopted as a universal RTHS loop-stability theorem. | “the desired displacements are used”; “discrete model with time-varying coefficients” |
| [4] Tsokanas et al., publisher typeset article inside an ETH repository carrier. Available online 2022-03-14, journal issue 2022-06. PDF 16 pages including carrier. | Carrier p. 1 and article overview p. 1 (PDF 2), §2.1 selected algorithm on article p. 4 (PDF 5), §2.2 selected equations on article p. 6 (PDF 7), §2.3 article pp. 6-7 (PDF 7-8), §§3-3.2 article p. 7 (PDF 8), §5 article pp. 13-14 (PDF 14-15). | Recursive ARX parameter identification updates the MPC model. A separate time-varying KF estimates states. Virtual motorcycle validation includes changing plant parameters, disturbance/noise and uncertain hybrid-model parameters. This is an adaptive alternative already addressing part of the aim. It is not characterized as incapable of MIMO control. | “two separate blocks”; “all of its substructures are simulated numerically” |
| [5] Aguila et al., publisher version of record, published 2024-05-13. Local `writing/ref_papers/P05/original.pdf` and extraction. | Title/overview p. 1, §2.2-2.3 p. 5, §§2.3.3-2.4 pp. 7-9, §3 pp. 11-15, §4 pp. 15-16. | CATS combined with decoupling/PID or LQG/MPC on the virtual maRTHS benchmark. The method includes adapted compensator coefficients and tuned parameters. Several tracking measures improve, while actuator and global-response results differ. No general inability to handle coupling or noise is inferred. | “Conditional Adaptive Time Series”; “not one set of parameters” |
| [6] Quiroz et al., publisher version of record, published 2024-07-08. Local `writing/ref_papers/P06/original.pdf` and extraction. | Title/overview p. 1, §2.3.2 and §3.1 p. 10, §3.1 continuation p. 11, §§3.2-4.1 p. 12, §4.2 p. 13, §§5-5.2 pp. 14-16, §6 p. 17. | Independent per-actuator RLS updates, tapped target/measured histories, offline simulated initialization and low-pass filtering. Nominal and perturbed virtual plants were tested under three earthquakes. Adaptation already handles the coupled benchmark. Decentralized design is not evidence that the evaluated plant is uncoupled. | “applied to each actuator in a decentralized manner”; “only affects the adaptation process” |
| [7] Ou et al., publisher version of record, published 2020-09-10. Local `writing/ref_papers/P10/original.pdf` and extraction. | Title/overview p. 1, §2 pp. 2-3, §§3.1-3.2 pp. 4-6, §4.1 selected result passages p. 9, §4.2 p. 9 and §5 p. 13. | CUKF identifies nonlinear restoring-force model parameters for numerical-substructure updating. Bouc-Wen and bilinear FEM descriptions are compared with physical observations and shake table responses. This supports the structural-model/transfer-plant distinction and model-form qualification. Hard-real-time execution is not established here. | “constrained unscented Kalman filter”; “model selection overruled the parameter updating improvement” |
| Supplied study evidence, not an independent prior reference | `packets/P11/brief.md`, curated facts, permitted post-introduction method excerpt and conclusion excerpt. No target original was opened. | Four EKF/UKF × TF/SS estimation cases share TF command generation. Virtual coupled two-actuator evaluation includes uncertainty, process/measurement noise and three earthquake records. The 0.4-scaled El Centro comparisons use 1000 simulations. Reported EKF-SS filter-removal sensitivity exceeds UKF-SS, and EKF simulation times are shorter. These are tested-scope findings, not laboratory validation or deadline guarantees. | “only the transfer function model is used during the command generation” |

The article numbers and authors were checked against original title pages. Publication dates of the six cited journal articles were also checked through exact-DOI Crossref records. The Tsokanas online date comes from its original article title page. Empty Crossref relation/update fields do not establish the absence of editorial notices. New Scite discovery and editorial rechecks were unavailable due to the known exhausted quota, reset reported 2026-12-01 UTC. No Scite retry was made.

### Sentence repairs

**Opening replacement**

> Real-time hybrid simulation (RTHS) evaluates structural dynamics through coordinated numerical analysis and laboratory testing, as demonstrated by Condori Uribe et al. [1].

With the supplied next sentence:

> Real-time hybrid simulation (RTHS) evaluates structural dynamics through coordinated numerical analysis and laboratory testing, as demonstrated by Condori Uribe et al. [1]. This technique divides the emulated structure into two parts: the numerical substructure, which is simulated by a computer program, and the physical substructure, which is tested in a laboratory.

Relation added: names the technique and states its engineering purpose before explaining the partition. It promises neither perfect accuracy nor automatic stability.

**Middle replacement**

> In coupled loading assemblies, each actuator command can influence multiple measured responses, requiring compensation to account for cross-channel plant dynamics, as represented by Condori Uribe et al. [1].

Relation added: provides the physical reason that adding controlled directions changes the compensation problem. The actuator/plant interaction leads into the neighboring discussion of kinematics and computation.

The supplied neighboring claims are more precise as this complete passage:

> Moving from SISO- to MIMO-RTHS permits multiple interface motions to be prescribed within one simulation. In coupled loading assemblies, each actuator command can influence multiple measured responses, requiring compensation to account for cross-channel plant dynamics, as represented by Condori Uribe et al. [1]. Coordinate transformations and the additional plant parameters increase the demands on model formulation and real-time implementation.

This correction replaces the automatic promise of “more realistic” results and an unspecified “larger solution space” with concrete capabilities and implementation demands. It does not imply that every MIMO plant is coupled to the same extent.

**Closing replacement**

> The four estimation cases are evaluated through virtual multi-axial RTHS with uncertain plant models, measurement and process noise, and earthquake excitation, comparing interface tracking, simulation-time cost and filtering sensitivity.

Relation added: turns implementation flexibility into a concrete evaluation statement. It fits after the supplied framework sentence and before the supplied organization sentence. The evidence is the study brief, so no external author citation is fabricated.

Corrected closing passage when an actual section map is unavailable:

> The proposed framework allows implementation flexibility and performance comparison among different estimation techniques and system formulations. The four estimation cases are evaluated through virtual multi-axial RTHS with uncertain plant models, measurement and process noise, and earthquake excitation, comparing interface tracking, simulation-time cost and filtering sensitivity.

The dangling “The remainder of this paper is organized as follows” is omitted in this standalone passage. No section map was supplied.

### Repaired weak paragraph

Adaptive compensation already supports coupled multi-actuator RTHS. Aguila et al. [5] evaluated conditional adaptive time series compensation with feedback control on the multi-axial benchmark, and Quiroz et al. [6] demonstrated decentralized RLS compensation under uncertain virtual plant conditions. These results motivate examining how alternative estimators and plant representations affect compensation performance. The present study combines EKF and UKF parameter estimators with TF and discrete-time SS estimation formulations within an adaptive inverse-dynamics framework. All four estimation cases retain TF-based command generation. Evaluation uses virtual two-actuator RTHS with plant-model uncertainty, measurement and process noise, and three earthquake inputs, assessing tracking, simulation-time cost and filtering effects. The reported filter-removal cases show substantially greater deterioration for EKF-SS than for UKF-SS, providing a tested basis for distinguishing the estimation formulations.

**Corrections to false or unsupported assertions**

- RTHS does not guarantee exact tracking or stable tests for every structure. The benchmark explicitly treats tracking and structural-response errors as evaluation quantities.
- Fixed-delay, single-actuator restrictions cannot be assigned to all prior adaptive methods. The original bodies of Aguila et al. [5] and Quiroz et al. [6] establish relevant multi-actuator adaptive predecessors. Ning et al. [3] also updates plant coefficients online.
- “First complete solution” has no support. The contribution is a specified estimator/representation comparison in a MIMO inverse-dynamics framework.
- Nonlinear parameter-estimator formulations do not establish nonlinear-specimen laboratory tests. The study evidence is virtual, and the reported estimator performances differ.
- SS parameter estimation does not replace TF command generation. Both estimator representations feed the shared TF-based command mechanism.
- No universal elimination of filtering, calibration, uncertainty or further validation is shown. The reported UKF-SS filter-removal performance is specific to the evaluated cases. Simulation-time comparisons do not prove hardware execution deadlines.

### Material revisions from the preserved initial draft

1. Made the physical precedent explicit: lateral interface excitation and simultaneous tracking of zero-command Cartesian coordinates are both retained. Identified feedforward modeling and online adaptation remain distinct.
2. Identified the Ning evaluation as a virtual single-actuator benchmark without implying that the paper addresses only fixed delay or that its coefficient-estimator analysis proves general closed-loop stability.
3. Clarified the nearest benchmark mechanism: the RoDeAC commands use tapped target histories, parameter updates use measured histories, initialization uses offline simulations, and filtering acts on adaptation.
4. Bound the derivative/noise statement to the TF parameter-estimation formulations considered in this study. A state-space estimator is not described as a separate state-space command law.
5. Replaced a generic formulation-selection ending with the reported difference in filter-removal sensitivity, while retaining virtual evaluation and simulation-time scope. No prior-controller superiority comparison was invented.
6. Kept structural-model updating as an adjacent nonlinear-estimation application and retained model-form dependence, rather than using its physical evidence as validation of transfer-system compensation.
7. Repaired the surrounding middle and closing text where its generality or missing section map would otherwise weaken a correct inserted sentence. All repairs share the introduction's bibliography and name authors beside numbered citations.

### Exact unresolved evidence and access limits

- **Chen et al. (2015), Adaptive model-based tracking control for real-time hybrid simulation, DOI 10.1007/s10518-014-9681-2.** Illinois' official record verified authors, bibliographic identity and 2015 publication. Its abstract was not used for detailed attribution. Undermind reported no downloadable PDF. The Springer content-PDF request returned HTTP 200 with non-PDF content, so body access was not verified. Needed: original adaptation equations, calibration assumptions and evaluation sections to compare this inverse-model alternative directly with the four present cases. No claim that this method lacks a relevant capability is made.
- **Erazo, Di Matteo and Spanos (2024), Parameter Estimation of Stochastic Fractional Dynamic Systems Using Nonlinear Bayesian Filtering System Identification Methods, DOI 10.1061/JENMDT.EMENG-7482.** Exact-DOI Crossref metadata establishes a February 2024 publication. Undermind metadata lookup succeeded but its PDF was unavailable. ASCE DOI/PDF and Palermo repository retrievals failed. Needed: original nonlinear-filter formulations, measured information, numerical/experimental setting and result comparisons to assess a task-relevant nonlinear-parameter-estimation alternative. Its methods and relative performance are not attributed in the manuscript.
- The initial Undermind lookup for Tsokanas et al. did not return a paper, but the exact original was subsequently obtained from ETH. The successful copy has a repository cover followed by the publisher article. The failed first ETH bitstream route is not counted as access.
- The supplied study facts do not specify all estimator initializations, covariance choices, calibration procedures, exact computational hardware/deadlines, or a manuscript section map. These details are not reconstructed. The precise Table 2-4 numerical values and target equations were not available under the blinding contract and are not invented.
- The prose is a supported, bounded reconstruction. Complete original-body comparison with the two unread central/adjacent alternatives remains unresolved. No broader historical novelty or general robustness conclusion should be inferred from the completed prose.
