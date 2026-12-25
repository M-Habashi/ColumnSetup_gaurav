# Benchmark Conclusions — All 10 Primary Reference Papers

## P01 (writing/ref_papers/P01_Gomaa_online_stability/fulltext.txt)
**Heading:** `7-Conclusion` | **Approx words:** 267

7-Conclusion

This work develops and demonstrates an online stability indicator based on the NCF stability margin that quantifies the robustness of the closed-loop system as the plant changes during testing and enables the adaptation of control techniques in response to those changes. While the indicator may be useful for detecting different types of adaptations, damage in the form of structural degradation is selected as a situation of interest to demonstrate its capabilities. For SISO settings, a closed-form stability boundary associated with specimen degradation is derived for the outer-controller loop and used to perform a sensitivity analysis, showing that more flexible structures are more susceptible to outer-loop instability caused by stiffness loss. A practical procedure is developed herein in which the indicator triggers a controller switch, and stability of the transition is ensured through the identification of a common Lyapunov function. An illustrative example based on a modified version of a benchmark problem confirms that the indicator provides an advance warning of diminishing robustness and potential instability, and that the controller transitions remain smooth, allowing the test to continue safely despite changes in the physical specimen. These results suggest that incorporating the proposed indicator into experimental systems can improve the tracking performance and expand the range of high quality real-time hybrid simulations, enable more complex tests that are prone to changes in the physical substructure, and improve both test reliability and equipment safety by reducing the likelihood of unexpected instability. Experimental validation of the proposed framework is currently in progress, and an expanded discussion of the associated practical issues and observations will be included in a future manuscript.

---

## P02 (writing/ref_papers/P02/original.pdf)
**Heading:** `6 Closing remarks` | **Approx words:** 213

6 Closing remarks
challenging problem. With that goal in mind, a single-story frame
is driven by two actuators, in a manner that reﬂects the fact that it
is part of a more complex structure. The parameters, capabilities,
and limitations of the experimental setup are thoroughly
explained, a reference model is provided, as well as the
necessary control constraints, evaluation criteria, and a sample
controller, which is designed and evaluated as an example
implementation. Participants are invited to tackle this problem
A multi-axial actuator benchmark control problem for
studying
maRTHS
is
developed
for
the
RTHS
research
community.
The
objective
of
developing
this
problem
statement is to provide the research community with a
framework
to
systematically
explore
the
limitations
and
capabilities of a variety of control methods on a realistic and
Frontiers in Built Environment
frontiersin.org
25

Condori Uribe et al.
10.3389/fbuil.2023.1270996
Performance criterion
Criterion
Performance indices
Units
RTHS
vRTHS
Tracking Control
Time delay
J1,1
ms
−13.7
2.0
Normalized tracking error
J2,1
%
23.8
4.8
Max. peak tracking error
J3,1
%
26.9
5.3
Estimation
Time delay
J4,1
ms
1.9
1.9
Normalized estimation error
J5,4
%
8.1
6.7
Max. peak estimation error
J6,4
%
8.2
7.4
TABLE 3 RTHS and vRTHS evaluation indices.
statement with their own approaches to contribute to the
knowledge base in RTHS.

---

## P03 (writing/ref_papers/P03/original.pdf)
**Heading:** `CONCLUSIONS` | **Approx words:** 252

CONCLUSIONS
Despite the potential for using RTHS to conduct cost-eﬀective
experiments at scale, the hazards engineering community has
not been able to fully exploit this realistic testing method. The
lack of systematic procedures and stringent requirements for
the safety, integrity, and coordinated evolution of an RTHS
test (during the experiment) and measures for the accuracy of
experimental results (both during and after the experiment) have
prevented researchers from tackling many problems that are of
great interest to the hazards community. For instance, RTHS
of systems with component damage or failure require advanced
methods that can assess the system and adapt to changing
parameters, necessitating run-time estimation of the new
parameters and the associated uncertainty. In response to this
technical hurdle, REFORM is developed to provide a modular
framework that will enable conducting more challenging
and realistic experiments safely and with high conﬁdence.
REFORM-I (this ﬁrst phase of REFORM development and
numerical validation) serves as a foundation for extending RTHS
application to black-box RTHS experiments: a general physical
substructure with unanticipated dynamical behaviors. Herein we
describe and demonstrate the building blocks and the numerical
validation considered within REFORM-I. These building blocks
(i.e., run-time sensitivity indicator, run-time stability threshold,
run-time state-estimation and model updating technique, multi-
rate coordination, and self-tuning robust control system) which
are grounded in non-linear control and estimation theories,
provide both mechanisms to support adaptation and robustness
and the knowledge to use them eﬀectively for conducting RTHS
experiments. The methods are demonstrated and validated using
a well-known benchmark problem in RTHS.

