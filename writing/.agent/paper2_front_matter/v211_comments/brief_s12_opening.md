# Brief: Section 1.2 opening (two sentences), against v217

## Problem
Literature paragraph 5 (final, author-approved) ends: "...This paper therefore verifies these virtual findings in physical hybrid simulation by addressing two questions. First, does the stiffness loss of a physical specimen amplify the gain of the outer controller loop as the virtual tests predicted? Second, can the NCF margin be estimated online from measured signals to adapt the outer controller, so that the test completes safely with good tracking?"

Section 1.2 "Scope and objectives" then opens: "This study answers both questions experimentally with a steel column specimen that loses stiffness through anchorage damage. The answers rest on three contributions, one for the first question and two for the second, extending the virtual results of Gomaa et al. [12]."

"This study answers both questions experimentally" restates the previous sentence ("This paper therefore verifies ... in physical hybrid simulation by addressing two questions"), and "extending the virtual results of Gomaa et al." restates "verifies these virtual findings". Revise ONLY these two sentences so they add new information: the specimen and damage mechanism (scope), then the hand-off into the numbered list of three contributions.

## Following text (verbatim, do not change)
1. Physical verification of gain amplification. The loop change is measured rather than modeled, by identifying the plant before and after anchorage damage with the same outer controller.
2. NCF OSI estimated from measured displacements. Instead of updating a parametric plant model with an online stiffness estimate, the indicator estimates the NCF margin from the reference and measured actuator displacements.
3. Continuous adaptive controller. Instead of switching between two controllers, the indicator drives the adaptive factor λ. This factor scales the outer controller output continuously to keep the margin near a target while retaining as much tracking performance as possible.

## Facts
- Specimen: a steel column anchored to a concrete block. It loses lateral stiffness through anchorage damage (7.20 to 5.38 MN/m, 25%). Do not add numbers unless needed. Single actuator.
- Contribution 1 answers the first question. Contributions 2 and 3 answer the second.
- Contributions 2 and 3 differ from Gomaa et al.'s virtual implementation (stiffness-estimate plant update and controller switching). Keeping a reference to Gomaa et al. is fine if it adds this difference, not if it repeats "extends the virtual results".

## Rules
No semicolons. Each sentence 25 words or fewer. Avoid "describe", "Moreover", "ideally", "whose". Use "hybrid simulation", "specimen", "outer controller loop". Two sentences, at most three.
