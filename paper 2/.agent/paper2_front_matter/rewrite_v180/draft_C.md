# Draft C: experimental validation framing (modelled on Ou et al. 2020, P10)

Variant C frames Paper 2 as the experimental test of what Gomaa et al. established virtually. Gomaa et al. enter in the second paragraph of Section 1. The literature review then asks what existing work offers for stability monitoring and adaptive intervention in experiments, and it closes with two experimental questions. Section 1.2 answers them in the same order.

---

## Abstract

Hybrid simulation tests physically the components that are difficult to model, so a specimen that degrades during loading can change the dynamics of the outer controller loop that imposes the computed displacements. Virtual hybrid simulations showed that specimen stiffness loss amplifies the gain of this loop and reduces its normalized coprime factor (NCF) margin, but these findings remain unverified experimentally. This study verifies the mechanism experimentally and implements the NCF online stability indicator (NCF OSI) to drive an adaptive outer controller. The plant of an anchored steel column is identified before and after anchorage damage with the same outer controller. A 25% stiffness loss raises the loop gain about 2.4 times with little phase change, which confirms gain amplification rather than added delay, and the NCF margin falls from 0.59 to 0.34, below the 0.4 guideline. During loading, the indicator estimates this margin from the reference and measured actuator displacements without an online stiffness estimate, and an adaptive factor scales the outer controller output to keep it near a target. After calibration in numerical cases with a known margin, physical hybrid simulations of a three-story steel frame compare a fixed and the adaptive outer controller. The test with the fixed outer controller was stopped at about 4.7 s by a growing oscillation, whereas the adaptive test completed the planned loading with the adaptive factor between 0.24 and 1.0. Its floor responses agree with a calibrated reference frame with RMS errors of about 14%. The outer controller loop can therefore be monitored and adapted from measured displacements as the specimen degrades.

---

## 1 Introduction

Hybrid simulation evaluates the seismic response of a structure by testing part of it physically while the rest is computed numerically. Ou et al. {citet:ou2020} noted that the components tested physically are those expected to be significantly nonlinear or difficult to model accurately. In the displacement-controlled arrangement presented by Silva et al. {citet:silva}, a transfer system imposes the computed interface displacement on the specimen, and the measured force returns to the numerical substructure. The transfer system comprises an inner-loop controller, a servo-valve and a hydraulic actuator, and Dyke et al. {citet:dyke} showed that its dynamics couple with those of the specimen through control–structure interaction. An outer controller corrects the remaining displacement error by commanding the transfer system and specimen, which together form the plant of the outer controller loop. The specimen is therefore part of this loop, so the behavior that motivates its physical testing also changes the dynamics that the outer controller must stabilize.

When the specimen degrades during loading, this change can destabilize the experiment. Gálmez and Fermandois {citet:galmez} noted that instability produces excessive displacements that can damage the specimen or the laboratory equipment. Ahmadizadeh and Mosqueda {citet:ahmadizadeh2009eei} added that repeating a hybrid simulation can be costly when the specimen is damaged. Gomaa et al. {citet:gomaa} identified how degradation threatens the outer controller loop in particular. As the specimen loses stiffness, the same control action produces a larger response, which amplifies the loop gain and reduces its robustness. To track this loss, Gomaa et al. {citet:gomaa} proposed the normalized coprime factor online stability indicator (NCF OSI), which evaluates the margin of the loop while retaining separate plant and controller factors. The indicator updated a parametric plant model with an online stiffness estimate and guided switching from a high-performance to a high-robustness controller. These results were obtained in virtual hybrid simulations with a numerically modeled degrading specimen.

A physical experiment tests these results under actual damage rather than a prescribed degradation model, so the change in the outer controller loop must be shown in measured data. The margin must also be inferred from measured signals, because Silva et al. {citet:silva} explained that the complete-structure response is generally unavailable during an experiment. An intervention is then needed that keeps the loop stable without ending the planned loading. The following review examines what existing analyses, indicators and controllers provide toward these needs.

