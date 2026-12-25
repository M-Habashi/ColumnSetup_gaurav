# Study contract and outline

The study investigates tracking at a coupled, two-actuator RTHS interface using inverse-dynamics compensation. EKF and UKF estimate parameters in TF or discrete-time SS formulations, while TF-based command generation is common to all cases. Evidence consists of virtual benchmark tests with uncertainty, noise and three earthquakes, including 1000 simulations in the specified 0.4-scaled El Centro comparison. No new laboratory testing or general robustness proof is supplied. Exact parameter settings and complete case definitions remain unavailable in the brief.

1. How does the numerical–physical exchange work and why does tracking matter? Ning et al. [1], Section 2.
2. Why does imposing translation and rotation complicate tracking? Condori Uribe et al. [2], Sections 3.4–3.5 and 4.
3. How have model identification and filtering supported adaptive compensation? Ning et al. [1] and Tsokanas et al. [3] connect estimated plant dynamics to distinct control laws.
4. What adaptive methods already address the coupled benchmark? Aguila et al. [4] and Quiroz et al. [5] establish the comparison and motivate the specific estimator investigation.
5. What does this study compare and how? State the four estimator combinations, common TF command generation and bounded virtual evaluation.
# Refined introduction

Real-time hybrid simulation (RTHS) combines a numerical representation of part of a structure with a physical test of a component that is difficult to represent adequately in a model. At each time step, the numerical substructure supplies a target motion to the transfer system, and the measured restoring force from the physical substructure returns to the numerical calculation. Ning et al. [1] describe this exchange for a structural benchmark and show how the transfer system and specimen dynamics enter the control plant. The interface must follow the target motion at the appropriate time for the two substructures to interact as intended. Delay and amplitude errors alter that interaction and can affect the accuracy and stability of the coupled simulation.

The tracking problem becomes more involved when several motions must be imposed simultaneously. Condori Uribe et al. [2] developed a multi-axial benchmark in which two hydraulic actuators act through a common coupler to impose translation and rotation on a steel frame. The actuators and frame interact through this connection, so a command to one actuator can affect more than one measured response. The benchmark includes an experimentally informed control plant and a virtual implementation with uncertainty, providing a common setting in which to evaluate tracking and structural response. A controller for this setting must address both the dynamics of the transfer system and the interaction between its channels.

Adaptive compensation offers one way to address changes in the control plant during a test. Ning et al. [1] represented a single-actuator plant with a discrete-time model, used a Kalman filter to estimate its coefficients from command and response data, and constructed a delay compensator from the resulting model. Their virtual benchmark evaluation shows how online parameter estimation can be incorporated into compensation under the cases examined. A different model-based strategy was presented by Tsokanas et al. [3], who combined online identification of an autoregressive model with a time-varying Kalman filter and model predictive control. Their virtual single-input case examined plant variations, disturbances and measurement noise. These studies establish useful precedents for adaptation and filtering, while their evaluated plants do not resolve the choice of estimator formulation for the coupled two-actuator benchmark.

Multi-axial adaptive compensation has already been studied directly. Aguila et al. [4] combined conditional adaptive time series compensation with either a model-based inverse decoupler and feedback controllers or a coupled model predictive controller. Their virtual benchmark comparisons showed that changes in tracking performance varied with the actuator and performance criterion. Quiroz et al. [5] applied a decentralized adaptive compensator to the same benchmark, initializing its parameters offline and updating each actuator's compensator using recursive least squares. In their virtual cases, they evaluated a nominal plant and 100 perturbed plants under several earthquake inputs, finding improved tracking relative to the benchmark controller for the reported criteria. These approaches demonstrate that adaptive and coupled control need not be introduced anew. They also motivate studying how alternative parameter-estimation representations and nonlinear filters behave within an inverse-dynamics compensation framework.

This study investigates adaptive inverse-dynamics compensation for the multiple-input multiple-output control plant of the multi-axial benchmark. Four estimation cases combine an extended Kalman filter (EKF) or unscented Kalman filter (UKF) with either a TF or a discrete-time SS parameter-estimation formulation. The distinction between estimation and command generation is important: the TF representation generates commands in all four cases, including those that estimate parameters with the SS formulation. The comparison therefore concerns the information and numerical behavior of the estimation schemes within a common command-generation framework, rather than four independent control laws.

The framework is evaluated through virtual multi-axial RTHS with plant-model uncertainty, measurement and process noise, and three earthquake inputs. Actuator and structural-interface tracking are examined together with simulation-time costs and the effect of low-pass filtering. The 0.4-scaled El Centro comparisons include 1000 simulations. In the reported cases, removing the filter degrades EKF-SS tracking much more than UKF-SS tracking, while TF estimation entails signal derivatives that can amplify noise. These comparisons characterize performance under the investigated virtual conditions and help clarify the tradeoffs among estimation formulation, filtering and computational cost.

# References

[1] Ning, X., Wang, Z., and Wu, B. (2020). Kalman Filter-Based Adaptive Delay Compensation for Benchmark Problem in Real-Time Hybrid Simulation. Applied Sciences 10, 7101. https://doi.org/10.3390/app10207101

[2] Condori Uribe, J. W., et al. (2023). Experimental benchmark control problem for multi-axial real-time hybrid simulation. Frontiers in Built Environment 9, 1270996. https://doi.org/10.3389/fbuil.2023.1270996

[3] Tsokanas, N., Pastorino, R., and Stojadinović, B. (2022). Adaptive model predictive control for actuation dynamics compensation in real-time hybrid simulation. Mechanism and Machine Theory 172, 104817. https://doi.org/10.1016/j.mechmachtheory.2022.104817

