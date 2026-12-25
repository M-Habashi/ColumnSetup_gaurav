# Brief: literature paragraph 1 (pretest stability predictions), add Tang, Zhou, Huang (against v217)

## Current paragraph (v217)
One step toward stable loading is to predict whether the chosen configuration will be stable before the experiment begins. Wallace et al. [5] modeled delayed force feedback with delay differential equations to determine critical delays and assessed compensation experimentally. Maghareh et al. [6] used numerically and physically verified stability-boundary diagrams to relate the critical delay to the properties of the partitioned structure. Maghareh et al. [7] extended predictive stability assessment to linear systems with multiple degrees of freedom. For such systems, Gao and You [8] proposed a hybrid-system equation of motion that accounts for both amplitude and delay errors. Across these studies, the transfer system dynamics were represented by a lumped pure time delay, with an additional amplitude error in Gao and You's model. These analyses guide the selection of a stable configuration primarily through its critical delay. The online stability margin of the outer controller loop as the specimen response evolves remains outside the scope of these pretest predictions.

## Task
Add three works from Paper 1 (Gomaa et al.) Table 1 to this paragraph. Keep every existing fact. Write citations as "Author et al. [X]" placeholders: [Tang], [Zhou], [Huang].

## Facts you may use (from Paper 1, treated as correct; add nothing beyond these)
- Huang et al. [Huang]: stability analysis of real-time hybrid simulation under coupled actuator delay and nonlinear behavior (paper title). Paper 1 classes it as delay-margin based with a pure time-delay representation of the transfer system. It belongs with the pure-delay group.
- Tang et al. [Tang] (2018): a gain-margin-based stability boundary predictor that accounts for high-order servo-hydraulic transfer system dynamics with simultaneously varying magnitude and phase. Showed the pure-delay assumption has a low-frequency validity limit. Validated experimentally on a shaking-table test.
- Zhou et al. [Zhou] (2023): a relative stability indicator based on two robustness measures, critical delay (phase tolerance) and critical gain. Validated by numerical and physical single-degree-of-freedom tests.
- Limitation shared by Tang and Zhou (Paper 1): the physical substructure parameters are not constant during the experiment, yet the indicators are evaluated from a pre-identified loop model and are not updated online as the dynamics evolve. All these studies assess the numerical substructure loop, not the outer controller loop.

## Intended flow
Pretest prediction purpose -> pure-delay studies (Wallace, Maghareh x2, Gao and You, Huang) -> sentence that they lumped the transfer system as a pure delay -> Tang and Zhou go beyond the pure delay with higher-fidelity transfer system dynamics and gain -> shared limitation: pre-identified model, not updated online -> closing sentence: the online margin of the outer controller loop as the specimen response evolves stays outside these pretest predictions (this closing hands off to paragraph 2, which opens "As the specimen response evolves, online indicators can be used to monitor the experiment.").
The sentence "These analyses guide the selection of a stable configuration primarily through its critical delay." is no longer true for Tang and Zhou. Revise or drop it.

## Rules
No semicolons. Each sentence 25 words or fewer. Avoid "describe", "Moreover", "Furthermore", "ideally", "whose". Use "hybrid simulation", "specimen", "transfer system", "outer controller loop", "numerical substructure loop". Paragraph at most about 11 sentences. Link sentences with transitions, not a parallel list.
