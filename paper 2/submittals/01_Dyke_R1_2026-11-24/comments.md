# 01_Dyke_R1_2026-11-24: margin comments

Text shown with tracked changes accepted. <mark>Highlighted</mark> = commented span.


---

## #1 (done) · Abstract

**Comment:** Is the framework limited in some way, for instance, SDOF?

**Action:** Abstract: added "for single-degree-of-freedom (SDOF) HS" after "framework is proposed"; to stay at 300 words, "through a mechanism that is equivalent to amplifying" -> "by effectively amplifying" (Astra trim). Not applied to Word yet.

**Paragraph before:**

> Mohamed Gomaa,, Gaurav Chobe2, Julian D. Calonge2, Edwin D. Patino2, Motahareh Mirfarah2, Johnny W. Condori Uribe2, Juan Nicolas Villamizar2, Shirley Dyke, Akanshu Sharma

**Commented paragraph:**

> Experimental testing is essential to develop reliable structural systems, yet full-scale tests often exceed the capabilities of laboratory facilities. Hybrid simulation (HS) addresses this limitation by testing the components that are difficult to model and computing the rest. In HS, a transfer system imposes the computed displacements on the physical specimen, thereby incorporating the specimen dynamics into the control loop. HS often considers testing to examine damage or failure. Previous studies show that stiffness loss can reduce the stability margin through a mechanism that is equivalent to amplifying the controller open-loop gain. Specimen degradation therefore makes HS susceptible to instability, a safety hazard for personnel and equipment. Because this mechanism has not been verified experimentally, this study first aims to confirm it on a physical specimen. The second aim is to establish a framework that monitors stability online and updates an adaptive PID controller to complete the test safely while maintaining good tracking performance. For the first aim, a plant that includes a steel column anchored to a concrete foundation is identified before and after anchorage damage is introduced. The tests show that a 25% stiffness loss amplifies the loop gain by a factor of about 2.4. This amplification lowers the normalized coprime factor (NCF) margin from 0.59 to 0.34, below the recommended guideline. For the second aim, an NCF <mark>online stability indicator (NCF-OSI) framework </mark>is proposed to estimate the margin from the reference and measured actuator displacements. This estimate updates the adaptive controller to ensure the margin remains near the predefined target. In a physical HS test with the fixed outer controller, a growing actuator oscillation appears as the specimen degrades, necessitating test termination. In contrast, the proposed adaptive outer controller allows the test to be completed safely for the entire earthquake record as the specimen loses and regains stiffness.

**Paragraph after:**

> Keywords: hybrid simulation; online stability indicator; normalized coprime factor; adaptive control; structural degradation


---

## #2 (done) · Abstract

**Comment:** Regains stiffness, this is going to cause some confusion. Clarify.

**Action:** Abstract: deleted "HS often considers testing to examine damage or failure."; last sentence "specimen loses and regains stiffness" -> "specimen's tangent stiffness decreases at large displacements and recovers near its initial position" (Gemini wording). Abstract now 299 words. Not applied to Word yet.

**Paragraph before:**

> Mohamed Gomaa,, Gaurav Chobe2, Julian D. Calonge2, Edwin D. Patino2, Motahareh Mirfarah2, Johnny W. Condori Uribe2, Juan Nicolas Villamizar2, Shirley Dyke, Akanshu Sharma

**Commented paragraph:**

> Experimental testing is essential to develop reliable structural systems, yet full-scale tests often exceed the capabilities of laboratory facilities. Hybrid simulation (HS) addresses this limitation by testing the components that are difficult to model and computing the rest. In HS, a transfer system imposes the computed displacements on the physical specimen, thereby incorporating the specimen dynamics into the control loop. HS often considers testing to examine damage or failure. Previous studies show that stiffness loss can reduce the stability margin through a mechanism that is equivalent to amplifying the controller open-loop gain. Specimen degradation therefore makes HS susceptible to instability, a safety hazard for personnel and equipment. Because this mechanism has not been verified experimentally, this study first aims to confirm it on a physical specimen. The second aim is to establish a framework that monitors stability online and updates an adaptive PID controller to complete the test safely while maintaining good tracking performance. For the first aim, a plant that includes a steel column anchored to a concrete foundation is identified before and after anchorage damage is introduced. The tests show that a 25% stiffness loss amplifies the loop gain by a factor of about 2.4. This amplification lowers the normalized coprime factor (NCF) margin from 0.59 to 0.34, below the recommended guideline. For the second aim, an NCF online stability indicator (NCF-OSI) framework is proposed to estimate the margin from the reference and measured actuator displacements. This estimate updates the adaptive controller to ensure the margin remains near the predefined target. In a physical HS test with the fixed outer controller, a growing actuator oscillation appears as the specimen degrades, necessitating test termination. In contrast, the proposed adaptive outer controller allows the test to be completed safely for the entire earthquake record as the specimen loses and <mark>regains </mark>stiffness.

**Paragraph after:**

> Keywords: hybrid simulation; online stability indicator; normalized coprime factor; adaptive control; structural degradation


---

## #3 (done) · 1. Introduction

**Comment:** Flip this sentence around... experiments are necessary...

**Action:** Intro P1: first sentence flipped to "Experiments are necessary to evaluate inelastic seismic response when simplified models cannot reliably predict it [1]." (Astra). Not applied to Word yet.

**Paragraph before:**

> Keywords: hybrid simulation; online stability indicator; normalized coprime factor; adaptive control; structural degradation

**Commented paragraph:**

> <mark>Simplified models reduce confidence in predictions of inelastic seismic response, so experiments remain the most reliable means to evaluate it</mark> [1]. While shake tables are often used for these experiments impose limits on the size, weight and strength of the tested structure. Such tests are therefore often run at significantly reduced scales. Hybrid simulation addresses this limitation by calculating the dynamic response numerically while actuators, instead of a shake table, load the tested structure. This approach was explored as early as 1969, when Hakuno et al. [2] used an analog computer to calculate the dynamic response of a cantilever beam, using the restoring force measured from the beam for the calculations instead of an assumed hysteresis law. Takanashi et al. [3] then coupled a digital computer on-line to hydraulic actuators in 19XX. At each time step, the actuators imposed the computed displacement, and the measured response returned to the calculation of the next step.

**Paragraph after:**

