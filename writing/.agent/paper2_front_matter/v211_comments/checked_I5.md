# Checker report: Introduction paragraph I5 (v211)

Independent checker. The drafter's link table was not used. No manuscript or guide file was edited.

## Draft under check

S1 "In a physical hybrid simulation, however, no numerical model prescribes the degradation of the specimen."
S2 "The effect of this degradation on the outer controller loop is therefore highly uncertain during the experiment."
S3 "This uncertainty means that safety requires keeping the loop stable based on the response measured as the test proceeds."
S4 "When the loop is kept stable without ending the planned loading, hybrid simulation can test more complex, highly nonlinear and degrading specimens."
S5 (protected) "The following review examines what existing analyses, indicators and controllers provide toward these needs."

Reader question (from I4's last point): the virtual results used a numerical specimen, so what does a physical hybrid simulation of a degrading specimen need?

## New link table (draft)

| Pair | Relation | Carrying words | Verdict |
| --- | --- | --- | --- |
| Entry: I4 last → S1 | contrast (virtual vs physical) | "however", "no numerical model prescribes" answers I4's "a numerical model represents the degrading specimen" | Pass |
| S1 → S2 | therefore (true cause: the degradation is not prescribed, so its effect on the loop cannot be known in advance) | "this degradation", "therefore" | Pass |
| S2 → S3 | "means that" | "This uncertainty means that safety requires …" | **Fail**. Wrong relation (see F1) |
| S3 → S4 | condition | "When the loop is kept stable" repeats S3's "keeping the loop stable" | Weak. The link works, but the second need is stated as a capability, not a need (see F3) |
| Exit: S5 → Section 1.1 | the review starts with the first item S5 lists | "analyses" → "Analyses performed before loading …" | Pass for the handoff. The antecedent of "these needs" fails (see F3) |

Claims checked against what Section 1.1 delivers:

| Claim in I5 | What Section 1.1 shows | Verdict |
| --- | --- | --- |
| Stability must be kept based on the response measured as the test proceeds | Analyses before loading give no online margin of the outer controller loop as the specimen changes | Matches |
| Keeping stability without ending the planned loading | Online indicators warn or inform stopping the test. Adaptive compensation targets tracking. Stability-directed interventions were not tested with a degrading physical specimen | Matches |
| "hybrid simulation can test more complex …" | Stated with "can" as an expected benefit, not as a finding | Pass |

## Failures

**F1. Wrong relation (step 7).** "This uncertainty means that safety requires keeping the loop stable". The uncertainty does not create the need for stability. Instability already threatens the specimen and the laboratory equipment (I4). The uncertainty only means that stability cannot be secured in advance and must be kept based on the response measured during the test. The sentence presents the safety requirement as a consequence of the uncertainty.

**F2. Two relations in one sentence and the safety need buried (step 4, author intent).** S3 carries "means that" and "requires". "safety" sits inside a subordinate clause, and the stress position at the end holds the mechanism, "based on the response measured as the test proceeds". The author asked for this paragraph to emphasize ensuring safety through stability, but the draft does not present safety as the need.

**F3. "these needs" has no clear antecedent naming both needs (step 3, author intent).** Only S3 is phrased as a need ("requires"). S4, "hybrid simulation can test more complex, highly nonlinear and degrading specimens", states a capability, not a need. A reader looking for the plural "these needs" finds one requirement and one benefit. The author's second need, allowing more complex and highly nonlinear experiments, is never named as a need.

No other failures. Every sentence has 25 words or fewer. There are no semicolons, no "ideally", no "whose" and no bare "and" joining two clauses. S1 and S2 pass the swap test because S2 depends on "this degradation". S4 keeps its claim modal ("can"). "more complex" is the author's own wording and is kept.

## Revised paragraph (smallest changes)

S1, S2 and S5 are unchanged. S3 replaces "This uncertainty means that" with a condition and names safety as the first need. S4 names the second need and keeps the draft's "without ending the planned loading" and "more complex, highly nonlinear and degrading specimens".

> In a physical hybrid simulation, however, no numerical model prescribes the degradation of the specimen. The effect of this degradation on the outer controller loop is therefore highly uncertain during the experiment. Under this uncertainty, the first need is to ensure safety by keeping the loop stable based on the response measured as the test proceeds. The second need is to allow more complex, highly nonlinear and degrading specimens to be tested by keeping this stability without ending the planned loading. The following review examines what existing analyses, indicators and controllers provide toward these needs.

## Rebuilt link table (revision)

| Pair | Relation | Carrying words | Verdict |
| --- | --- | --- | --- |
| Entry: I4 last → S1 | contrast | "however", "no numerical model prescribes" against I4's "a numerical model represents the degrading specimen" | Pass |
| S1 → S2 | therefore (true cause) | "this degradation", "therefore" | Pass |
| S2 → S3 | condition: within this uncertainty, safety must come from stability kept on the measured response | "Under this uncertainty" | Pass. Makes no false causal claim. Safety is named as the need, and stability as the means |
| S3 → S4 | extension: the second need builds on the first need's stability and adds that the planned loading must not end | "The second need", "this stability" (antecedent: "keeping the loop stable" in S3) | Pass. The sentences cannot swap because S4 depends on "second" and "this stability" |
| S4 → S5 | "these needs" names both needs | "the first need" (ensure safety), "The second need" (allow more complex, highly nonlinear tests) → "these needs" | Pass |
| Exit: S5 → Section 1.1 | the review begins with the first item S5 lists | "analyses" → "Analyses performed before loading …" | Pass |

Claims against Section 1.1: the measured-response condition in S3 sets up the critique of analyses performed before loading. The "without ending the planned loading" condition in S4 sets up the critique of indicators that inform stopping the test and of controllers that target tracking or were not tested with a degrading physical specimen. Nothing is promised beyond what Section 1.1 reviews. S4 states an aim, not a finding.

Both S3 and S4 use the frame "need is to … by keeping …". This parallel is kept on purpose so that the author's two needs stand out. It is a naming parallel, not a repeated modal, and the S3 → S4 dependence goes through "this stability".

## Words per sentence (revision)

| Sentence | Words |
| --- | --- |
| S1 | 15 |
| S2 | 17 |
| S3 | 24 |
| S4 | 25 |
| S5 (protected) | 14 |
| Total | 95 |
