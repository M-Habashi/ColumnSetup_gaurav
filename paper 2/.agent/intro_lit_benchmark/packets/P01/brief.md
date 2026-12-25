# P01 blind study brief

Title: An Online Stability Indicator for Real-Time Hybrid Simulation Emphasizing Physical Substructure Degradation

Historical literature cutoff: 2026-10-07. This is an author-provided submitted manuscript, with no asserted DOI or publication year.

Study facts supplied by the author: The transfer system and specimen form a plant in an outer feedback controller loop. Specimen stiffness degradation changes this plant and can amplify the response for the same control action. The study examines internal stability and robustness of that outer controller loop rather than treating every transfer-system effect as a pure time delay. The NCF stability margin is evaluated from an updated parametric plant, using stiffness information estimated from force and displacement. A Lyapunov-based transition switches between a high-performance and a high-robustness controller. Evidence comes from virtual RTHS on a modified benchmark, not physical experiments. Do not transfer the model-free estimator or continuous adaptive factor from Paper 2 into this study.

## Author-provided abstract

Real-time hybrid simulation (RTHS) has become increasingly important as an experimental tool for evaluating system-level structural response under realistic loading while averting the cost and impracticality of full-scale testing. Recent advances in real-time processing, high-quality sensing, and servo-hydraulic control techniques have accelerated RTHS adoption and enabled more complex experiments. However, a key barrier to reliable RTHS execution remains the potential loss of stability as the physical substructure evolves during testing, particularly under stiffness degradation. This paper addresses this challenge by first formulating a typical RTHS framework and transfer-system dynamics, then analyzing stability under a parameterized degradation of the physical substructure and presenting a computational procedure for determining the critical damage level. Building on this analysis, an online stability indicator based on the normalized coprime factor (NCF) margin is presented and simplified for efficient evaluation in single-input-single-output (SISO) settings. A controller-switching strategy is also demonstrated to support practical intervention during an experiment by transitioning from a high-performance controller to a high-robustness controller as stability margins diminish. The switching boundary is formulated using Lyapunov stability criteria to ensure closed-loop stability during the transition. The approach is demonstrated on a modified version of a well-established benchmark problem. Using virtual real-time hybrid simulation (vRTHS), the proposed indicator is shown to provide a timely warning of diminishing robustness, enabling a smooth controller transition that successfully maintains stable operation and response accuracy under progressive degradation.

## Author-provided closing body

This work develops and demonstrates an online stability indicator based on the NCF stability margin that quantifies the robustness of the closed-loop system as the plant changes during testing and enables the adaptation of control techniques in response to those changes. While the indicator may be useful for detecting different types of adaptations, damage in the form of structural degradation is selected as a situation of interest to demonstrate its capabilities. For SISO settings, a closed-form stability boundary associated with specimen degradation is derived for the outer-controller loop and used to perform a sensitivity analysis, showing that more flexible structures are more susceptible to outer-loop instability caused by stiffness loss. A practical procedure is developed herein in which the indicator triggers a controller switch, and stability of the transition is ensured through the identification of a common Lyapunov function. An illustrative example based on a modified version of a benchmark problem confirms that the indicator provides an advance warning of diminishing robustness and potential instability, and that the controller transitions remain smooth, allowing the test to continue safely despite changes in the physical specimen. These results suggest that incorporating the proposed indicator into experimental systems can improve the tracking performance and expand the range of high quality real-time hybrid simulations, enable more complex tests that are prone to changes in the physical substructure, and improve both test reliability and equipment safety by reducing the likelihood of unexpected instability. Experimental validation of the proposed framework is currently in progress, and an expanded discussion of the associated practical issues and observations will be included in a future manuscript.



Data Availability Statement

The simulation data that support the findings of this study are available from the corresponding author upon request.



Conflicts of Interest

The authors declare no conflicts of interest.



Funding

This work was supported by the U.S. National Science Foundation (NSF), Cyber-Physical Systems (CPS) program (Award No. CNS-2229136). 

## Discovery leads, not verified evidence

- Galmez and Fermandois (2020), Online Stability Analysis for Real-Time Hybrid Simulation Testing, 10.3389/fbuil.2020.00134
- Gao and You (2019), Dynamical stability analysis of MDOF real-time hybrid system, 10.1016/j.ymssp.2019.106261
- Maghareh, Silva and Dyke (2018), Parametric model of servo-hydraulic actuator coupled with a nonlinear system: Experimental validation, 10.1016/j.ymssp.2017.11.009
- Silva et al. (2020), Benchmark control problem for real-time hybrid simulation, 10.1016/j.ymssp.2019.106381

Use full original source verification before making claims about these leads. Do not use this target manuscript as an external citation.