> To reduce the size of the physical test, Dermitzakis and Mahin [4] developed substructuring for on-line tests. Only the part of the structure with less reliable models, such as a shear wall, is then tested. This tested part is the specimen, which forms the physical substructure, while the rest of the structure is computed as the numerical substructure. The loading rate, however, remained a limitation. Shing and Mahin [5] observed that these initial on-line tests load the specimen much more slowly than an earthquake does, so they may disregard strain-rate effects. To load the specimen at the actual rate, Nakashima et al. [6] developed a real-time form of these tests with a dynamic actuator and digital servo-mechanism. This form is now called real-time hybrid simulation. Yet Horiuchi et al. [7] showed that, in such real-time tests, a delay in the actuator response acts as negative damping in the system. The dynamics of the actuator that imposes the computed displacement must therefore be accounted for in the model of the plant.


---

## #4 (done) · 1. Introduction

**Comment:** Do you mean seismic?

**Action:** Resolved with #3/#5: "these experiments" removed; sentence now says "large-scale seismic testing" (Astra). Not applied to Word yet.

**Paragraph before:**

> Keywords: hybrid simulation; online stability indicator; normalized coprime factor; adaptive control; structural degradation

**Commented paragraph:**

> Simplified models reduce confidence in predictions of inelastic seismic response, so experiments remain the most reliable means to evaluate it [1]. While shake tables are often used for <mark>these experiments </mark>impose limits on the size, weight and strength of the tested structure. Such tests are therefore often run at significantly reduced scales. Hybrid simulation addresses this limitation by calculating the dynamic response numerically while actuators, instead of a shake table, load the tested structure. This approach was explored as early as 1969, when Hakuno et al. [2] used an analog computer to calculate the dynamic response of a cantilever beam, using the restoring force measured from the beam for the calculations instead of an assumed hysteresis law. Takanashi et al. [3] then coupled a digital computer on-line to hydraulic actuators in 19XX. At each time step, the actuators imposed the computed displacement, and the measured response returned to the calculation of the next step.

**Paragraph after:**

> To reduce the size of the physical test, Dermitzakis and Mahin [4] developed substructuring for on-line tests. Only the part of the structure with less reliable models, such as a shear wall, is then tested. This tested part is the specimen, which forms the physical substructure, while the rest of the structure is computed as the numerical substructure. The loading rate, however, remained a limitation. Shing and Mahin [5] observed that these initial on-line tests load the specimen much more slowly than an earthquake does, so they may disregard strain-rate effects. To load the specimen at the actual rate, Nakashima et al. [6] developed a real-time form of these tests with a dynamic actuator and digital servo-mechanism. This form is now called real-time hybrid simulation. Yet Horiuchi et al. [7] showed that, in such real-time tests, a delay in the actuator response acts as negative damping in the system. The dynamics of the actuator that imposes the computed displacement must therefore be accounted for in the model of the plant.


---

## #5 (done) · 1. Introduction

**Comment:** Avoid this start and just start with the advantages of HS with a citation. It seems repetitive from so many past papers.

**Action:** Intro P1: both shake-table sentences + "addresses this limitation" sentence replaced by "Hybrid simulation allows large-scale seismic testing by calculating the dynamic response numerically while actuators load the tested structure [1]."; also 19XX -> 1975 (Astra). Check [1] supports "large-scale". Not applied to Word yet.

**Paragraph before:**

> Keywords: hybrid simulation; online stability indicator; normalized coprime factor; adaptive control; structural degradation

**Commented paragraph:**

> Simplified models reduce confidence in predictions of inelastic seismic response, so experiments remain the most reliable means to evaluate it [1]. <mark>While shake tables are often used for these experiments </mark><mark>impose limits on the size, weight and strength of the tested structure. Such tests are therefore often run at significantly reduced scales. </mark>Hybrid simulation addresses this limitation by calculating the dynamic response numerically while actuators, instead of a shake table, load the tested structure. This approach was explored as early as 1969, when Hakuno et al. [2] used an analog computer to calculate the dynamic response of a cantilever beam, using the restoring force measured from the beam for the calculations instead of an assumed hysteresis law. Takanashi et al. [3] then coupled a digital computer on-line to hydraulic actuators in 19XX. At each time step, the actuators imposed the computed displacement, and the measured response returned to the calculation of the next step.

**Paragraph after:**

> To reduce the size of the physical test, Dermitzakis and Mahin [4] developed substructuring for on-line tests. Only the part of the structure with less reliable models, such as a shear wall, is then tested. This tested part is the specimen, which forms the physical substructure, while the rest of the structure is computed as the numerical substructure. The loading rate, however, remained a limitation. Shing and Mahin [5] observed that these initial on-line tests load the specimen much more slowly than an earthquake does, so they may disregard strain-rate effects. To load the specimen at the actual rate, Nakashima et al. [6] developed a real-time form of these tests with a dynamic actuator and digital servo-mechanism. This form is now called real-time hybrid simulation. Yet Horiuchi et al. [7] showed that, in such real-time tests, a delay in the actuator response acts as negative damping in the system. The dynamics of the actuator that imposes the computed displacement must therefore be accounted for in the model of the plant.


---

## #6 (done) · 1. Introduction

**Comment:** Are we sure this was the actuator response, not the communication delay? If so, call it a time lag due to actuator dynamics.

**Action:** Intro P2: "a delay in the actuator response" -> "a time lag due to actuator dynamics" (Astra = Gemini; Horiuchi 1995 attributes the lag to hydraulic actuator dynamics). Not applied to Word yet.

**Paragraph before:**

> Simplified models reduce confidence in predictions of inelastic seismic response, so experiments remain the most reliable means to evaluate it [1]. While shake tables are often used for these experiments impose limits on the size, weight and strength of the tested structure. Such tests are therefore often run at significantly reduced scales. Hybrid simulation addresses this limitation by calculating the dynamic response numerically while actuators, instead of a shake table, load the tested structure. This approach was explored as early as 1969, when Hakuno et al. [2] used an analog computer to calculate the dynamic response of a cantilever beam, using the restoring force measured from the beam for the calculations instead of an assumed hysteresis law. Takanashi et al. [3] then coupled a digital computer on-line to hydraulic actuators in 19XX. At each time step, the actuators imposed the computed displacement, and the measured response returned to the calculation of the next step.

**Commented paragraph:**