[4] Aguila, A. J., et al. (2024). Conditional adaptive time series compensation and control design for multi-axial real-time hybrid simulation. Frontiers in Built Environment 10, 1384235. https://doi.org/10.3389/fbuil.2024.1384235

[5] Quiroz, M., Gálmez, C., and Fermandois, G. A. (2024). Robust decentralized adaptive compensation for the multi-axial real-time hybrid simulation benchmark. Frontiers in Built Environment 10, 1394952. https://doi.org/10.3389/fbuil.2024.1394952

# Evidence ledger

| Proposition | Original version and location | Brief evidence anchor and scope |
|---|---|---|
| Numerical and physical exchange and delay | Ning et al. [1], 2020 publisher article, Section 2, pp. 3–4 | Computed displacement is imposed and measured interface force feeds back. |
| Coupled benchmark and plant | Condori Uribe et al. [2], 2023 publisher article, Sections 3.4–3.5 and 4, pp. 6–12 | Two actuators and coupler impose translation and rotation, with plant uncertainty in the virtual model. |
| Kalman-estimated plant and compensation | Ning et al. [1], Sections 3.1–3.3 and 5 | Discrete control-plant coefficients are estimated and used to construct compensation. Evaluation is numerical. |
| MPC, identification and filtering | Tsokanas et al. [3], publisher article with ETH cover, Sections 2.1–2.3 and 3–4 | ARX identification updates the prediction model, with a linear time-varying Kalman filter. The 200 runs are virtual and SISO. |
| Multi-axial CATS approaches and results | Aguila et al. [4], publisher article, Sections 2.3–2.4 and 3 | Inverted decoupler and PID or coupled MPC are combined with CATS. Reported criteria differ across actuators and configurations. |
| Decentralized adaptive method | Quiroz et al. [5], publisher article, Sections 3–5, especially pp. 10–15 | Separate RLS-based compensators are initialized offline and assessed with nominal and 100 perturbed plant models. |
| Four cases and test scope | P11 brief and supplied post-introduction method and conclusion excerpts | TF command generation is common to all cases. Filtering and simulation-time comparisons are limited to reported virtual tests. |

# Repairs

## Opening

**Replacement:** Real-time hybrid simulation combines computation and laboratory testing to investigate the dynamic response of an emulated structure.

**Relation:** Introduces the technique and establishes the whole that the following sentence partitions. Ning et al. [1], Section 2, supports the description.

## Middle

**Corrected local passage:** The transition from single-input single-output to multiple-input multiple-output RTHS permits multiple interface motions to be imposed, but it adds control challenges. In the benchmark developed by Condori Uribe et al. [2], a common coupler links two actuators to the frame, so their motions interact. Multi-axial control must account for those interactions and the kinematics that relate actuator motion to interface translation and rotation.

**Relation:** The new middle sentence gives the physical mechanism connecting the transition to the control challenge. The surrounding text is narrowed because a larger solution space and increased computational demand are not established for every MIMO implementation, and the semicolon is removed.

## Closing

**Corrected local passage:** The proposed framework allows comparison among estimation techniques and plant representations within a common command-generation approach. The virtual benchmark evaluation examines tracking, filtering and simulation-time costs under the specified uncertainty, noise and earthquake inputs.

**Relation:** The added sentence moves from methodological flexibility to the actual evaluation. The unsupported section-map sentence is omitted because no organization was supplied.

## Repaired weak paragraph

Tracking errors in RTHS can affect the interaction between physical and numerical substructures. Ning et al. [1] estimated a discrete plant model online for adaptive delay compensation in a single-actuator benchmark. For the coupled multi-actuator benchmark, Aguila et al. [4] investigated conditional adaptive compensation with decoupled feedback or coupled model predictive control, while Quiroz et al. [5] used independently adapted actuator compensators initialized offline. These studies motivate examination of another adaptive inverse-dynamics formulation under coupled plant uncertainty and noise. The present study compares EKF and UKF parameter estimation using TF and discrete-time SS formulations in virtual multi-axial RTHS. The TF model generates commands in every case, and filtering effects and simulation-time costs are examined within the reported scenarios.

**Corrections:** The original's universal accuracy and stability guarantee, fixed-delay-only and single-actuator-only history, first-solution claim, equal robustness claim, and full-scale nonlinear physical testing claim are unsupported or contradicted by the supplied evidence. The SS estimation cases still use a TF model for commands. The supplied filtering comparison does not establish that filtering or calibration is never needed. Uncertainty is explicitly included, and the evidence is virtual.

# Material revisions

The review distinguishes numerical and physical evidence and clarifies that the earlier Kalman benchmark was virtual. The gap is a bounded comparison of estimator representations and nonlinear filters, with existing adaptive multi-actuator studies credited. The repaired passages remove unsupported universal and priority statements, retain the shared TF command law, and remove an unverified paper map.

# Unresolved evidence

New Scite discovery and editorial checks were unavailable under the stated exhausted quota. The local sources and targeted discovery establish selected close comparisons, not an exhaustive landscape. No independent original-body check of other potentially close adaptive MIMO inverse-dynamics methods was completed. The supplied study facts do not specify full estimator tuning, all model parameters, or physical testing. No hardware execution deadline follows from simulation-time measurements. The source bank's extracted text was used for original sections, with no additional PDF visual inspection where equations were not needed for the claims.

Prose completion: complete for the supplied, bounded study contract. Central evidence coverage: selected close methods are supported by their original sections, but the wider adaptive MIMO inverse-dynamics landscape remains unresolved.
