# Checked: Section 1.1, literature paragraph 2, with the delay limitation (independent checker)

## Failures found

1. **False cause (step 7), S8:** "These displacements resulted from instability caused by delay, **so** instability arising from gain amplification was not examined." The delay origin of the displacements does not cause gain amplification to go unexamined. The study design does. "So" reads as if delay instability prevented the examination. The true relation is a contrast between the examined case (delay) and the unexamined case (gain amplification). Fix: "so" → "whereas".

No other failures. Checks that passed:

- **Facts.** S8 says what caused the instability, not how the transfer system was modeled. This holds for both Gálmez and Fermandois studies (§4.1 constant delay above the 8.5 ms critical delay, §4.2 delay left uncompensated by the adaptive compensator). The sentence makes no claim that the indicator relies on a delay model.
- **Ahmadizadeh and Mosqueda.** S8 opens with "These displacements", which can refer only to the warnings and large displacements in S7 (Gálmez and Fermandois's linear virtual studies). The delay-caused-instability claim therefore does not extend to the energy error indicator, which measures accumulated errors.
- **Hedge.** The draft says "was not examined" and nowhere says "cannot detect" or "might not catch".
- **Exit.** S9 ends with "… informing the decision to stop the test instead of updating the controller". It hands off to paragraph 3's "Updates driven by measured signals …".
- **Antecedents.** "These displacements" refers to "large displacements" (S7). "the delay-induced instabilities" refers to "instability caused by delay" (S8). "warnings" refers to "issued warnings" (S7).
- **Rules.** No semicolons, "whose", "ideally" or "Moreover". The longest sentence is 23 words (S9).
- **Gain amplification.** The Introduction already uses the term for degradation ("As the specimen degrades, its stiffness decreases … This results in gain amplification in the outer controller loop"), so the term needs no gloss here.

## Revised paragraph

As the specimen response evolves, online indicators can be used to monitor the experiment. Ahmadizadeh and Mosqueda [11] introduced an energy error indicator that combines measured specimen work with numerical energy terms. They evaluated this indicator in nonlinear virtual studies and using records from physical tests. A similar energy comparison underlies the stability warning indicator proposed by Gálmez and Fermandois [17]. This indicator compares the work of the feedback force with the energy dissipated by the numerical substructure. Both indicators rely on measured signals and can be evaluated without the complete-structure response. In linear virtual studies, the stability warning indicator issued warnings before large displacements developed. These displacements resulted from instability caused by delay, whereas instability arising from gain amplification was not examined. For the delay-induced instabilities, the role of warnings was limited to informing the decision to stop the test instead of updating the controller.

Change from the drafter's version: "so" → "whereas" in S8 (17 words). All other wording is the drafter's.

## Link table (rebuilt for the revision)

| Pair | Relation | Words that carry it | Pass |
|---|---|---|---|
| Entry: P1 last → S1 | answers the open point (online, as the response evolves) | "As the specimen response evolves, online indicators" picks up "online stability margin … as the specimen response evolves" | yes |
| S1 → S2 | for example (first indicator) | "online indicators" → "an energy error indicator" | yes |
| S2 → S3 | then (how it was evaluated) | "They evaluated this indicator" | yes |
| S3 → S4 | built on the same idea (lineage) | "A similar energy comparison underlies" | yes |
| S4 → S5 | which means (what the comparison is) | "This indicator compares …" | yes |
| S5 → S6 | which means (what both comparisons share, so both run online) | "Both indicators rely on measured signals" | yes |
| S6 → S7 | for example (what the online indicator delivered) | "the stability warning indicator issued warnings" | yes |
| S7 → S8 | but (the limit of that evidence) | "These displacements resulted from instability caused by delay" | yes |
| S8 internal | contrast: examined cause against unexamined cause | "caused by delay, whereas … gain amplification was not examined" | yes |
| S8 → S9 | narrowing to the examined cases (what warnings did there) | "For the delay-induced instabilities" picks up "instability caused by delay" | yes |
| Exit: S9 → P3 | handoff: warnings stopped the test, and P3 turns to updates during the test | "instead of updating the controller" → "Updates driven by measured signals …" | yes |

Swap test: S7/S8 and S8/S9 cannot swap, because "These displacements" needs S7 and "the delay-induced instabilities" needs S8.

### Claims against the brief's facts

| Claim | Brief fact | Pass |
|---|---|---|
| The displacements in the linear virtual studies came from delay-caused instability | §4.1 constant delay above the critical delay. §4.2 delay left uncompensated. Both were caused by delay. | yes |
| Gain amplification "was not examined" | No reported study tested the indicators against gain amplification. Stated as untested. | yes |
| The delay claim covers only Gálmez and Fermandois | S8 is tied to S7 by "These displacements" | yes |
| Pure time delay model not claimed | S8 names the cause of instability, not a transfer-system model | yes |
| Warnings informed only the stop decision | Approved base-text claim. Ending restored. | yes |