> To reduce the size of the physical test, Dermitzakis and Mahin [4] developed substructuring for on-line tests. Only the part of the structure with less reliable models, such as a shear wall, is then tested. This tested part is the specimen, which forms the physical substructure, while the rest of the structure is computed as the numerical substructure. The loading rate, however, remained a limitation. Shing and Mahin [5] observed that these initial on-line tests load the specimen much more slowly than an earthquake does, so they may disregard strain-rate effects. To load the specimen at the actual rate, Nakashima et al. [6] developed a real-time form of these tests with a dynamic actuator and digital servo-mechanism. This form is now called real-time hybrid simulation. Yet Horiuchi et al. [7] showed that, in such real-time tests, a delay in the <mark>actuator response </mark>acts as negative damping in the system. The dynamics of the actuator that imposes the computed displacement must therefore be accounted for in the model of the plant.

**Paragraph after:**

> Dyke et al. [8] introduced a model to capture the actuator dynamics and showed that a factored feedback of the structural velocity can represent the interaction between the actuator and the specimen, known as control–structure interaction. Carrion and Spencer [9] included this interaction, together with the inner-loop controller, servo-valve and hydraulic actuator, in a parametric model of the transfer system. From a fitted model of this coupled system, they designed an outer controller that improves tracking by acting on the tracking error. Feedback of the measured displacement closes the outer controller loop around the transfer system and specimen, which together form its plant. Building on these studies, Silva et al. [10] presented a benchmark problem that provided the community with realistic models and common virtual framework to compare and contrast such controllers.


---

## #7 (done) · 1. Introduction

**Comment:** You can adjust. It just seems like one acronym this way.

**Action:** Global: follow her two tracked edits and write "NCF-OSI" (hyphen) everywhere; replace the remaining 25 "NCF OSI" occurrences when applying to Word. Not applied to Word yet.

**Paragraph before:**

> Dyke et al. [8] introduced a model to capture the actuator dynamics and showed that a factored feedback of the structural velocity can represent the interaction between the actuator and the specimen, known as control–structure interaction. Carrion and Spencer [9] included this interaction, together with the inner-loop controller, servo-valve and hydraulic actuator, in a parametric model of the transfer system. From a fitted model of this coupled system, they designed an outer controller that improves tracking by acting on the tracking error. Feedback of the measured displacement closes the outer controller loop around the transfer system and specimen, which together form its plant. Building on these studies, Silva et al. [10] presented a benchmark problem that provided the community with realistic models and common virtual framework to compare and contrast such controllers.

**Commented paragraph:**

> Specimen degradation changes the plant dynamics and may reduce the effectiveness of a given controller, leading to instability [11]. If the experimental substructure has been damaged, either as part of the test profile or due to the unintentional instability, repeating the hybrid simulation can be costly [12]. Gomaa et al. [11] numerically demonstrated one possible mechanism by which degradation makes the outer controller loop more susceptible to instability. As the specimen loses stiffness, the same control action produces a larger response, which amplifies the loop gain and reduces its robustness. In their example, however, the delay margin of the loop did not indicate this low robustness against gain amplification. They therefore proposed the normalized coprime factor online stability indicator (<mark>NCF-OSI</mark>). This indicator evaluates the NCF margin, a robustness margin that keeps the plant and controller separate. To compute this margin as the specimen degrades, they updated a parametric plant model with an online stiffness estimate. The resulting margin guided switching from a high-performance to a high-robustness controller in virtual hybrid simulations.

**Paragraph after:**

> When the degrading specimen is physical, the stability concerns identified in virtual simulations become a matter of laboratory safety. Maintaining stability as the specimen response evolves helps protect both the specimen and laboratory equipment during loading. Keeping the hybrid simulation stable under these conditions would also enable more complex experiments involving highly nonlinear specimen behavior. The following review examines what existing analyses, indicators and controllers provide toward these needs.


---

## #8 (done) · 1. Introduction > 1.1 Literature review

**Comment:** For some this is the numerical substructure loop. Clarify your assumed architecture somehow.

**Action:** Intro P3: added "In this architecture, the outer controller loop is nested inside the numerical substructure loop, which is closed by measured force feedback." after "...which together form its plant."; 1.1 P1 last sentence: "numerical substructure loop closed by force feedback, the nested outer controller loop closed by displacement feedback remains" (Gemini + author "nested").

**Paragraph before:**

> When the degrading specimen is physical, the stability concerns identified in virtual simulations become a matter of laboratory safety. Maintaining stability as the specimen response evolves helps protect both the specimen and laboratory equipment during loading. Keeping the hybrid simulation stable under these conditions would also enable more complex experiments involving highly nonlinear specimen behavior. The following review examines what existing analyses, indicators and controllers provide toward these needs.

**Commented paragraph:**

> One step toward a stable experiment is to predict whether the chosen configuration will be stable. Toward this goal, Wallace et al. [13] modeled delayed force feedback with delay differential equations to determine critical delays and assessed compensation experimentally. To relate that critical delay to the properties of the partitioned structure, Maghareh et al. [14] developed numerically and physically verified stability-boundary conditions. Maghareh et al. [15] then extended this predictive stability assessment to linear systems with multiple degrees of freedom. For such systems, Gao and You [16] proposed a hybrid-system equation of motion that accounts for both amplitude and delay errors. Beyond linear systems, Huang et al. [17] performed a delay-margin stability analysis of hybrid simulation under coupled actuator delay and nonlinear behavior. Across these studies, the transfer system dynamics were represented by a lumped pure time delay. However, Tang et al. [18] showed that this pure-delay assumption has a low-frequency validity limit and presented a gain-margin predictor for high-order servo-hydraulic transfer systems. Pairing critical gain with critical delay, Zhou et al. [19] defined a relative stability indicator validated by numerical and physical single-degree-of-freedom tests. Both methods still rely on a pre-identified loop model without online updates, even though specimen parameters are not constant during an experiment. Because all these analyses assess the numerical substructure loop, the <mark>outer controller loop </mark>remains unaddressed as the specimen stiffness degrades.

**Paragraph after:**

> As the specimen response evolves, online indicators can be used to monitor its dynamics. Ahmadizadeh and Mosqueda [12] introduced an energy error indicator that combines measured specimen work with numerical energy terms. They evaluated this indicator in nonlinear virtual studies and using records from physical tests. A similar energy comparison underlies the stability warning indicator proposed by Gálmez and Fermandois [20]. This indicator compares the work of the feedback force with the energy dissipated by the numerical substructure. Both indicators are evaluated online from the measured force and displacement signals. In linear virtual studies, the stability warning indicator issued warnings before large displacements developed. These displacements resulted from instability caused by delay, however instability arising from gain amplification was not examined. In addition, the role of warnings was limited to informing the decision to stop the test instead of updating the controller.


