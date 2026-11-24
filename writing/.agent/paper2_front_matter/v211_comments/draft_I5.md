# Draft I5 (drafter, v211 comment fix)

## Revised paragraph I5

In a physical hybrid simulation, however, no numerical model prescribes the degradation of the specimen. The effect of this degradation on the outer controller loop is therefore highly uncertain during the experiment. This uncertainty means that safety requires keeping the loop stable based on the response measured as the test proceeds. When the loop is kept stable without ending the planned loading, hybrid simulation can test more complex, highly nonlinear and degrading specimens. The following review examines what existing analyses, indicators and controllers provide toward these needs.

(Last sentence protected, kept verbatim.)

## Reader question

After learning that the NCF OSI results came from virtual hybrid simulations with a numerical specimen, the reader asks: what does a hybrid simulation with a physical, degrading specimen need from stability methods, and why do these needs matter?

## Proposition chain

1. In a physical hybrid simulation, no numerical model prescribes the specimen degradation. (entry, **but**: contrasts I4's numerical specimen)
2. **Therefore**, the effect of this degradation on the outer controller loop is highly uncertain during the experiment.
3. **Which means** safety requires keeping the loop stable based on the response measured during the test (need 1: safety through stability).
4. **Then** (condition and consequence): when the loop is kept stable without ending the planned loading, hybrid simulation can test more complex, highly nonlinear and degrading specimens (need 2: more complex experiments).
5. **Then** (step, roadmap): the review examines what existing analyses, indicators and controllers provide toward these needs (protected).

## Link table

| Pair | Relation | Words that carry it |
| --- | --- | --- |
| Entry: I4 last sentence → S1 | but (contrast) | I4 "virtual hybrid simulations, in which a numerical model represents the degrading specimen" → S1 "In a physical hybrid simulation, however, no numerical model prescribes the degradation" |
| S1 → S2 | therefore (true cause: degradation that is not prescribed has an uncertain effect) | "The effect of this degradation ... is therefore highly uncertain" (antecedent of "this degradation" = "the degradation of the specimen" in S1) |
| S2 → S3 | which means | "This uncertainty means that" (antecedent = "highly uncertain" in S2). The uncertainty is the real reason stability cannot be settled before loading and must rest on the measured response. Safety depends on stability because instability can damage the specimen and equipment (I4). |
| S3 → S4 | then (condition and consequence) | "When the loop is kept stable" picks up S3 "keeping the loop stable" and adds the new condition "without ending the planned loading" and the consequence "can test more complex, highly nonlinear and degrading specimens" |
| S4 → S5 | then (roadmap) | "these needs" refers to safety through stability (S3) and testing more complex, highly nonlinear and degrading specimens (S4) |
| Exit: S5 → Section 1.1 | then (first step of the announced review) | S5 names "analyses, indicators and controllers" in order. Section 1.1 opens with the first of these: "Analyses performed before loading predict whether a chosen configuration is stable." |

Swap test: S2 needs "this degradation" from S1, S3 needs "This uncertainty" from S2, S4 needs "the loop is kept stable" from S3, and S5 needs both needs stated. No adjacent pair can trade places.

Causal words: the only "therefore" (S2) links unprescribed degradation to an uncertain effect on the loop, which is the real cause. "means that" (S3) links the uncertainty to the need to base stability on the measured response. No design choice is stated as a cause.

## Claims about later text

| Claim in I5 | What the brief says follows |
| --- | --- |
| "The following review examines what existing analyses, indicators and controllers provide toward these needs." | Section 1.1 reviews pre-loading analyses (guide a stable configuration, no online margin), online indicators (warn or inform stopping), adaptive compensation (targets tracking) and stability-directed interventions (not tested with a degrading physical specimen). Each group is assessed against keeping the loop stable during the test without ending it. Matches. |
| S4 "can test more complex, highly nonlinear and degrading specimens" | Stated as a general capability with "can", not as a finding of this paper. |

No claim about the gap, the physical verification of Gomaa et al. or the paper's own results is made here, as the brief requests.

## Words per sentence

| Sentence | Words |
| --- | --- |
| S1 | 15 |
| S2 | 17 |
| S3 | 19 |
| S4 | 22 |
| S5 (protected) | 14 |

No semicolons, no "whose", no "ideally", no NCF-specific detail, no citation needed.