### 1.1 Literature review

Analyses performed before loading predict whether a chosen configuration is stable. Wallace et al. {citet:wallace2005stability} represented delayed force feedback with delay differential equations to determine critical delays, and assessed compensation experimentally. Maghareh et al. {citet:maghareh2014switch} developed stability-boundary diagrams that relate the tolerable delay to the partitioned structural properties, with numerical and physical verification. Maghareh et al. {citet:maghareh2017psi} then extended predictive stability assessment to linear systems with multiple degrees of freedom. Gao and You {citet:gao2019stability} proposed a generalized equation of motion that accounts for delay and amplitude errors to predict the stability limit. These analyses guide the choice of a stable configuration, mostly through its tolerable delay, before the test begins. They do not supply an online margin of the outer controller loop as the specimen changes. Gomaa et al. {citet:gomaa} also found, in their degradation example, that the delay margin did not indicate the low robustness against gain amplification.

Indicators evaluated during loading follow the running test instead. Guo et al. {citet:guo2014fei} proposed a frequency-domain index of actuator tracking. Ahmadizadeh and Mosqueda {citet:ahmadizadeh2009eei} introduced an energy error indicator that combines measured specimen work with numerical energy terms, and evaluated it in nonlinear virtual studies and physical test records. Gálmez and Fermandois {citet:galmez} proposed a stability warning indicator that compares the work of the feedback force with the energy dissipated by the numerical substructure. Their linear virtual studies showed warnings before large displacements developed. These indicators rely on measured signals and need no complete-structure response. In their demonstrations, however, a warning informs the decision to stop the test, and the indicator does not update the controller.

Updating the command from online measurements is a second use of these signals. Chae et al. {citet:chae2013} developed an adaptive time-series compensator, and Calayir et al. {citet:calayir} updated discrete feedforward coefficients by online least squares in a virtual multi-axial benchmark. Ning et al. {citet:ning2020} updated discrete plant coefficients with a Kalman filter, Ruiz and Song {citet:ruiz2024} combined inverse-dynamics compensation with extended and unscented Kalman filters, and Tsokanas et al. {citet:tsokanas2022} adapted a model-predictive controller through online plant identification. Chen et al. {citet:chen2015} demonstrated adaptive compensation physically in hybrid tests with a full-scale magnetorheological damper. Aguila et al. {citet:aguila} applied the conditional adaptation proposed by Palacio-Betancur and Gutierrez Soto {citet:palacio2019} to coupled translation and rotation, restricting updates to improve tracking when the noise-to-signal ratio is high. These methods adapt the command to improve tracking, and their reported formulations do not regulate an online estimate of the outer controller loop margin.

Other frameworks intervene on the stability of the test itself. Maghareh et al. {citet:maghareh2020srcsys} proposed a self-tuning robust control system for nonlinear hybrid simulation. In REFORM, Maghareh et al. {citet:maghareh} combined such control with particle-filter updating of the specimen model, and decoupled the substructures when the compact tracking error crossed a negative run-time stability threshold. Its virtual evaluation included a 50% loss of specimen stiffness. Peiris et al. {citet:peiris} added variable virtual damping in the numerical substructure to ensure stability alongside adaptive feedforward filtering, and tested a stiffening spring physically. Bartl et al. {citet:bartl2020} used power-flow supervision to adjust adaptive feedforward filters and stabilized physical tests with a nonlinear spring while the adaptation continued. Chen et al. {citet:chen} designed a fixed H∞ controller offline from delay and amplitude criteria and applied it in physical tests with nonlinear viscous dampers. These interventions are guided by delay, tracking error or power flow, or are fixed before the test. Their physical demonstrations use stiffening or nonlinear devices rather than a specimen that degrades during loading.