---

## #9 (done) · 1. Introduction > 1.1 Literature review

**Comment:** Which paper is this in?

**Action:** 1.1 P2: "In linear virtual studies," -> "In the linear virtual studies of the latter work," (Gemini v2; refers to Gálmez and Fermandois [20] without repeating the citation). Applied in Word (tracked), comment resolved.

**Paragraph before:**

> One step toward a stable experiment is to predict whether the chosen configuration will be stable. Toward this goal, Wallace et al. [13] modeled delayed force feedback with delay differential equations to determine critical delays and assessed compensation experimentally. To relate that critical delay to the properties of the partitioned structure, Maghareh et al. [14] developed numerically and physically verified stability-boundary conditions. Maghareh et al. [15] then extended this predictive stability assessment to linear systems with multiple degrees of freedom. For such systems, Gao and You [16] proposed a hybrid-system equation of motion that accounts for both amplitude and delay errors. Beyond linear systems, Huang et al. [17] performed a delay-margin stability analysis of hybrid simulation under coupled actuator delay and nonlinear behavior. Across these studies, the transfer system dynamics were represented by a lumped pure time delay. However, Tang et al. [18] showed that this pure-delay assumption has a low-frequency validity limit and presented a gain-margin predictor for high-order servo-hydraulic transfer systems. Pairing critical gain with critical delay, Zhou et al. [19] defined a relative stability indicator validated by numerical and physical single-degree-of-freedom tests. Both methods still rely on a pre-identified loop model without online updates, even though specimen parameters are not constant during an experiment. Because all these analyses assess the numerical substructure loop, the outer controller loop remains unaddressed as the specimen stiffness degrades.

**Commented paragraph:**

> As the specimen response evolves, online indicators can be used to monitor its dynamics. Ahmadizadeh and Mosqueda [12] introduced an energy error indicator that combines measured specimen work with numerical energy terms. They evaluated this indicator in nonlinear virtual studies and using records from physical tests. A similar energy comparison underlies the stability warning indicator proposed by Gálmez and Fermandois [20]. This indicator compares the work of the feedback force with the energy dissipated by the numerical substructure. Both indicators are evaluated online from the measured force and displacement signals. <mark>In linear virtual studies</mark>, the stability warning indicator issued warnings before large displacements developed. These displacements resulted from instability caused by delay, however instability arising from gain amplification was not examined. In addition, the role of warnings was limited to informing the decision to stop the test instead of updating the controller.

**Paragraph after:**

> Updating the controller based on measured signals is instead the focus of adaptive compensation. For example, Chae et al. [21] developed an adaptive time-series compensator that updates the coefficients of the system transfer function during the test. Calayir et al. [22] updated discrete feedforward coefficients by online least squares. Ning et al. [23], by contrast, used a Kalman filter for discrete plant coefficients. Extended and unscented forms of this filter were combined with inverse-dynamics compensation by Ruiz and Song [24]. Tsokanas et al. [25] adapted a model-predictive controller through online plant identification. Because measurement noise can disturb these online estimates, Aguila et al. [26] restricted the updates when the noise-to-signal ratio is high. This restriction applies the conditional adaptation proposed by Palacio-Betancur and Gutierrez Soto [27] to coupled translation and rotation. Most of these methods were only evaluated virtually, but Chen et al. [28] demonstrated adaptive compensation in physical hybrid tests with a full-scale magnetorheological damper. However, none of these approaches monitors the stability margin or adapts to regulate it online.


---

## #10 (done) · 1. Introduction > 1.2 Scope and objectives

**Comment:** Maybe "gaps", which are what you discuss above.

**Action:** 1.2: kept "objectives" (Section 1.1 defines two objectives); "To address these objectives" -> "To achieve these objectives" (Gemini). Applied in Word (tracked), comment resolved.

**Paragraph before:**

> This omission reflects a broader gap in the literature on maintaining stability as a physical specimen degrades. Due to its nature, degradation specifically requires addressing the outer controller loop, not only the numerical substructure loop. This approach requires a high-fidelity transfer-system representation of the plant rather than the common lumped time-delay representation. In addition, pretest predictive analyses rely on prior knowledge of the system dynamics, so they cannot account for instabilities that arise during the experiment. In contrast, adaptive controllers such as phase-lead or delay compensators update control parameters online. However, they mainly target tracking of the numerical substructure displacement rather than internal instabilities arising from unmodeled dynamics or unexpected events. This limitation matters especially when the numerical or physical substructure is nonlinear, because the structural modes change as material nonlinearity evolves. The NCF OSI proposed by Gomaa et al. [11] addresses this gap because the NCF margin does not rely only on knowledge of system dynamics. This indicator can therefore detect instabilities from unmodeled dynamics or unexpected events early, providing time for controller intervention instead of termination. Yet their study demonstrated it only in virtual hybrid simulations, noting that experimental validation was in progress. This paper therefore extends these virtual findings to physical hybrid simulation with two objectives. The first is to verify experimentally that stiffness loss in a physical specimen amplifies the gain of the outer controller loop, as the virtual tests predicted. The second is to estimate the NCF margin online from measured signals and adapt the outer controller so that the experiment completes safely with good tracking.

**Commented paragraph:**

> To address these <mark>objectives</mark>, this study investigates degradation-induced instability experimentally using a steel column specimen that loses lateral stiffness through anchorage damage. The paper makes three main contributions:

**Paragraph after:**

> 1. Experimental verification of gain amplification. The plant formed by the transfer system and specimen is identified before and after anchorage damage under the same outer controller, confirming in a physical setup that stiffness loss amplifies the open-loop gain and reduces the NCF margin.


---

## #11 (done) · 1. Introduction > 1.2 Scope and objectives

**Comment:** verification

**Action:** 1.2 contribution 2: "Experimental implementation of the NCF-OSI" -> "Experimental verification of the NCF-OSI" (Astra, one-word change). Applied in Word (tracked), comment resolved.

**Paragraph before:**

> 1. Experimental verification of gain amplification. The plant formed by the transfer system and specimen is identified before and after anchorage damage under the same outer controller, confirming in a physical setup that stiffness loss amplifies the open-loop gain and reduces the NCF margin.

**Commented paragraph:**

