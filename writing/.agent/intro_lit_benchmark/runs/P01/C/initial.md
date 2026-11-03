# Initial draft — P01 / C

Study: An Online Stability Indicator for Real-Time Hybrid Simulation Emphasizing Physical Substructure Degradation

Historical cutoff: 2026-10-07. Instruction set: instructions_v0_baseline.md.

## Concrete paragraph outline

1. Establish the RTHS interface problem and the need for trustworthy tests when the specimen changes; use Silva et al. [1] to ground the experimental/numerical coupling.
2. Define the transfer-system/specimen plant and outer tracking loop. Explain how stiffness loss can change the response to a control action, distinguishing this mechanism from an assumed pure delay.
3. Review two ways of maintaining tracking under uncertainty: robust MPC by Tsokanas et al. [2] and discrete-model adaptive compensation by Ning et al. [3]. State their virtual evidence and separate tracking assessment from the present robustness question.
4. Acknowledge the closer precedent of REFORM-I by Maghareh et al. [4], including parameter updating, run-time indicators, and simulated damage. Avoid claiming that online monitoring of degradation is absent.
5. Describe the energy warning indicator by Gálmez and Fermandois [5], its advance warning, and its demonstrated scope. Explain what is different about monitoring the internal controller loop.
6. Formulate the bounded research need: an updated plant-based margin for the specified outer loop, connected to a stable intervention under stiffness loss.
7. State the NCF procedure, SISO analysis, Lyapunov-supported controller switch, and vRTHS demonstration, keeping physical validation prospective.

## Initial complete introduction

Real-time hybrid simulation (RTHS) combines a physical specimen with a numerical representation of the remaining structure to evaluate their coupled dynamic response. A transfer system imposes the interface motion, while measured restoring forces enter the numerical calculation. Silva et al. [1] provide a benchmark framework for studying this coupling under realistic control constraints. The value of such a test depends on maintaining the intended interaction throughout loading. When the specimen degrades, that requirement becomes particularly demanding: the component whose changing behavior is being investigated also participates in the dynamics that the controller must regulate. Reliable execution therefore calls for attention to how much stability robustness remains as the test evolves.

In the framework considered here, the transfer system and the physical specimen together constitute the plant of an outer feedback controller. Specimen stiffness loss changes this plant and can amplify its response to the same control action. A controller selected for the initial specimen may consequently approach an internal stability boundary during degradation. This question concerns the controller–plant interconnection; it must be distinguished from evaluating the complete hybrid simulation through a prescribed interface delay. The benchmark model of Silva et al. [1] retains specimen properties within the transfer-system dynamics, providing a basis for examining such plant changes without representing every transfer-system effect as a pure time delay.

Tracking-control research offers several responses to uncertainty. Tsokanas et al. [2] combine robust model predictive control, polynomial extrapolation, and a Kalman filter, assessing the resulting controller in two virtual RTHS case studies with parameter variations. Ning et al. [3] instead estimate a discrete plant model online with a Kalman filter and use it for adaptive delay compensation; their benchmark evaluation is also numerical. These approaches illustrate different ways to reduce interface errors as plant behavior is uncertain or estimated during operation. For the present study, the additional question is how to quantify the robustness remaining in a specified outer feedback loop as physical stiffness progressively decreases.

Online assessment of changing specimens has also been addressed directly. Maghareh et al. [4] develop REFORM-I, combining model updating, self-tuning robust control, and run-time indicators. Their framework estimates specimen parameters and evaluates sensitivity through critical delay, together with a controller-related stability threshold. Its numerical demonstration includes stiffness loss. Thus, neither monitoring during a test nor accommodating specimen changes is, by itself, the unmet need. The present focus is the robustness of the particular outer controller–plant loop under degradation.

A closely related warning method was proposed by Gálmez and Fermandois [5]. Their energy-based indicator compares feedback work with numerical dissipation and gives warning before large displacements in virtual simulations. It does not require a specimen or transfer-system model. The authors demonstrate linear cases and identify nonlinear and experimental validation as future work. This provides an important precedent for online warning, with a different basis from an updated plant-based controller margin.

These precedents motivate a more specific objective: connect stiffness estimates to a quantitative robustness measure for the outer loop and use that measure to support intervention. A warning alone does not specify how a different controller should be introduced while maintaining stable operation. Conversely, replacing a controller because tracking has worsened does not directly describe the stability robustness of the current controller–plant combination. Here, the normalized coprime factor (NCF) stability margin is evaluated from a parametric plant updated using stiffness information estimated from measured force and displacement. Its intended role is to reveal diminishing robustness associated with the evolving specimen, within the adopted model and loop definition.

This study first analyzes the effect of parameterized degradation and develops a procedure for determining a critical damage level. For single-input-single-output settings, it derives a closed-form degradation-related stability boundary and simplifies evaluation of the NCF margin for online use. A sensitivity analysis examines how structural flexibility affects susceptibility to outer-loop instability. The indicator then triggers a transition from a high-performance controller to a high-robustness controller, with a common Lyapunov function used to establish stability of the transition. A modified benchmark is used for virtual RTHS under progressive degradation, demonstrating advance warning and a smooth controller transition that maintains stable operation and response accuracy in the simulated cases. These results establish a numerical demonstration of the proposed monitoring and intervention procedure; physical experimental validation remains future work.

## References

[1] Silva, C. E., Gomez, D., Maghareh, A., Dyke, S. J., and Spencer, B. F., Jr. (2020). Benchmark control problem for real-time hybrid simulation. Mechanical Systems and Signal Processing, 135, 106381. https://doi.org/10.1016/j.ymssp.2019.106381. Original text checked in the authors' archived preprint dated 6 February 2019, distributed with their V23 code archive.

[2] Tsokanas, N., Wagg, D., and Stojadinović, B. (2020). Robust Model Predictive Control for Dynamics Compensation in Real-Time Hybrid Simulation. Frontiers in Built Environment, 6, 127. https://doi.org/10.3389/fbuil.2020.00127.

[3] Ning, X., Wang, Z., and Wu, B. (2020). Kalman Filter-Based Adaptive Delay Compensation for Benchmark Problem in Real-Time Hybrid Simulation. Applied Sciences, 10(20), 7101. https://doi.org/10.3390/app10207101.

[4] Maghareh, A., Fu, Y., Montoya, H., Condori, J., Wang, Z., Dyke, S. J., and Montoya, A. (2020). A Reflective Framework for Performance Management (REFORM) of Real-Time Hybrid Simulation. Frontiers in Built Environment, 6, 568742. https://doi.org/10.3389/fbuil.2020.568742.

[5] Gálmez, C., and Fermandois, G. A. (2020). Online Stability Analysis for Real-Time Hybrid Simulation Testing. Frontiers in Built Environment, 6, 134. https://doi.org/10.3389/fbuil.2020.00134.

## Initial-stage source boundary

The study's methods and results above are author-provided specifications from brief.md, not independently reproduced findings. Original body text was read for all five cited sources; [1] was read as the authors' public preprint. Claims about [2]–[5] use their own methods/results/conclusions, rather than another paper's introduction. Full-text access failed for the supplied Maghareh et al. (2018) and Gao and You (2019) leads, so they are not used to establish findings or limitations. No repairs packet has been opened at this stage. Full access details will be recorded in the final audit and run notes.