---

## P04 (writing/ref_papers/P04/original.pdf)
**Heading:** `4. CONCLUSIONS` | **Approx words:** 171

4. CONCLUSIONS
This work presents a framework to use RTHS for assessing the impact of long-term degradation on 
a system’s performance. The framework combines the capability of RTHS to study system-level 
interactions with the ability of AD for examining slow degradation processes. The resulting tests yield 
insight on the performance loss with time that a system may have due to aging or increased operational 
conditions. Moreover, the partitioned nature of the experiment allows us to perform tests on multiple 
specimens, if available. Thus, reliability engineering techniques can be used to better diagnose the future 
performance of the tested system. An application example using rubber seismic isolators was shown. The 
virtual tests reveal a loss in isolation capacity of the specimens at 120 days, which is reflected in a 
transmissibility factor above 1 in the dominant frequencies of the used earthquake. Finally, a statistical 
analysis for a batch of isolators with simulated manufacturing uncertainty is shown. The process of 
generating a fragility curve and other helpful statistics using RTHS results is illustrated.

---

## P05 (writing/ref_papers/P05/original.pdf)
**Heading:** `4 Conclusion` | **Approx words:** 455

4 Conclusion
Evaluating the structural integrity of different critical infrastructure
systems under varying conditions is important to ensure the safety of the
structure during extreme events. Benchmark control problem that allows
for a virtual Multi-axial Real-time Hybrid simulation allows for
simulation
testing
of
large-scale
structures
in
a
simulation
environment that uses experimental and simulation data. However, it
is important to accurately track the difference between the numerical and
experimental substructures created by the transfer system. In this paper,
two different adaptive control approaches were proposed for the tracking
problem in a benchmark example: (1) a Conditional Adaptive Time
Series
proportional-integral-derivative
controller
with
dynamic
decoupling (CATS + PID) and (2) a Conditional Adaptive Time
Series optimal controllers (CATS + LQG and CATS + MPC). The
results
showed
that
the
proposed
methods
improve
different
performance criteria for the benchmark control problem. The
implementation of time delay compensation improved displacement
tracking overall, reaching a time delay of zero or almost zero on one or
both actuators. In addition, the CATS + PID and CATS + MPC
controllers provided robustness to disturbances to mitigate undesired
oscillations. However, the control of actuator one showed to be more
challenging than actuator 2. Despite the identical characteristics of the
actuation system, the coupling of both actuators with the coupling
element and the interaction with the experimental substructure, yield
different dynamics for each actuator. According to the amplitude
response at low frequencies, actuator 1 has lower responses than
actuator 2, which may be the reason for lower performance
regardless of the control implementation.
Future work will focus on improving the proposed control
strategies, robustness studies considering near-ﬁeld and far-ﬁeld
earthquakes, and testing them on other types of benchmark studies.
Speciﬁcally, evaluating whether the proposed control strategies will
apply to other civil structures under different extreme conditions. For
example, RTHS for ﬂoating offshore wind turbines in Sun et al. (2022)
and hydrodynamic RTHS for cascading earthquake-tsunami hazard
scenarios in Neumann et al. (2023). Future RTHS problems could
consider thermomechanical challenges as studied by Montoya et al.
(2023) for extraterrestrial habitats. The effects of varying system
properties
and
control
tuning
parameters
on
the
system
performance will be important for different applications and will be
studied via simulation and physical case studies. Recent methodologies
inspired by machine learning such as deep learning by Canchila et al.
(2024) could have critic-actor feedback strategy to determine the control
parameters for the methodologies presented. Therefore, it will be
important to develop a methodology for identifying the tuning
weights for testing different structures and events. In terms of
estimation methods to consider in future studies, a nonlinear
Bayesian
ﬁltering
system
identiﬁcation
considering
unscented
Kalman ﬁlter, the ensemble Kalman ﬁlter, and the particle ﬁlters as
presented in Erazo et al. (2024).

---