> 2. Experimental <mark>implementation </mark>of the NCF OSI. An online estimation framework is developed to evaluate the NCF OSI during physical hybrid simulation, addressing practical experimental challenges such as limited excitation bandwidth, measurement noise, and evolving specimen dynamics without relying on an online stiffness estimate.

**Paragraph after:**

> 3. Continuous adaptive outer controller. The estimated NCF margin continuously updates the adaptive factor λ to scale the outer controller output in real time, maintaining stability near a target margin while preserving tracking performance as the specimen stiffness degrades and recovers.


---

## #12 (done) · 2. Problem formulation > 2.1 Experimental setup

**Comment:** This is the experimental setup, are there tests?

**Action:** 2.1: "tests of this section" -> "tests of Section 2.2" (author). Applied in Word (tracked), resolved.

**Paragraph before:**

> To compare the outer controller loop before and after damage, the plant is first identified in the initial state, while the anchorage is undamaged and the specimen exhibits its initial stiffness. The specimen is then pushed laterally until the concrete around the anchors cracks and the base loses part of its rotational stiffness. Finally, the plant with the degraded specimen is identified, and Section 2.2 compares the two states.

**Commented paragraph:**

> No numerical substructure is involved in the <mark>tests of this section</mark>, and the measured force is therefore not fed back. The reference u(t) is a prescribed displacement, so only the outer controller loop is closed. As Figure 1 shows, the outer controller C(s) acts on the tracking error u(t)-y(t) and sends the command v(t) to the plant H(s). The measured displacement y(t) is then fed back to the controller, which closes the loop with unity feedback.

**Paragraph after:**

> Figure 1. Outer controller loop with a prescribed reference u(t), used to identify the plant H(s) in the initial and damaged states.


---

## #13 (done) · 2. Problem formulation > 2.1 Experimental setup

**Comment:** Find a way to define this before you use it, and explain what the "inner" controller is too.

**Action:** 2.1 setup paragraph: added "The MTS inner-loop controller regulates the actuator displacement to follow the command from the user-designed outer controller."; "serves as the feedback signal of" -> "is fed back to the outer controller to close"; "to the actuator" -> "to the inner-loop controller"; loop paragraph "so only the outer controller loop is closed" -> "and the outer controller loop is closed" (Astra). Applied in Word (tracked), resolved.

**Paragraph before:**

> To compare the outer controller loop before and after damage, the plant is first identified in the initial state, while the anchorage is undamaged and the specimen exhibits its initial stiffness. The specimen is then pushed laterally until the concrete around the anchors cracks and the base loses part of its rotational stiffness. Finally, the plant with the degraded specimen is identified, and Section 2.2 compares the two states.

**Commented paragraph:**

> No numerical substructure is involved in the tests of this section, and the measured force is therefore not fed back. The reference u(t) is a prescribed displacement, so only the <mark>outer controller loop is closed</mark>. As Figure 1 shows, the <mark>outer </mark>controller C(s) acts on the tracking error u(t)-y(t) and sends the command v(t) to the plant H(s). The measured displacement y(t) is then fed back to the controller, which closes the loop with unity feedback.

**Paragraph after:**

> Figure 1. Outer controller loop with a prescribed reference u(t), used to identify the plant H(s) in the initial and damaged states.


---

## #14 (done) · 2. Problem formulation > 2.1 Experimental setup

**Comment:** Move this to the top of this section, and then provide Figure 1.

**Action:** 2.1: setup paragraph + photo moved to the top (tracked move); Figures 1<->2 renumbered in captions and text, incl. Section 2.2 "loop of Figure 2" (Astra). Applied in Word (tracked), resolved.

**Paragraph before:**

> Figure 1. Outer controller loop with a prescribed reference u(t), used to identify the plant H(s) in the initial and damaged states.

**Commented paragraph:**

> <mark>Figure 2 shows the experimental setup</mark>, in which the specimen is a steel column representing the physical substructure. Its base is anchored to a concrete block with four Hilti anchors, and its top is connected to the actuator. An MTS hydraulic actuator with a capacity of 10 kip imposes the lateral displacement at the top of the column. The internal LVDT of the actuator measures this displacement, which serves as the feedback signal of the outer controller loop. A Speedgoat real-time target runs the outer controller and sends the command to the actuator at 2048 Hz.

**Paragraph after:**

> Figure 2. Experimental setup: steel column specimen anchored to a concrete block and loaded laterally by a hydraulic actuator.


---

## #15 (done) · 3. Online NCF stability indicator framework for adaptive control > 3.1 Framework Architecture > 3.1.1 Direct identification branch, bid

**Comment:** Usually this is a "frame", and the Hanning is a window, which is a function. (window -> frame, windows -> frames, 4 places)

**Action:** 3.1, 3.1.1, 3.1.2, Table 1, 3.2: "window(s)" -> "frame(s)" for the sample block (20 places in the Word file); kept "Hann-windowed", "Hann window w[r]", "Windowed FFT" (Fig. 5) and symbol T_w (Astra = Gemini). Applied in Word (tracked), resolved.

**Paragraph before:**

> As the specimen degrades during hybrid simulation, both L(jω) and bNCF(L) evolve. Applying Equation (4) directly requires identifying L(jω) accurately at every frequency, which online measurements rarely support because excitation is band-limited and noisy. The NCF OSI therefore fuses three complementary branches at each frequency. Direct identification bid estimates L from u(t) and y(t) where excitation is strong. Output-power inference bpow detects gain amplification at weakly excited frequencies, and the initial-state prior b0 provides a fallback when neither branch has sufficient evidence. The following subsections develop these branches and the adaptive controller in turn.

**Commented paragraph:**

> At each update n, separated by the interval Δt, a moving window of duration Tw collects N=fsTw samples of the reference u(t) and measured displacement y(t) at sampling frequency fs. Using a moving <mark>window </mark>keeps the spectral estimates local in time as the specimen evolves. With sample index r=0,…,N-1 within each <mark>window</mark>, the Hann-windowed discrete Fourier transforms Un(ωm) and Yn(ωm) are

**Between:**

> Un(ωm)=r=0N-1w[r]un[r]e-j2πmr/N,# SEQ Equation \* ARABIC \* MERGEFORMAT 5

**Between:**

> pyu,n(ωm)=Yn(ωm)Un*(ωm),# SEQ Equation \* ARABIC \* MERGEFORMAT 10

**Commented paragraph:**

