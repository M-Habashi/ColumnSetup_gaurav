# Brief: Section 1.1, literature paragraph 2 (online indicators), against v213

## Task
Revise paragraph 2 (base text below, Sol 6.2's rephrasing, already approved by the author) by adding ONE limitation the author requested, and restoring the ending "instead of updating the controller". Keep all other approved wording unless a protocol step forces a minimal change.

## Reader question
After learning that pretest predictions rest on a critical delay and miss the online margin of the outer controller loop, the reader asks: what do online indicators provide during the test, and what do they not cover?

## Preceding paragraph (paragraph 1, final, verbatim)
One step toward stable loading is to predict whether the chosen configuration will be stable before the experiment begins. Wallace et al. [13] modeled delayed force feedback with delay differential equations to determine critical delays and assessed compensation experimentally. Maghareh et al. [14] used numerically and physically verified stability-boundary diagrams to relate the critical delay to the properties of the partitioned structure. Maghareh et al. [15] extended predictive stability assessment to linear systems with multiple degrees of freedom. For such systems, Gao and You [16] proposed a hybrid-system equation of motion that accounts for both amplitude and delay errors. Across these studies, the transfer system dynamics were represented by a lumped pure time delay, with an additional amplitude error in Gao and You's model. These analyses guide the selection of a stable configuration primarily through its critical delay. The online stability margin of the outer controller loop as the specimen response evolves remains outside the scope of these pretest predictions.

## Base text of paragraph 2 (Sol 6.2, approved)
As the specimen response evolves, online indicators can be used to monitor the experiment. Ahmadizadeh and Mosqueda [11] introduced an energy error indicator that combines measured specimen work with numerical energy terms. They evaluated this indicator in nonlinear virtual studies and using records from physical tests. A similar energy comparison underlies the stability warning indicator proposed by Gálmez and Fermandois [17]. This indicator compares the work of the feedback force with the energy dissipated by the numerical substructure. Both indicators rely on measured signals and can be evaluated without the complete-structure response. In linear virtual studies, the stability warning indicator issued warnings before large displacements developed. In the reported demonstrations, the role of warnings was limited to informing the decision to stop the test.

## Following paragraph (paragraph 3, verbatim)
Updates driven by measured signals are the focus of adaptive compensation, which mainly targets tracking. Chae et al. [18] developed an adaptive time-series compensator that updates the coefficients of the system transfer function during the test. Calayir et al. [19] updated discrete feedforward coefficients by online least squares, whereas Ning et al. [20] used a Kalman filter for discrete plant coefficients. ... In the formulations examined here, however, the updates do not regulate an online estimate of the margin of the outer controller loop.

## The author's requested limitation (idea, not wording)
"They modeled the disruption as a pure time delay, which might not catch instabilities that arise from mechanisms equivalent to gain amplification."

## Verified facts (use only these)
- Gálmez and Fermandois [17], linear virtual studies: (§4.1) a constant delay block; instability for τ = 9 ms above the critical delay 8.5 ms. (§4.2) an actuator model from the Silva et al. benchmark with adaptive compensation; instability in the cases with no or slow adaptation came from the delay the compensator left uncompensated. So in BOTH studies the instability was caused by delay. Only §4.1 was a pure time delay, so do NOT say they modeled the transfer system as a pure time delay.
- The indicator itself needs no model of the transfer system or specimen (their conclusion). Do NOT claim the indicator relies on a delay model.
- No reported study tested these indicators against an instability caused by gain amplification (a loss of margin from a change in loop gain, as degradation of the specimen produces, per Gomaa et al. [12] cited in the Introduction). State this as untested, not as a proven failure: "was not examined", not "cannot detect".
- Ahmadizadeh and Mosqueda [11]: their virtual studies represented actuator errors with a simple model (velocity-proportional lag, integer delay, noise). Their indicator measures accumulated errors, not instability specifically.
- Restore the approved ending: "...informing the decision to stop the test instead of updating the controller."

## Protected wording
Keep Sol 6.2's sentences except where the new limitation must be woven in. The last sentence must end with "instead of updating the controller" and hand off to paragraph 3 (updates during the test).

## Rules
No semicolons. Each sentence 25 words or fewer. No "Moreover", "ideally", "whose". "Gain amplification" is the paper's term. Use "outer controller loop", "transfer system", "specimen".