## P06 (writing/ref_papers/P06/original.pdf)
**Heading:** `6 Conclusion` | **Approx words:** 223

6 Conclusion
A robust decentralized adaptive compensator (RoDeAC) was
proposed and examined through the next-generation multi-axial
real-time hybrid simulation (maRTHS) benchmark problem. In
particular, the reference structure corresponds to a three-story,
three-bay planar frame where one central frame is the experimental
substructure and the rest is the numerical substructure. Displacement
and rotation are commanded as target signals at the interface between
substructures. Two almost identical actuators are utilized to impose the
numerical
response;
therefore,
displacement
and
rotation
are
transformed into actuator coordinates to obtain one target signal for
each actuator. Then, a decentralized recursive least squares adaptive
compensator is employed over the multi-actuator loading assembly. In
the virtual implementation, the actuator dynamics are modeled as a
family of frequency response function (FRF) models with random
parameters to consider actual uncertainty properly during experimental
testing. The simulations show excellent tracking results for maRTHS
tests and proper robustness even against the uncertainties in the
modeled control plant for the three considered earthquake ground
motions. It should be noticed that the relatively easy calibration
algorithm required for the RoDeAC enables faster implementation
of a compensation algorithm, even for more complex problems with a
higher number of actuators. Future studies will consider the effect of
sampling time and size on the RLS adaptive compensator, and
experimental validation of this framework will be conducted on a
physical testbed.

---

## P07 (writing/ref_papers/P07/original.pdf)
**Heading:** `5. CONCLUSIONS` | **Approx words:** 284

5. CONCLUSIONS
Energy analysis for real-time hybrid simulation tests is conducted
to establish a stability indicator for online evaluation. The
features of the proposed indicator to detect instability is
demonstrated through numerical simulations with constant
delay, including an actuator model with adaptive compensation
for diﬀerent design scenarios. The stability warning indicator
(SW) allows the detection of unstable behavior before the system
reaches large displacements that can damage the experimental
substructure or laboratory equipment. The proposed indicator
only requires the measured force from the experimental
substructure and information from the numerical substructure.
Hence, it is independent of the compensation method and does
not require a model of the experimental substructure or the
transfer system (i.e., actuation system). This indicator can be
implemented to stop an RTHS test that is rendered unstable
automatically. The test should be stopped if the SW reaches 100%
(i.e., it is unnecessary to stop a test with a SW < 100). So,
this indicator is an excellent complement to any compensation
method. It provides further safety guarantees to the test,
especially for adaptive compensation if there is considerable
uncertainty in the plant or the controller’s adaptation capacity.
It is worth mentioning that the proposed indicator provides
safety for the test, but it does not ensure accuracy compared to
the reference structure’s true response. However, priority should
always be given to conducting a safe experiment. Then, the
reliability of the results could be studied in detail after the test
has ended.
Finally, the eﬀectiveness of the SW indicator is demonstrated
for linear systems. Future work will consider non-linear
systems and the corresponding experimental validation of the
proposed indicator, together with the implementation of existing
compensation techniques in RTHS testing and its synergism.

---

## P08 (writing/ref_papers/P08/original.pdf)
**Heading:** `6. Closure` | **Approx words:** 239

6. Closure
This paper presents a benchmark problem statement focused on RTHS for a
seismically excited structure. Although the problem statement here considers the
design of an effective transfer system tracking controller, the problem statement
and code package provide a framework that could be used to address additional
530
research questions and more complex problems. The code package is available
for download at https://mechs.designsafe-ci.org. A second phase
of this benchmark problem is also envisioned. After this virtual simulation phase,
29

