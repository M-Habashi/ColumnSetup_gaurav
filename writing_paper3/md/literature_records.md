# Paper 3 — Literature records

Collected 2026-11-06 from a GPT-6.1 Sol (xhigh) literature search on the novelty of our lead–notch compensator (`main/saved_results/phase_lead/pl_5k_48.mat`). "Verified" means Sol checked the claim against accessible primary-source text (full text or publisher abstract, as noted). Read the key papers in full before citing them in the manuscript.

## Our design under review

- Live compensator `pl_5k_48`: one first-order lead (zero 2.74 Hz, pole 16.57 Hz, high-frequency gain 6.06, about 46° lead) times one notch biquad at 43.5 Hz (ζ_z 0.124, ζ_p 0.970). Unity DC gain. Maximum total lead about 64° near 59 Hz.
- The notch has unit gain at DC and at infinity. It attenuates about 18 dB at its center (0.124/0.970 ≈ 0.128). It does not lower the asymptotic gain of the lead.
- Designed offline: minimize J4 subject to NCF margin of the numerical substructure loop ≥ 0.40 on the initial plant and ≥ 0.25 along the identified initial-to-damaged path (λ ∈ {0.35, 0.7, 1.0, 1.15}), with the damage template shifted ±10% in frequency.
- Motivation: a single lead tuned on the initial plant became unstable on the identified damaged plant, because one ratio sets both the low-frequency lead and the gain in the band that damage amplifies.

## Notch filtering and gain shaping in RTHS