Among the studies reviewed, online estimation of the outer controller loop margin coupled to controller adaptation has not been verified experimentally while a physical specimen loses stiffness. Gomaa et al. {citet:gomaa} established the mechanism and the indicator in virtual hybrid simulations, which leaves two experimental questions. First, does the stiffness loss of a physical specimen amplify the gain of the outer controller loop as the virtual tests predicted? Second, can the NCF margin be estimated during loading from measured signals and used to adapt the outer controller, so that the planned loading is completed as the specimen degrades?

### 1.2 Scope and objectives

This study verifies experimentally the online estimation of the outer controller loop margin coupled to controller adaptation, with a steel column specimen that loses stiffness through anchorage damage. It answers the two questions through three contributions.

1. **Physical verification of gain amplification.** Gomaa et al. {citet:gomaa} showed the mechanism with a numerically modeled degrading specimen. Here the loop change is measured by identifying the plant before and after physical anchorage damage with the same outer controller.
2. **NCF OSI implemented from measured displacements.** Instead of updating a parametric plant model with an online stiffness estimate, the indicator estimates the outer controller loop from the reference and measured actuator displacements.
3. **Continuous adaptive controller.** Instead of switching between two controllers, the indicator drives the adaptive factor λ, which scales the outer controller output to keep the margin near a target while retaining tracking performance.

After calibration in numerical cases with a known margin, physical hybrid simulations of a three-story steel frame compare a fixed and the adaptive outer controller, and the completed test is compared with a calibrated reference frame. Section 2 presents the experimental setup and the effect of degradation on stability. Section 3 develops and calibrates the NCF OSI framework, and Section 4 reports the hybrid simulations and the reference comparison. Appendix A states the assumptions and limitations.

---

## 2. Paragraph outline

| ¶ | Reader question | Closing limitation or hand-off | How the next opening answers it |
|---|---|---|---|
| Abstract | What is verified, what is implemented, and what did the tests show? | Significance: the loop can be monitored and adapted from measured displacements as the specimen degrades. | — |
| 1-P1 | Why is a specimen tested physically, and how does it enter the control of the test? | The specimen is part of the outer controller loop, so its behavior changes the dynamics the controller must stabilize. | "When the specimen degrades during loading, this change can destabilize the experiment." |
| 1-P2 | Why does degradation matter, and what has been shown about it? | Gomaa et al. showed the mechanism and the NCF OSI in virtual hybrid simulations with a numerical specimen. | "A physical experiment tests these results under actual damage rather than a prescribed degradation model …" |
| 1-P3 | What does a physical verification require? | Measured evidence of the loop change, a margin inferred from measured signals (Silva et al.: no complete-structure response during a test), and an intervention that does not end the loading. Hand-off: "The following review examines what existing analyses, indicators and controllers provide toward these needs." | 1.1 opens with analyses performed before loading, the first candidate source of a stability assessment. |
| 1.1-L1 | Can predictive analyses supply the margin? | They act before loading, mostly through delay, give no online outer-loop margin, and the delay margin missed gain amplification in Gomaa et al.'s example. | "Indicators evaluated during loading follow the running test instead." |
| 1.1-L2 | Do online indicators close the gap? | They warn and inform a decision to stop, and do not update the controller. | "Updating the command from online measurements is a second use of these signals." |
| 1.1-L3 | Do adaptive methods supply the missing intervention? | They adapt for tracking and do not regulate an online outer-loop margin. The noise-to-signal point stays attributed to Aguila et al. | "Other frameworks intervene on the stability of the test itself." |
| 1.1-L4 | Do stability-directed interventions cover a degrading specimen? | Guided by delay, tracking error or power flow, or fixed offline, and physically shown on stiffening or nonlinear devices, not on a specimen degrading during loading. | The gap paragraph combines the axes from L1–L4 into one scoped statement. |
| 1.1-Gap | What exactly remains unverified? | Two experimental questions: (1) gain amplification in a physical specimen, (2) online margin estimation from measured signals driving adaptation to complete the test. | 1.2 opens with the gap's own wording and answers the questions in order. |
| 1.2-P1 | What does this study contribute? | Three contributions as contrasts with Gomaa et al.: physical verification, measured-displacement OSI, continuous λ instead of switching. | Tests sentence and roadmap follow. |
| 1.2-P2 | How is it evaluated and where? | Roadmap to Sections 2–4 and Appendix A. | Section 2. |