> where * denotes the complex conjugate, and the subscript n marks the raw estimate of <mark>window </mark>n. Because the specimen degrades during the experiment, recent <mark>windows </mark>should carry more weight than earlier ones. The raw spectra are therefore smoothed with the geometric moving average proposed by Roberts [38], initialized by the first complete window. At each subsequent update, ηs weights the new spectrum and 1-ηs weights the previous average to produce the averaged spectra puu,n, pyy,n and pyu,n,

**Paragraph after:**

> puu,n(ωm)=(1-ηs)puu,n-1(ωm)+ηspuu,n(ωm),# SEQ Equation \* ARABIC \* MERGEFORMAT 11


---

## #16 (done) · 3. Online NCF stability indicator framework for adaptive control > 3.1 Framework Architecture > 3.1.1 Direct identification branch, bid

**Comment:** Or Hanning?

**Action:** Kept "Hann" (no text change). Reply added in Word (not resolved): "I used \"Hann,\" as in the textbook Window Functions and Their Applications in Signal Processing (Prabhu, 2014)."

**Paragraph before:**

> As the specimen degrades during hybrid simulation, both L(jω) and bNCF(L) evolve. Applying Equation (4) directly requires identifying L(jω) accurately at every frequency, which online measurements rarely support because excitation is band-limited and noisy. The NCF OSI therefore fuses three complementary branches at each frequency. Direct identification bid estimates L from u(t) and y(t) where excitation is strong. Output-power inference bpow detects gain amplification at weakly excited frequencies, and the initial-state prior b0 provides a fallback when neither branch has sufficient evidence. The following subsections develop these branches and the adaptive controller in turn.

**Commented paragraph:**

> At each update n, separated by the interval Δt, a moving window of duration Tw collects N=fsTw samples of the reference u(t) and measured displacement y(t) at sampling frequency fs. Using a moving window keeps the spectral estimates local in time as the specimen evolves. With sample index r=0,…,N-1 within each window, the <mark>Hann</mark>-windowed discrete Fourier transforms Un(ωm) and Yn(ωm) are

**Paragraph after:**

> Un(ωm)=r=0N-1w[r]un[r]e-j2πmr/N,# SEQ Equation \* ARABIC \* MERGEFORMAT 5


---

## #17 (done) · 3. Online NCF stability indicator framework for adaptive control > 3.1 Framework Architecture > 3.1.2 Output-power inference branch

**Comment:** Not a complete sentence. Is this small "w"?

**Action:** 3.1.2 after Eq. (30): kept capital "With" (Eq. 30 ends the previous sentence); "g~n = gn" -> "g~n equals gn" (upright text inside the equation) (Astra = Gemini). Applied in Word (tracked), resolved.

**Paragraph before:**

> g~n(ω)=(1-cn)+cngn(ω).# SEQ Equation \* ARABIC \* MERGEFORMAT 30

**Commented paragraph:**

> <mark>With </mark>full confirmation (cn=1), g~n=gn, whereas for an unchanged specimen (cn=ϵ=0.1), a false reading of gn=2 is reduced to g~n=1.1.

**Paragraph after:**

> To reduce update-to-update scatter from qobs,n while tracking degradation, g~n is averaged recursively on a logarithmic scale, similar to the spectra in Equations (11)–(13) and consistent with Equation (26):


---

## #18 (done) · 3. Online NCF stability indicator framework for adaptive control > 3.1 Framework Architecture > 3.1.3 Per-frequency fusion and reported indicator

**Comment:** Good. I was going to ask for this.

**Action:** Praise, no change needed.

**Paragraph before:**

> bOSI,n=minω∈Ωβn(ω).# SEQ Equation \* ARABIC \* MERGEFORMAT 38

**Commented paragraph:**

> The NCF OSI margin bOSI,n is the only quantity that the adaptive controller of Section 3.1.4 receives from the estimator. <mark>Figure 5 summarizes </mark>one complete update, from the measured signals to this margin and the adaptive factor that it sets.

**Paragraph after:**

> As shown in Section 2.2, specimen degradation mainly amplifies the loop gain, which scaling the outer controller output by λ<1 directly offsets in Equation (2). Full gain cancellation (such as λ=1/g) is unnecessary, however, because reducing λ beyond what is needed to regain the target margin weakens the corrective action and compromises tracking performance. The adaptive controller therefore adjusts λ based on the margin error at update n:


---

## #19 (done) · 3. Online NCF stability indicator framework for adaptive control > 3.1 Framework Architecture > 3.1.3 Per-frequency fusion and reported indicator

**Comment:** The reviewer will ask how you know this is general enough to apply to various experiments. Clarify when this is applicable and when it does not work.

**Action:** End of 3.1.3: added "The proposed framework is intended for SDOF HS experiments in which the specimen degrades slowly enough for the adaptive controller to respond as the NCF-OSI margin is updated every 0.125 s using 0.5 s frames. To allow sufficient time for adaptation, the earthquake record used in Section 4 is slowed by a factor of 10." (Astra v2 from author idea). Applied in Word (tracked), resolved.

**Paragraph before:**

> bOSI,n=minω∈Ωβn(ω).# SEQ Equation \* ARABIC \* MERGEFORMAT 38

**Commented paragraph:**

> The NCF OSI margin bOSI,n is the only quantity that the adaptive controller of Section 3.1.4 receives from the estimator. Figure 5 summarizes one complete update, from the measured signals to this margin and the adaptive factor that it <mark>sets</mark>.

**Paragraph after:**

> As shown in Section 2.2, specimen degradation mainly amplifies the loop gain, which scaling the outer controller output by λ<1 directly offsets in Equation (2). Full gain cancellation (such as λ=1/g) is unnecessary, however, because reducing λ beyond what is needed to regain the target margin weakens the corrective action and compromises tracking performance. The adaptive controller therefore adjusts λ based on the margin error at update n:


---

## #20 (done) · 3. Online NCF stability indicator framework for adaptive control > 3.2 Calibration

**Comment:** Are there units for this value?

**Action:** No text change. Reply added in Word (not resolved): "No, the estimation error is dimensionless because it is the difference between two NCF margins, which are dimensionless." Separate open item: benchmark code counts unsafe below b_tar - 0.02, manuscript says below b_tar.

**Paragraph before:**

> J=e+U/1000,# SEQ Equation \* ARABIC \* MERGEFORMAT 45

**Commented paragraph:**

