# Draft: Section 1.1, literature paragraph 2, with the delay limitation (drafter)

## Reader question

After learning that pretest predictions rest on a critical delay and miss the online margin of the outer controller loop, what do online indicators provide during the test, and what do they not cover?

## Proposition chain

1. Online indicators can monitor the experiment as the specimen response evolves. (entry: picks up "as the specimen response evolves" and "online" from the last sentence of paragraph 1)
2. Ahmadizadeh and Mosqueda [11] introduced an energy error indicator combining measured specimen work with numerical energy terms. (for example: a first indicator of proposition 1)
3. They evaluated it in nonlinear virtual studies and with physical test records. (then: how this indicator was evaluated)
4. A similar energy comparison underlies the stability warning indicator of Gálmez and Fermandois [17]. (built on the same idea: "A similar energy comparison")
5. This indicator compares the work of the feedback force with the energy dissipated by the numerical substructure. (which means: what the comparison is)
6. Both indicators rely on measured signals and need no complete-structure response. (therefore: what the two comparisons share, which is what makes them usable online)
7. In linear virtual studies, the stability warning indicator warned before large displacements developed. (for example: what the indicator delivered)
8. NEW. These displacements came from instability caused by delay, so instability arising from gain amplification was not examined. (but / which means: the limit of that evidence)
9. For these delay-induced instabilities, the warnings only informed the decision to stop the test instead of updating the controller. (narrowing to the examined cases: the second limit; exit to paragraph 3 through "updating the controller")

## Final paragraph

As the specimen response evolves, online indicators can be used to monitor the experiment. Ahmadizadeh and Mosqueda [11] introduced an energy error indicator that combines measured specimen work with numerical energy terms. They evaluated this indicator in nonlinear virtual studies and using records from physical tests. A similar energy comparison underlies the stability warning indicator proposed by Gálmez and Fermandois [17]. This indicator compares the work of the feedback force with the energy dissipated by the numerical substructure. Both indicators rely on measured signals and can be evaluated without the complete-structure response. In linear virtual studies, the stability warning indicator issued warnings before large displacements developed. These displacements resulted from instability caused by delay, so instability arising from gain amplification was not examined. For the delay-induced instabilities, the role of warnings was limited to informing the decision to stop the test instead of updating the controller.

### Changes from the approved base text (Sol 6.2)

- Inserted after the seventh sentence: "These displacements resulted from instability caused by delay, so instability arising from gain amplification was not examined." (17 words)
- Last sentence: "In the reported demonstrations," → "For the delay-induced instabilities," and restored ending "… instead of updating the controller." (22 words)
- All other sentences unchanged.

## Link table

| Pair | Relation | Words that carry it |
|---|---|---|
| Entry: P1 last sentence → S1 | picks up the open point (online margin as the response evolves) | "As the specimen response evolves, online …" |
| S1 → S2 | for example (first indicator) | "online indicators" → "an energy error indicator" |
| S2 → S3 | then (its evaluation) | "They evaluated this indicator" |
| S3 → S4 | built on the same idea | "A similar energy comparison underlies" |
| S4 → S5 | which means (content of the comparison) | "This indicator compares …" |
| S5 → S6 | therefore (shared property of the two comparisons) | "Both indicators rely on measured signals" |
| S6 → S7 | for example (what the stability warning indicator delivered) | "the stability warning indicator issued warnings" |
| S7 → S8 | but (limit of that evidence); given "large displacements" opens S8 | "These displacements resulted from instability caused by delay, so …" |
| S8 internal | so: all examined instabilities were delay-caused, which logically means none arose from gain amplification (true logical consequence, not a design choice as cause) | "caused by delay, so … was not examined" |
| S8 → S9 | narrowing to the examined cases (second limit) | "For the delay-induced instabilities" picks up "instability caused by delay" |
| Exit: S9 → P3 | contrast handoff: warnings stopped the test, paragraph 3 turns to updates during the test | "instead of updating the controller" → "Updates driven by measured signals …" |

Swap test: S8 and S9 cannot swap, because S9's opening "the delay-induced instabilities" needs S8 for its antecedent. S7 and S8 cannot swap, because "These displacements" needs S7.

### Claims checked against the brief's facts

| Claim | Brief fact |
|---|---|
| Displacements in the linear virtual studies came from delay-caused instability | §4.1: constant delay of 9 ms above the 8.5 ms critical delay. §4.2: delay left uncompensated by the adaptive compensator. Both delay-caused. |
| Transfer system not described as a pure time delay | Avoided. The sentence names the cause of instability (delay), not the model. |
| Indicator not said to rely on a delay model | Avoided. S6 retains "rely on measured signals". |
| Gain amplification "was not examined", not "cannot detect" | Used "was not examined". |
| Limitation scoped to the stability warning indicator studies | S8 is tied to S7 ("These displacements"). Ahmadizadeh and Mosqueda's indicator measures accumulated errors, so no instability-cause claim is made for it. |
| Ending restored | "… informing the decision to stop the test instead of updating the controller." |

Rule checks: no semicolons, no "whose", "ideally" or "Moreover". Longest sentence 22 words. "Gain amplification", "outer controller loop", "transfer system", "specimen" terminology unchanged.

Note for the manager: a gloss such as "as specimen degradation can produce" after "gain amplification" was left out to keep the change minimal. Add it only if the Introduction does not already tie gain amplification to degradation (Gomaa et al. [12]).