(a) Case 1
(b) Case 2
Figure 16: vRTHS response comparison of the 1st ﬂoor displacement under El Centro
excitation, cases 1 and 2.
Case
J1
J2
J3
J4
J5
J6
J7
J8
J9
(#)
(msec)
(%)
(%)
(%)
(%)
(%)
(%)
(%)
(%)
1
4.6
10.4
11.5
36.1
19.0
32.3
32.4
14.8
14.8
2
4.6
9.8
11.1
33.1
17.1
30.5
30.5
15.3
15.2
3
4.6
9.1
10.2
49.9
36.7
49.8
49.8
35.5
35.6
4
4.6
10.5
11.3
72.6
35.2
68.5
68.7
33.4
33.3
Table 3: Virtual RTHS evaluation criteria for cases 1-4 for El Centro earthquake excitation, using
a PI tracking controller improved with a phase lead compensator.
implementation and assessment of those controllers developed across the research
30

(a) Case 3
(b) Case 4
Figure 17: vRTHS response comparison of the 1st ﬂoor displacement under El Centro
excitation, cases 3 and 4.
community can be explored on the physical setup at the IISL at Purdue University.
535

## P09 (writing/ref_papers/P09/original.pdf)
**Heading:** `Concluding remarks` | **Approx words:** 208

Concluding remarks
713
Multi-actuator hybrid simulation is the process of emulating the dynamical behavior of a struc-
714
tural system through closed-loop simulation of its constituent substructures (i.e., numerical and
715
experimental) via multiple actuators. This methodology serves as a middle ground between
716
pure numerical simulation, which offers rapidness, and full experimental testing, which offers
717
realism and means for validation. In addition, multi-actuator hybrid simulation offers flexibility
718
which addresses a broad range of experimental configurations.
719
This review paper highlights the historical roots, evolution and key enablers of HS and RTHS
720
methods. A greater emphasis has been placed on multi-actuator and multi-axial test setups,
721
as single-actuator HS and RTHS have already been discussed in other review literature. The
722
general framework for the methodology are outlined, starting with the concepts of substructur-
723
ing, compensation, and kinematic transformation, and the fundamental differences between HS
724
and RTHS are highlighted. Capabilities of several experimental facilities around the world are
725
presented and their significance to HS and RTHS are discussed. A thorough review of multi-
726
actuator and multi-axial HS and RTHS are next provided. Finally, several insights are provided
727
on current challenges and future research directions.
728
28

--- PAGE 29 ---

---

## P11 (writing/ref_papers/P11/original.pdf)
**Heading:** `4 Conclusion` | **Approx words:** 413

4 Conclusion
An adaptive compensation framework for MIMO-RTHS is
proposed in this paper. The proposed methodology employs a
control law based on the inverse dynamics of the control plant, with
adaptive parameters updated in real-time. Parameter estimation
utilizes the plant model in TF and discrete-time SS forms, combined
with nonlinear parameter estimators EKF and UKF, leading to four
proposed estimation cases: EKF-TF, UKF-TF, EKF-SS, and UKF-SS.
The proposed compensation has been examined in a maRTHS
benchmark problem, through RTHS simulations incorporating
sensor noise, uncertainties in the plant model, and three earthquake
inputs. The results for the four parameter estimation cases of
the proposed compensation framework showed effective tracking
performance at the NS-PS interface node in both actuator and
frame coordinates, and strong robustness against uncertainties and
noises, with the UKF-SS case exhibiting the best performance
in compensation tracking (see Table 2; Figure 7) and robustness
against uncertainties and noises (see Table 4; Figure 8). From
the implementation of the proposed adaptive compensation, the
following additional observations are listed:
• EKF exhibits a higher computational efficiency than UKF,
which is reflected by the shorter simulation times of EKF-
TF and EFK-SS cases in comparison to UKF-TF and UKF-
SS cases (see Table 3). The higher computational complexity
of the UKF might pose a challenge in meeting real-time
constraints. Therefore, based on the results from Table 3, the
EKF-SS case is an efficient choice when the system does not
exhibit nonlinearities.
• Utilizing the TF model for parameter estimation (cases EKF-TF
and UKF-TF) resulted in a smaller solution space compared to
the SS model, but its implementation was more computationally
expensive because of the calculations of time derivatives, as
indicated by γxm in Equation 12.
• From the results in Section 3.4, it is shown that the UKF-SS
case maintains good tracking performance without the need
of low-pass filtering. Therefore, when RTHS system exhibits
strong nonlinearities where low-pass filtering is not suitable,
the UKF-SS is the preferred choice due to its robust tracking
performance against uncertainties and noises with or without
low-pass filtering.
• The
implementation
of
EKF
was
more
involved
than
UKF,
because
the
high
nonlinearity
in
the
system
formulations (see Section 2.3) makes the derivation of the
Jacobians cumbersome and prone to errors.
The
proposed
adaptive
compensation
framework
shows
significant potential for tracking performance and robustness
in MIMO-RTHS. Future research will focus on strengthening
the efficiency and robustness of this framework by investigating
alternative system formulations and exploring more advanced
parameter estimation methods.

---
