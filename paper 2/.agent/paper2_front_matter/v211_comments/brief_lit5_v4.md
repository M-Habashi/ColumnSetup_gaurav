# Brief: Paper 2, Section 1.1 (Literature review), closing paragraph 5

Write ONE paragraph of manuscript prose (about 180-240 words) for a structural engineering journal paper on hybrid simulation. Write your final paragraph, plain text only, to:
writing/.agent/paper2_front_matter/v211_comments/lit5_v4_gemini.txt
Do not edit any other file. Do not edit the manuscript.

## Read first (all under writing/)
- md/paper2.md (system, notation, wording rules)
- md/writing_guide.md and md/dodo-writing-preferences.md (prose rules)
- ref_papers/P01_Gomaa_online_stability/fulltext.txt lines 27-37, 115 and 585 (how Gomaa et al. framed the gap and their novelty)

## What the author wants (from their spoken instructions, paraphrased)
Order of ideas:
1. Open with the gap in the reviewed studies, stated professionally:
   - Pretest (predictive) stability analyses rely on prior knowledge of the system dynamics, so they cannot account for instabilities that arise during the experiment.
   - Online indicators lead to test termination as the intervention, which does not allow the experiment to be completed.
   - Adaptive controllers exist (for example adaptive phase-lead or delay compensators and other adaptive compensation). However, they mainly targeted tracking rather than instabilities that may arise from unexpected events or unmodeled dynamics during the experiment.
   - This matters especially when the numerical or the experimental substructure is nonlinear, because the modes of the structure change during the experiment as the material nonlinearity evolves.
2. Then: "The NCF OSI proposed by Gomaa et al. [12] addresses ..." (use this naming). The NCF margin does not rely only on knowledge of the system dynamics. It can also detect instabilities arising from unmodeled dynamics or unexpected events during the experiment. It gives lead time for controller intervention instead of termination.
3. Then focus on the fact that this paper verifies it experimentally (Gomaa et al. demonstrated it only in virtual hybrid simulations and noted experimental validation was in progress).
4. End with the two questions below, kept essentially as written, because Section 1.2 opens "This study answers both questions experimentally":
   First, does the stiffness loss of a physical specimen amplify the gain of the outer controller loop as the virtual tests predicted? Second, can the NCF margin be estimated online from measured signals to adapt the outer controller, so that the test completes safely with good tracking?

The author rejected these openings as weak: "The reviewed studies predict stability before loading or monitor it to decide whether to stop the test." ("before loading" is unclear, "decide whether to stop" is weak).

## Rules
- No semicolons. No "whose". No "Moreover". No "first"/"never" claims about the literature. Bound the gap to "the reviewed studies".
- Use "hybrid simulation", "outer controller loop", "transfer system", "specimen", "initial". Impersonal voice, no "we".
- Every sentence connects to the previous and the next. Sentences roughly 15-25 words.
- Measured tone toward the literature, positive tone for this work.
- The NCF OSI and Gomaa et al. [12] were already introduced in the introduction (paragraph before 1.1), so do not re-explain what the NCF margin is.

## Preceding paragraph (paragraph 4, unchanged)
Methods that intervene on the stability of the hybrid simulation itself come closer to such regulation. For instance, Maghareh et al. [26] proposed a self-tuning robust control system combining a nonlinear sliding-mode robustness layer with an online adaptation layer. Building on sliding-mode control, Li et al. [27] combined least-squares plant estimation with online updates of the controller gain and boundary-layer thickness. These updates acted on plant parameters and tracking error in virtual hybrid simulations with a 90% loss of specimen stiffness and damping. Turning to power-based stabilization, Peiris et al. [28] added variable virtual damping to the numerical substructure, alongside adaptive feedforward filtering for synchronization. This damping dissipated spurious power detected from the measured force and displacement-derived velocity, maintaining stability in physical tests with a stiffening specimen. With power-flow supervision, Bartl et al. [29] adjusted the adaptive feedforward filters themselves. This supervision stabilized physical tests with a nonlinear spring while the adaptation continued. Chen et al. [30], in contrast, designed a fixed H-infinity controller offline from frequency-domain delay and amplitude criteria. This controller was then tested physically with nonlinear viscous dampers. The physical tests in these three studies, however, did not include a degrading specimen.

## Following paragraph (Section 1.2 opening, unchanged)
This study answers both questions experimentally with a steel column specimen that loses stiffness through anchorage damage. The answers rest on three contributions, one for the first question and two for the second, extending the virtual results of Gomaa et al. [12].

## Earlier literature paragraphs (for reference, do not repeat them)
P1 predictive analyses: Wallace, Maghareh, Gao and You. Transfer system represented by a lumped pure time delay. Guide configuration selection through critical delay before the experiment.
P2 online indicators: Ahmadizadeh and Mosqueda energy error indicator, Galmez and Fermandois stability warning indicator. Warnings informed the decision to stop the test instead of updating the controller. Demonstrations covered delay-caused instability, not gain amplification.
P3 adaptive compensation: Chae, Calayir, Ning, Ruiz and Song, Tsokanas, Aguila, Palacio-Betancur, Chen et al. [25]. Update compensator/plant coefficients for tracking. None monitors the stability margin or adapts to regulate it online.
