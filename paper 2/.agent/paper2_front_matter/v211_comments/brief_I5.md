# Manager brief: Paper 2 Introduction paragraph I5 rewrite

Return text only. Do not edit the manuscript.

## Target (current I5, verbatim)
"Verifying these results requires the change in the outer controller loop to be measured on a physical specimen with actual damage. Because this damage is not prescribed, the specimen state is highly uncertain during the experiment. The NCF margin therefore has to be estimated online from the measured response. An intervention based on this estimate is then required to keep the loop stable without ending the planned loading. The following review examines what existing analyses, indicators and controllers provide toward these needs."

## Author instruction (2026-11-18)
"I like the last sentence but the rest of the paragraph should be completely rephrased. It should be more higher level about ensuring SAFETY through stability and allowing more complex and highly nonlinear experiments. These are the needs we want to emphasize."
- Protected: keep the last sentence exactly: "The following review examines what existing analyses, indicators and controllers provide toward these needs." The sentences before it must establish "these needs" clearly (the needs: ensure safety by keeping the outer controller loop stable during the test, and so allow more complex, highly nonlinear and degrading specimens to be tested).
- Higher level than before: no NCF-specific detail, no "verifying these results" opening. The author prefers measured, positive tone, and a sentence that connects to the previous paragraph.

## Preceding paragraph I4 (as revised, verbatim)
"Specimen degradation changes the plant dynamics and may reduce the effectiveness of the controller tuning, leading to instability that can damage the specimen or laboratory equipment. If the experimental substructure has been damaged, repeating a hybrid simulation can be costly [11]. Gomaa et al. [12] demonstrated numerically a possible mechanism by which degradation makes the outer controller loop more susceptible to instability. As the specimen loses stiffness, the same control action produces a larger response, which amplifies the loop gain and reduces its robustness. In their example, however, the delay margin of the loop did not indicate this low robustness against gain amplification. Gomaa et al. [12] therefore proposed the normalized coprime factor online stability indicator (NCF OSI). This indicator evaluates the NCF margin, a robustness margin of the loop that keeps the plant and controller separate. To compute this margin as the specimen degrades, the indicator updated a parametric plant model with an online stiffness estimate. The resulting margin guided switching from a high-performance to a high-robustness controller. These results were obtained in virtual hybrid simulations, in which a numerical model represents the degrading specimen."

## Following text (Section 1.1 Literature review, first paragraph opening, verbatim)
"Analyses performed before loading predict whether a chosen configuration is stable. Wallace et al. [..] represented delayed force feedback with delay differential equations ... These analyses guide the choice of a stable configuration, mostly through its critical delay. They do not supply an online margin of the outer controller loop as the specimen changes." Then: online indicators (warn, inform stopping the test instead of updating the controller), adaptive compensation (targets tracking, not the margin), stability-directed interventions (not tested with a degrading physical specimen). Then the gap paragraph: online estimation of this margin coupled to controller adaptation has not been verified experimentally while a physical specimen loses stiffness; two experimental questions (does physical stiffness loss amplify the loop gain as the virtual tests predicted, and can the NCF margin be estimated online from measured signals to adapt the outer controller so the test completes safely with good tracking).

## Facts the paragraph may use
- Instability endangers personnel, the specimen and equipment, and a damaged specimen makes a repeated test costly (I4).
- In a physical test the damage is not prescribed, so the specimen state is highly uncertain during the experiment, and the stability must be judged from the measured response while the test runs.
- Keeping the loop stable without ending the planned loading lets the test reach the large, nonlinear, degrading response that motivates it.
- The virtual results of Gomaa et al. still need a physical specimen (the gap paragraph states this later, so do not dwell on it here).

## Rules
writing/md/connected_paragraphs.md protocol, writing/md/writing_guide.md, writing/md/paper2.md, writing/md/dodo-writing-preferences.md. No semicolons, no "whose", no "ideally", sentences of 25 words or fewer, no citation needed unless a fact above requires it. Aim for 4-5 sentences including the protected last sentence. Entry must pick up I4's last point (virtual hybrid simulations with a numerical specimen). Do not promise anything the literature review does not show.