| Reference | What it does | Relation to Paper 3 |
| --- | --- | --- |
| Kim, M., Lee, C., Chae, Y. (2025). Design of Minimum Phase Digital FIR Notch Filter for Real-Time Hybrid Simulation. *Earthquake Engineering & Structural Dynamics*, 54(14), 3610–3629. [doi:10.1002/eqe.70047](https://doi.org/10.1002/eqe.70047) · [Google Scholar](https://scholar.google.com/scholar?q=%22Design+of+Minimum+Phase+Digital+FIR+Notch+Filter+for+Real-Time+Hybrid+Simulation%22) | Minimum-phase FIR notch to suppress actuator resonance with minimal added delay. Electromagnetic-actuator RTHS and servo-hydraulic validation. Verified from publisher abstract. | **Closest precedent.** Their notch targets a transfer-system resonance. Ours targets the band where specimen degradation amplifies the loop. Topology (cascaded with a reference lead) not confirmed in their paper. |
| Carrion, J. E., Spencer, B. F. (2007). *Model-Based Strategies for Real-Time Hybrid Testing*. NSEL Report NSEL-006, UIUC. [hdl:2142/3629](http://hdl.handle.net/2142/3629) | Filtered inverse compensation: dynamic inversion plus bandwidth limitation. | General gain-shaping precedent. |
| Fermandois, G. A. (2019). Application of model-based compensation methods to real-time hybrid simulation benchmark. *Mechanical Systems and Signal Processing*, 131, 394–416. [doi:10.1016/j.ymssp.2019.05.041](https://doi.org/10.1016/j.ymssp.2019.05.041) | Discusses the inverse-plus-low-pass architecture on the RTHS benchmark. | Gain-shaping precedent. Benchmark comparator. |
| Nakata, N., Krug, E. (2015). Validation of loop shaping force feedback controller for nonlinear effective force testing. *Journal of Vibration and Control*, 21(14), 2773–2786. [doi:10.1177/1077546313517585](https://doi.org/10.1177/1077546313517585) | Loop shaping to compensate control–structure interaction and suppress oil-column resonance, with nonlinear structural response. | Tracking versus resonance trade-off by loop shaping. Different topology. |
| Schellenberg, A., Sarebanha, A., Schoettler, M., Shao, B., Mosqueda, G., Mahin, S. (2016). *Hybrid Simulation of a Seismically Isolated Nuclear Power Plant*. ATLSS & NHERI Lehigh Seminar, slide 24. [PDF](https://openfresco.berkeley.edu/wp-content/uploads/2020/05/Hybrid-Simulation-of-a-Seismically-Isolated-NPP-no-movies.pdf) | Hardware loop contains an ATS delay compensator and notch control. | Delay compensator and notch coexisted in hybrid testing. Seminar slides, notch in a different block location. |

## NCF and robust compensation in RTHS

| Reference | What it does | Relation to Paper 3 |
| --- | --- | --- |
| Gao, X., Castaneda, N., Dyke, S. J. (2013). Real time hybrid simulation: from dynamic system, motion control to experimental error. *Earthquake Engineering & Structural Dynamics*, 42(6), 815–832. [doi:10.1002/eqe.2246](https://doi.org/10.1002/eqe.2246) | H∞ loop-shaping actuator control, experimentally validated. | NCF robustness in RTHS is not new. Purdue precedent. |
| Gao, X. (2012). *Development of a Robust Framework for Real-Time Hybrid Simulation: From Dynamical System, Motion Control to Experimental Error Verification*. PhD dissertation, Purdue University. [PDF](https://engineering.purdue.edu/IISL/Publications/DSc_Dissertations/Xiuyu_Gao.pdf) | Chapter 6 develops normalized left coprime-factor uncertainty and robust-stability margins. | Read Chapter 6 before claiming anything about NCF in RTHS. |
| Ou, G., Ozdagli, A. I., Dyke, S. J., Wu, B. (2015). Robust integrated actuator control: experimental verification and real-time hybrid-simulation implementation. *Earthquake Engineering & Structural Dynamics*, 44(3), 441–460. [doi:10.1002/eqe.2479](https://doi.org/10.1002/eqe.2479) | RIAC: H∞ loop shaping + LQ estimation + feedforward for residual lag. Two different actuator systems. | Actuator tracking robustness, not optimization over a measured damage path. |
| Xie, X., Huang, W., Yang, G., Wang, S., Ning, X. (2025). A Robust Compensation Strategy Combining H∞ Loop Shaping and Polynomial Extrapolation for Multi-Axial Real-Time Hybrid Simulations. *Earthquake Engineering and Resilience*, 4(1), 132–148. [doi:10.1002/eer2.70003](https://doi.org/10.1002/eer2.70003) | Section 3.1 formulates NCF perturbations with a controller norm bound (hard robustness requirement), combined with polynomial delay compensation. 600 virtual robustness trials. Verified from full text. | **Hard coprime-factor constraint plus delay compensation already exists.** Our distinction must be the constrained loop, compensator structure, objective and identified damage family. |
| Chen, P.-C., Chen, P.-C. (2020). Robust stability analysis of real-time hybrid simulation considering system uncertainty and delay compensation. *Smart Structures and Systems*, 25(6), 719–732. [doi:10.12989/sss.2020.25.6.719](https://doi.org/10.12989/sss.2020.25.6.719) | Multiplicative actuator-dynamics uncertainty, frequency-dependent envelope, Nyquist analysis of the RTHS loop with three compensators. | Robustness of the whole hybrid loop with a compensator. |
| Zhou, H., Shao, X., Zhang, B., Tan, P., Wang, T. (2023). Relative stability analysis for robustness design of real-time hybrid simulation. *Soil Dynamics and Earthquake Engineering*, 165, 107681. [doi:10.1016/j.soildyn.2022.107681](https://doi.org/10.1016/j.soildyn.2022.107681) | Complete RTHS model (integration, compensation, loading system, specimen nonlinearity). Critical stiffness gain and critical delay as stability limits. Numerical and physical validation. | Design around the margin of the complete loop is established. |
| Ning, X., Wang, Z., Zhou, H., Wu, B., Ding, Y., Xu, B. (2019). Robust actuator dynamics compensation method for real-time hybrid simulation. *Mechanical Systems and Signal Processing*, 131, 49–70. [doi:10.1016/j.ymssp.2019.05.038](https://doi.org/10.1016/j.ymssp.2019.05.038) | Mixed-sensitivity H∞, adaptive filtering, polynomial extrapolation. | Alternative robust design approach. |
| Chen, Y., Meng, X., Gan, T., Xu, W., Peng, C., Guo, T., Chen, C. (2026). Particle Swarm-Optimized Robust H∞ Control With Frequency Domain Evaluation for Real-Time Hybrid Simulation. *Structural Control and Health Monitoring*, 2026, 8053214. [doi:10.1155/stc/8053214](https://doi.org/10.1155/stc/8053214) | Automated robust-controller optimization with frequency-domain delay/amplitude criteria. Single- and dual-actuator experiments. | Optimized robust control. No NCF constraint across measured damaged plants confirmed. |

## Compensation under specimen degradation

| Reference | What it does | Relation to Paper 3 |
| --- | --- | --- |
| Gálmez, C., Fermandois, G. (2022). Robust adaptive model-based compensator for the real-time hybrid simulation benchmark. *Structural Control and Health Monitoring*, 29(7), e2962. [doi:10.1002/stc.2962](https://doi.org/10.1002/stc.2962) · [Google Scholar](https://scholar.google.com/scholar?q=%22Robust+adaptive+model-based+compensator+for+the+real-time+hybrid+simulation+benchmark%22) | Adaptive gains optimized by stochastic simulation. Section 5.4 evaluates nonlinear experimental-substructure models with strength degradation and combined strength–stiffness degradation. Verified from full text. | **Closest precedent for degradation.** Assumed degradation models on the benchmark, not identified damaged FRFs or NCF constraints. |
| Li, H.-W., Wang, F., Ni, Y.-Q., Wang, Y.-W., Xu, Z.-D. (2022). An Adaptive and Robust Control Strategy for Real-Time Hybrid Simulation. *Sensors*, 22(17), 6569. [doi:10.3390/s22176569](https://doi.org/10.3390/s22176569) | Estimation plus sliding-mode robustness. Virtual case with damage during the simulation. | Damage during RTHS compensation is not new. |
| Maghareh, A., Dyke, S. J., Silva, C. E. (2020). A Self-tuning Robust Control System for nonlinear real-time hybrid simulation. *Earthquake Engineering & Structural Dynamics*, 49(7), 695–715. [doi:10.1002/eqe.3260](https://doi.org/10.1002/eqe.3260) | Robustness and adaptation layers for physical-substructure variation, failure, nonlinearity. Two experiments with highly uncertain specimens. | Purdue precedent for robustness to specimen change. |

## Optimization and probabilistic robustness

| Reference | What it does | Relation to Paper 3 |
| --- | --- | --- |
| Hayati, S., Song, W. (2017). An optimal discrete-time feedforward compensator for real-time hybrid simulation. *Smart Structures and Systems*, 20(4), 483–498. [doi:10.12989/sss.2017.20.4.483](https://doi.org/10.12989/sss.2017.20.4.483) | Optimized discrete feedforward compensator, numerical and experimental validation. | Optimizing a compensator is an incremental ingredient. |
| Najafi, A., Spencer, B. F. (2019). Adaptive model reference control method for real-time hybrid simulation. *Mechanical Systems and Signal Processing*, 132, 183–193. [doi:10.1016/j.ymssp.2019.06.023](https://doi.org/10.1016/j.ymssp.2019.06.023) | Probabilistic actuator and stiffness parameters to assess tracking and robustness. | Monte Carlo robustness precedent. |

## Online stability monitoring and adaptation

| Reference | What it does | Relation to Paper 3 |
| --- | --- | --- |
| Gálmez, C., Fermandois, G. (2020). Online Stability Analysis for Real-Time Hybrid Simulation Testing. *Frontiers in Built Environment*, 6, 134. [doi:10.3389/fbuil.2020.00134](https://doi.org/10.3389/fbuil.2020.00134) | Energy-based online stability-warning indicator. Separates monitoring from tuning compensation. | Online monitoring precedent. |
| Maghareh, A., Fu, Y., Montoya, H., Condori, J., Wang, Z., Dyke, S. J., Montoya, A. (2020). A Reflective Framework for Performance Management (REFORM) of Real-Time Hybrid Simulation. *Frontiers in Built Environment*, 6, 568742. [doi:10.3389/fbuil.2020.568742](https://doi.org/10.3389/fbuil.2020.568742) | Runtime sensitivity indicators, stability thresholds, model updating, self-tuning robust control. | Monitoring plus adaptation is established. |
| Maghareh, A., Dyke, S., Rabieniaharatbar, S., Prakash, A. (2017). Predictive stability indicator: a novel approach to configuring a real-time hybrid simulation. *Earthquake Engineering & Structural Dynamics*, 46(1), 95–116. [doi:10.1002/eqe.2775](https://doi.org/10.1002/eqe.2775) | PSI quantifies partitioning sensitivity to interface delay, independent of transfer-system and controller dynamics. | Not the same quantity as the margin of the compensated loop. |

## Adaptive delay compensators (benchmark comparators)

| Reference | What it does |
| --- | --- |
| Palacio-Betancur, A., Gutierrez Soto, M. (2019). Adaptive tracking control for real-time hybrid simulation of structures subjected to seismic loading. *Mechanical Systems and Signal Processing*, 134, 106345. [doi:10.1016/j.ymssp.2019.106345](https://doi.org/10.1016/j.ymssp.2019.106345) | Conditional Adaptive Time Series (CATS) compensation. |
| Tao, J., Mercan, O. (2022). Adaptive discrete feedforward controller for tracking error compensation of servo-hydraulic actuators in real-time hybrid simulation. *Structural Control and Health Monitoring*, 29(3), e2895. [doi:10.1002/stc.2895](https://doi.org/10.1002/stc.2895) | Adaptive discrete feedforward compensator. |
| Chae, Y., Kazemibidokhti, K., Ricles, J. M. (2013). Adaptive time series compensator for delay compensation of servo-hydraulic actuator systems for real-time hybrid simulation. *Earthquake Engineering & Structural Dynamics*, 42(11), 1697–1715. [doi:10.1002/eqe.2294](https://doi.org/10.1002/eqe.2294) | ATS compensator. |

## Terminology sources

| Reference | Use |
| --- | --- |
| Zhao, J., French, C., Shield, C., Posbergh, T. (2003). Considerations for the development of real-time dynamic testing using servo-hydraulic actuation. *Earthquake Engineering & Structural Dynamics*, 32(11), 1773–1794. [doi:10.1002/eqe.301](https://doi.org/10.1002/eqe.301) | Phase-lead compensation in real-time testing. |
| Chen, C., Ricles, J. M. (2009). Analysis of actuator delay compensation methods for real-time testing. *Engineering Structures*, 31(11), 2643–2655. [doi:10.1016/j.engstruct.2009.06.012](https://doi.org/10.1016/j.engstruct.2009.06.012) | Lists phase lead, extrapolation, derivative feedforward and inverse compensation as delay compensation methods. |

Recommended wording: "actuator-dynamics compensator" as the broad term, "delay compensator" when connecting to RTHS literature, and "lead–notch delay compensator" after first use.

## Robust-control theory

| Reference | Use |
| --- | --- |
| Glover, K., McFarlane, D. (1989). Robust stabilization of normalized coprime factor plant descriptions with H∞-bounded uncertainty. *IEEE Transactions on Automatic Control*, 34(8), 821–830. [doi:10.1109/9.29424](https://doi.org/10.1109/9.29424) | NCF margin foundation. |
| Vinnicombe, G. (1993). Frequency domain uncertainty and the graph topology. *IEEE Transactions on Automatic Control*, 38(9), 1371–1383. [doi:10.1109/9.237648](https://doi.org/10.1109/9.237648) | ν-gap. A plant change with ν-gap below the NCF margin preserves stability. Route to a rigorous claim between sampled damage states. |
| Doyle, J. (1982). Analysis of feedback systems with structured uncertainties. *IEE Proceedings D*, 129(6), 242–250. [doi:10.1049/ip-d.1982.0053](https://doi.org/10.1049/ip-d.1982.0053) | μ framework. |

## Unresolved leads

- Exact notch-plus-lead topology and placement in Kim et al. (2025). Read the full text.
- The "Zhou/Wagg conditional-adaptive" attribution was not confirmed. CATS is Palacio-Betancur and Gutierrez Soto.
- No structural-RTHS μ-synthesis paper was located.
- No earlier paper with an NCF-constrained compensator optimized across an identified initial-to-damaged plant family was located. Absence is not proven.

## Reviewer questions to prepare for (from Sol)

1. What does this achieve beyond existing robust loop shaping?
2. Why does damage destabilize the nominal lead? Show the gain amplification, its overlap with the critical band, and the pole and margin change.
3. Why a notch instead of a smaller lead or a lead plus low-pass filter? Compare under matched optimization and constraints.
4. Is the damage family predictive? Validate on a damage state, record or specimen withheld from the design.
5. What exactly is guaranteed? Separate sampled feasibility, uncertainty-set guarantees and observed experimental stability.

## Author position (2026-11-06)

The notch itself is a contribution because it is designed specifically to prevent instability caused by specimen degradation, not to suppress a transfer-system resonance. Proposed direction: a design procedure combined with Paper 1. The approach of Paper 1 gives the critical frequency, and the compensator is then designed to attenuate it.