Mapping of the two questions to the contributions: question 1 → contribution 1 (Section 2.3). Question 2 → contributions 2 and 3 (Sections 3 and 4).

---

## 3. Citations dropped or added

**Added**
- `ou2020` (Ou et al. 2020): supports that physically tested components are those expected to be significantly nonlinear or difficult to model (ledger Item 1). Also the structural model for this variant.
- `bartl2020` (Bartl et al. 2020): the closest physical competitor, with power-flow supervision adjusting adaptive feedforward filters on a nonlinear spring. Placed in L4 to bound the gap.
- `maghareh2020srcsys` (Maghareh, Dyke and Silva 2020): cited for its broad aim only (self-tuning robust control system for nonlinear hybrid simulation), as the ledger allows from the abstract.

**Dropped**
- `condori` (Condori Uribe et al.): its benchmark extension to coupled translation and rotation concerns accuracy assessment against a numerical reference. The new framing does not need it, because the point that a complete-structure reference is unavailable during the test rests on Silva et al. alone.

**Kept with narrowed attribution**
- `palacio2019` now has only "proposed the conditional adaptation", and the noise-to-signal point is attributed to Aguila et al. (ledger Item 5).
- `chae2013` and `chen2015` keep only their broad aims and the physical MR-damper scope, both of which the abstracts support.
- `maghareh` (REFORM) gets credit for its self-tuning robust control and particle-filter updating. Decoupling is triggered by the negative run-time stability threshold on the compact tracking error.

Total distinct references: 24 (21 retained from v179 plus 3 added).

---

## 4. Duplicates with Section 2.1 and the start of Section 3

Candidates for later trimming:

- **Section 2.1, ¶1:** "Such instability creates safety hazards for laboratory personnel and can also damage the specimen and expensive equipment such as the actuator and servo-valve." This duplicates 1-P2 (Gálmez and Fermandois). The next sentence, "Because the specimen may already be damaged, the test must be repeated with a new specimen.", is also the over-claim the ledger rejects. It should be softened to the Ahmadizadeh and Mosqueda scope or removed.
- **Section 2.1, ¶2:** "Gomaa et al. [22] showed that specimen degradation can cause this instability … As the specimen degrades, its stiffness decreases and the same controller produces a larger response. This results in gain amplification in the outer controller loop … so Gomaa et al. [22] proposed the NCF online stability indicator (NCF OSI) based on the NCF margin." This repeats 1-P2 almost entirely. Section 2.1 could keep one sentence that links back to Section 1 and then go straight to "this section examines whether the same mechanism appears in a physical experiment".
- **Section 2.1, ¶2, last sentence:** "However, that finding was obtained from a virtual hybrid simulation …" duplicates the end of 1-P2 and question 1.
- **Section 3, opening ¶:** "The NCF OSI introduced in Section 2.1 …" would now point to Section 1, so the cross-reference needs updating. "This study extends the analytical results to experimental implementation …" and "an adaptive controller that scales the outer controller output according to the estimated indicator" repeat contributions 2 and 3 of 1.2.
- **Section 3.1, ¶2:** "The plant comprises the specimen of stiffness k and the transfer system, which includes the inner-loop controller, servo-valve, and actuator. The control–structure interaction discussed by Dyke et al. [2] …" This repeats the transfer-system inventory and the Dyke et al. attribution from 1-P1. It can stay because Figure 4 needs it, but it could be shortened.
