# Literature paragraph 3: Draft B (Antigravity Neon) with council fixes

## Fixes applied
1. S3 "Discrete feedforward coefficients can similarly be updated, as Calayir et al. [19] did by online least squares." -> "Calayir et al. [19] updated discrete feedforward coefficients by online least squares." (Astra, Neon, Opus)
2. S6 deleted "Rather than using such compensation," (unsupported claim, unclear antecedent; all three)
3. S9 "physically in hybrid simulation" -> "in physical hybrid tests" (Astra; restores the baseline's plural tests)
4. S10 "Even so, in the formulations examined here, the updates" -> "In the formulations examined here, however, the updates" (Astra: false implication; Opus: benchmarks use "However")
Not applied: deleting "instead" in S1 (Neon only; Opus credits it as the link to the preceding paragraph).

## Paragraph
Updating the controller from measured signals is instead the focus of adaptive compensation, which mainly targets tracking. For example, Chae et al. [18] developed an adaptive time-series compensator that updates the coefficients of the system transfer function during the test. Calayir et al. [19] updated discrete feedforward coefficients by online least squares. Ning et al. [20], by contrast, used a Kalman filter for discrete plant coefficients. Extended and unscented forms of this filter were combined with inverse-dynamics compensation by Ruiz and Song [21]. Tsokanas et al. [22] adapted a model-predictive controller through online plant identification. Because measurement noise can disturb these online estimates, Aguila et al. [23] restricted the updates when the noise-to-signal ratio is high. This restriction applies the conditional adaptation proposed by Palacio-Betancur and Gutierrez Soto [24] to coupled translation and rotation. Most of these formulations were evaluated virtually, but Chen et al. [25] demonstrated adaptive compensation in physical hybrid tests with a full-scale magnetorheological damper. In the formulations examined here, however, the updates do not regulate an online estimate of the margin of the outer controller loop.