> where e is the mean of e across all eight cases and U is the mean of U across the active cases 5–8 (cases 1–4 are excluded because their unsafe time does not depend on the parameters). The factor 1000 weights 1% of unsafe time equally with an estimation erro<mark>r of 0.001.</mark>

**Paragraph after:**

> Figure 6 plots the displacements, damage index and stability margins for the fixed-controller cases 1–4. In each column, the first subplot compares command v(t) and measured displacement y(t), the second shows δ, and the third compares bOSI, bNCF and btar. With λ=1, bNCF drops from 0.59 to 0.34 during damage, staying below btar for 40.0 s under sudden damage and 33.9 s under gradual damage. In the wideband cases 1 and 2, bOSI closely tracks both the drop and recovery of bNCF because direct identification captures the excited 35–39 Hz range, with small scatter from short noisy windows. In the narrowband cases 3 and 4, the 35–39 Hz range is unexcited, so the initial-state prior matches bNCF before damage. Once damage occurs, output-power inference takes over from sensor noise, tracking the margin drop with larger scatter.


---

## #21 (done) · 4. Experimental verification > 4.1 Reference structure and substructuring

**Comment:** Add that this is a limitation of the hydraulics? They will ask if you can do all of this calculation in real time.

**Action:** 4.1: after "slowed by a time scale factor of 10" added "so that the NCF-OSI, which uses 0.5 s frames, can update as the specimen degrades, while all hybrid simulation and NCF-OSI calculations run in real time on the Speedgoat target at 2048 Hz" (Gemini base + author reason). Applied in Word (tracked), resolved.

**Paragraph before:**

> Figure 8. Reference structure and its division into numerical and physical models. The black lines form the numerical substructure. The blue line in the dashed box marks the specimen, which forms the physical substructure. The drawing on the right is a three-dimensional model of the actual experimental setup.

**Commented paragraph:**

> Both tests apply the north–south component of the 1940 El Centro ground motion analyzed by Neumann [42], <mark>slowed by a time scale factor of 10</mark>. All test plots report experiment time measured from the start of this ground acceleration. At each step, the desired displacement d(t) is passed directly as the reference u(t) to the PID outer controller C(s) of Section 3.1. The NCF OSI runs online in both tests with a predefined target margin of btar=0.4, while λ is held at one in Test 1 and updated continuously in Test 2.

**Paragraph after:**

> This test applies the ground motion with the adaptive factor λ held at one. As the specimen response increases, the concrete around the anchors is expected to crack and reduce the rotational stiffness at the base of the specimen. As shown in Section 2.2, this loss of stiffness lowers the NCF margin below the target margin of 0.4. The margin estimated by the NCF OSI is therefore expected to fall during the test, leading to growing oscillations in the specimen response.


---

## #22 (done) · 4. Experimental verification > 4.2 Test 1: Using the fixed outer controller

**Comment:** 15 mm will seem small to some. Share the expected deformation when describing the building? Can you provide a zoom to the right of the large-amplitude region?

**Action:** 4.1: added "For comparison, the desired displacement at this interface reaches 12.2 mm in the completed hybrid simulation (Test 2)."; 4.2: "an oscillation grows in d, reaching about 15 mm, as shown in the zoomed view on the right" (Astra). Figure 9 rebuilt (worktree temp/make_fig9.m): zoom 4.2-4.8 s on the right, switch-off line removed; caption adds "The right subplots enlarge the interval from 4.2 s to 4.8 s." Applied in Word (tracked), resolved. d peak 15.6 mm, y peak 1.45 mm (fig9_data.mat).

**Paragraph before:**

> This test applies the ground motion with the adaptive factor λ held at one. As the specimen response increases, the concrete around the anchors is expected to crack and reduce the rotational stiffness at the base of the specimen. As shown in Section 2.2, this loss of stiffness lowers the NCF margin below the target margin of 0.4. The margin estimated by the NCF OSI is therefore expected to fall during the test, leading to growing oscillations in the specimen response.

**Commented paragraph:**

> The displacements and this margin estimate are plotted in Figure 9 against time from the start of the earthquake. The top subplot compares the desired displacement d computed by the numerical substructure (<mark>black </mark>dashed line) with the measured displacement y (blue line). Until about 4.3 s, y follows d closely, with both displacements well below 1 mm. During this interval, the margin estimate in the bottom subplot (red dash-dot line) fluctuates around 0.6, above the target margin of 0.4. However, from about 4.3 s, an oscillation grows in d. Shortly after the oscillation begins, the margin estimate falls sharply, crossing the target margin (gray dashed line) at about 4.39 s. It reaches about 0.06 at 4.47 s, when y peaks at about 1.5 mm. This peak matches the displacement at which the specimen stiffness begins to degrade in Test 2, as shown by the hysteresis in Figure 12. After this peak, the test was stopped manually at about 4.7 s, so the experiment could not be completed with the initial tuning.

**Paragraph after:**

> Figure 9. Hybrid simulation with the fixed outer controller. Desired displacement d and measured displacement y in the top subplot, and margin estimated by the NCF OSI, adaptive factor λ and target margin in the bottom subplot.


---

## #23 (done) · 4. Experimental verification > 4.3 Test 2: Using the adaptive outer controller

**Comment:** Either "anchor cracks" or "anchor's cracks"?

**Action:** 4.3: "the concrete around the anchor's cracks" -> "the concrete around the anchors cracks" (stray apostrophe removed; Astra = Gemini). Applied in Word (tracked), resolved.

**Paragraph before:**

> Figure 9. Hybrid simulation with the fixed outer controller. Desired displacement d and measured displacement y in the top subplot, and margin estimated by the NCF OSI, adaptive factor λ and target margin in the bottom subplot.

**Commented paragraph:**

> This test applies the same ground motion to a new identical specimen with the adaptive outer controller active. The specimen is again expected to degrade as the concrete around the <mark>anchor’s</mark> cracks. When the NCF OSI estimates a margin below the target, the adaptive controller should reduce λ to restore the margin and raise λ again when the margin recovers.

**Paragraph after:**

> To check these expectations, the displacements are plotted in Figure 10 with λ and the margin estimated by the NCF OSI. During the experiment, λ varies between 0.24 and 1.0 in reaction to the margin estimate. Its sharp reductions follow drops of the margin estimate below the target margin, such as the drop near 87 s. After such a reduction, λ rises again while the margin estimate stays above the target margin, as the specimen regains some stiffness. For example, λ rises from about 0.3 to 0.85 between about 100 s and 128 s. Finally, as the response dies out near 300 s, λ rises to about 0.92. Throughout these changes of λ, the desired displacement reaches 12.2 mm without any growing oscillation. The adaptive outer controller therefore ensures the test remains stable as the specimen stiffness changes, so the experiment was completed.


