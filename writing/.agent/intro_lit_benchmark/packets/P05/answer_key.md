# P05 grader-only key

[
  {
    "label": "Opening",
    "hidden_sentence": "Benchmark control problems provide a baseline for the research community to test control strategies and numerical methodologies to address the challenges presented.",
    "context_sentences": [
      "Benchmark control problems provide a baseline for the research community to test control strategies and numerical methodologies to address the challenges presented.",
      "In the automotive control engineering community, benchmark control problems often serve as a way to bridge the gap between control theory and control practice."
    ]
  },
  {
    "label": "Middle",
    "hidden_sentence": "These studies at slow speeds often do not consider the inherent rate-dependent effects.",
    "context_sentences": [
      "However, pseudo-dynamic tests do not operate in real-time and therefore cannot provide data on how structures will react in an actual time scale of dynamic events.",
      "These studies at slow speeds often do not consider the inherent rate-dependent effects.",
      "Therefore, it is necessary to evaluate strategies that would account for the ratedependent effects."
    ]
  },
  {
    "label": "Closing",
    "hidden_sentence": "Method one is composed of decoupling, Proportional-Integral-Derivative (PID) controller, and Conditional Adaptive Time Series (CATS) compensation.",
    "context_sentences": [
      "This paper aims to fill the research gap in evaluating control methodologies that are best suitable for addressing the challenges of the maRTHS.",
      "Method one is composed of decoupling, Proportional-Integral-Derivative (PID) controller, and Conditional Adaptive Time Series (CATS) compensation.",
      "Method two consists of an uncoupled Model Predictive Control (MPC) with and without the CATS compensation."
    ]
  }
]

## Complete acquired source introduction

Benchmark control problems provide a baseline for the research community to test control strategies and numerical methodologies to address the challenges presented. In the automotive control engineering community, benchmark control problems often serve as a way to bridge the gap between control theory and control practice. Foundational benchmark problems consist of protecting the built environment with structural control systems and evaluating their effectiveness in reducing damaging effects during extreme events. Spencer Jr et al. (1998) studied the benchmark problem consisting of nonlinear buildings of 3-, 9-, and 20-stories tall equipped with passive, semi-active, and active control devices and evaluating the performance in adapting in real-time during earthquake events. Yang et al. (2004) studied a 76-story highrise building equipped with an active mass damper and subjected to strong wind scenarios. Narasimhan et al. (2006) studied a benchmark problem of an 8-story irregular building equipped with semi-active devices and base isolation systems subjected to earthquake loading. Additional benchmark problems consisted of cable-stayed bridges by Dyke et al. (2003) and highway bridges by Agrawal et al. (2009) equipped with magnetorheological (MR) dampers subjected to seismic events have served the research community in developing strategies for their control. Recently, artificial intelligence and game theory controllers were developed for high-performance mitigation. Their effectiveness in reducing vibrations was evaluated for highrise buildings in Gutierrez Soto and Adeli (2017) and highway bridges in Javadinasab Hormozabad and Gutierrez Soto (2021). While Zambrano et al. (2021) used these benchmark problems to study the vulnerability of structural control systems to cyber attacks. Verification and validation of novel control methods and devices was imperative and this need led to the development of experimental techniques that allowed for flexibility, were cost-effective, and accounted for an accurate representation of the scalability of the proposed systems. One solution that arose is a technique known as hybrid simulation, dynamic substructuring, hardware-in-the-loop, and similar techniques, that combine experimental testing with numerical simulations.

Multiple actuators are needed in hybrid simulation to obtain realistic three-dimensional (3D) behavior of structures. One limitation of prior work in hybrid simulation using multiple actuators is that it is conducted as a pseudo-dynamic test. Pseudo-Dynamic Hybrid Simulation is the process of applying a force slowly to a test specimen to determine how it will react to the forces acting upon it. Recent studies in pseudo-dynamic testing have been used for improving the understanding of buckling-restrained braced frames Mortazavi et al. (2022b); Mojiri et al. (2021) and special concentrically braced frames Mortazavi et al. (2022a).

However, pseudo-dynamic tests do not operate in real-time and therefore cannot provide data on how structures will react in an actual time scale of dynamic events. These studies at slow speeds often do not consider the inherent rate-dependent effects. Therefore, it is necessary to evaluate strategies that would account for the ratedependent effects.

Real-time hybrid simulation (RTHS) is a cyber-physical testing technique that decomposes a large-scale system into numerical and experimental substructures. The experimental substructure, the proof-of-concept specimen in the lab, is selected as the subsystem of unknown performance that is desired to be explored for further studies. Examples of specimens investigated using RTHS are often selected due to the rate dependence of the materials such as rubber bearings by Yuan et al. (2017), structural behavior such as nonlinearities in connections of steel members by Castaneda et al. (2015), rate-dependent damping devices such as MR dampers by Friedman et al. (2015), active inerters by Chen and Chen (2023), or isolation systems such as rolling pendulums in Covarrubias Vargas et al. (2022). To realize the benefits of RTHS, the transfer system that generates the displacement between the numerical and experimental substructures needs to be designed for effective tracking. The tracking capability is given by a controller that satisfies the interface conditions. Therefore, Silva et al. (2020) provided a benchmark control problem consisting of a 3-story frame structure to enable researchers to address challenges in delays caused by a single actuator aiming to create the translation on the floor during seismic events. Fermandois (2019) used model-based compensation to study the accuracy and stability of the actuator using the virtual RTHS benchmark problem. The proposed approach combined feedforward and feedback components. The feedforward allowed for reference tracking while the feedback improved reliability under exogenous noise and a level of uncertainty. Palacio-Betancur and Gutierrez Soto (2023) provides a state-of-the-art review on tracking control techniques used for RTHS in engineering applications, including comparison among techniques proposed for solving the virtual RTHS benchmark control problem.

Multi-axial Real-time Hybrid Simulation (maRTHS) is a type of RTHS that aims to capture the multi-directional dynamic loading acting on a specimen. The interaction between substructures drives the decision on the loading equipment necessary to create the multiactuator loading assemblies and the corresponding dynamic compensation process. The benchmark problem described in the next section is a virtual maRTHS that allows for the evaluation of control systems design and estimation strategies. This paper aims to fill the research gap in evaluating control methodologies that are best suitable for addressing the challenges of the maRTHS. Method one is composed of decoupling, Proportional-Integral-Derivative (PID) controller, and Conditional Adaptive Time Series (CATS) compensation. Method two consists of an uncoupled Model Predictive Control (MPC) with and without the CATS compensation.