---

## #24 (done) · 4. Experimental verification > 4.3 Test 2: Using the adaptive outer controller

**Comment:** Good.

**Action:** Praise, no change needed.

**Paragraph before:**

> Figure 10. Hybrid simulation with the adaptive outer controller. Desired displacement d and measured displacement y in the top subplot, and margin estimated by the NCF OSI, adaptive factor λ and target margin in the bottom subplot.

**Commented paragraph:**

> To examine the margin drop near 87 s in detail, Figure 11 plots a <mark>zoomed </mark>view of Figure 10 from 85 s to 92 s. Between 85 s and 86.7 s, λ stays near 0.8 and y tracks d closely. However, near 86.2 s, y reaches about −3.7 mm, entering the softened region beyond ±1.5 mm in the hysteresis of Figure 12, where the tangent stiffness drops. Because of this lower tangent stiffness, the margin estimate falls to 0.27 near 87 s, and the adaptive controller steps λ down toward 0.3 to restore the margin above 0.4. This reduction in λ shows the tradeoff required for stability. After λ drops, y lags d and reaches a smaller peak near 90.6 s, trading tracking accuracy to prevent growing oscillations.

**Paragraph after:**

> Figure 11. Zoomed view of Figure 10 from 85 s to 92 s around the margin drop near 87 s. Desired displacement d and measured displacement y in the top subplot, and margin estimated by the NCF OSI, adaptive factor λ and target margin in the bottom subplot.


---

## #25 (done) · 4. Experimental verification > 4.3 Test 2: Using the adaptive outer controller

**Comment:** Consider this. Maybe it is not a good way.

**Action:** 4.3: kept her inserted "of the original" ("regains some of the original stiffness"); no further change. Resolved.

**Paragraph before:**

> Figure 11. Zoomed view of Figure 10 from 85 s to 92 s around the margin drop near 87 s. Desired displacement d and measured displacement y in the top subplot, and margin estimated by the NCF OSI, adaptive factor λ and target margin in the bottom subplot.

**Commented paragraph:**

> Figure 12 shows the measured force fm against the measured displacement y of the specimen in this test. The specimen stiffness is about 3.4 kN/mm for displacements within ±1 mm and softens beyond ±1.5 mm, decreasing to about 1.4 kN/mm. This decrease in stiffness significantly changes the dynamics of the outer controller loop during the test. However, the specimen regains <mark>some of the original </mark>stiffness when it returns near its initial position. This stiffness recovery shows the importance of the recovery update in Equation (32), which releases the remembered amplification so that λ can rise again.

**Paragraph after:**

> Figure 12. Measured force fm against the measured displacement y of the specimen in the hybrid simulation with the adaptive outer controller.


---

## #26 (done) · 4. Experimental verification > 4.4 Comparison with the reference structure

**Comment:** The dots in the above equation seem faint to me?

**Action:** Eq. (47): the four dots were typed as upper limits (script size); replaced with proper dot accents (\dot) so they render full size on z and x_b. Equation number field kept. Applied in Word (tracked as equation replacement), resolved.

**Paragraph before:**

> z˙=x˙b-βb|x˙b|z|z|n-1-γbx˙b|z|n,# SEQ Equation \* ARABIC \* MERGEFORMAT 47

**Commented paragraph:**

> where xb is the <mark>displacement </mark>at the control point due to the base rotation, kb is the initial stiffness of the spring, and ρ is the ratio of the post-yield to the initial stiffness. The parameters βb and γb determine the shape of the hysteresis loop, and n controls the sharpness of the transition between the initial and post-yield stiffness.

**Paragraph after:**

> Because the spring acts in series with the elastic column, xb is obtained by subtracting the elastic deflection of the column from the measured displacement y,


---

## #27 (done) · 4. Experimental verification > 4.4 Comparison with the reference structure

**Comment:** Is this right?

**Action:** 4.4: kept her inserted "model" ("In the reference structure model"); correct, matches Section 4.1 linear frame model. Resolved.

**Paragraph before:**

> Figure 13. Bouc–Wen fit to the measured hysteresis of the specimen in the adaptive test. Filtered measured force fm and model force f̂m against the measured displacement y.

**Commented paragraph:**

> In the reference structure <mark>model</mark>, the Bouc–Wen spring replaces the rotational spring at the base of the specimen column, with the base moment Mb=hsFBW and the base rotation θb=xb/hs. The identified mass and damping act at the actuator control point, and the other members and base springs remain as in Section 4.1. The complete frame is driven by the same ground motion, and its floor displacements are compared with those from the hybrid simulation.

**Paragraph after:**

> The comparison uses the nine evaluation criteria of the benchmark problem presented by Silva et al. [10]. The first three criteria assess actuator tracking. The tracking time delay J1 is the time shift that maximizes the cross-correlation between the desired displacement d and the measured displacement y, and a positive value means that y lags d. The normalized RMS tracking error is


---

## #28 (open) · Data Availability Statement

**Comment:** Consider posting it in DesignSafe when the paper is published. Gaurav will need to be involved in that decision and have his papers submitted.

**Paragraph before:**

> Finally, these tests used a single actuator and an earthquake record slowed by a time scale factor of 10. Future work can therefore extend this framework to other degrading specimens, multi-actuator setups and earthquake records at their original time scale.

**Commented paragraph:**

> The experimental and numerical data that support the findings of this study are available from the corresponding <mark>author upon reasonable request.</mark>

**Paragraph after:**

> The authors declare no conflicts of interest.


---

## #29 (open) · Funding

**Comment:** Post this submitted version on arXiv if Gaurav agrees, so it is available and you get credit. The other paper took a long time to get reviewed.

**Paragraph before:**

> The authors declare no conflicts of interest.

**Commented paragraph:**

> This work was supported by the U.S. National Science Foundation (NSF), Cyber-Physical Systems (CPS) <mark>program </mark>(Award No. CNS-2229136).

**Paragraph after:**

> [1]Shing, P. B., and Mahin, S. A. (1984), “Pseudodynamic test method for seismic performance evaluation: Theory and implementation,” Report UCB/EERC-84/01, Earthquake Engineering Research Center, University of California, Berkeley, CA.
