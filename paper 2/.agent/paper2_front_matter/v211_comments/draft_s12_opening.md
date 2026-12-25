# Draft: Section 1.2 opening (two sentences)

## Reader question
Having just read the two questions, the reader asks: on what physical specimen are they tested, and what does this paper contribute toward each answer?

## Proposition chain
1. The physical specimen used to answer the questions is a steel column that loses lateral stiffness as its anchorage to a concrete block is damaged. (Entry relation to the preceding paragraph: purpose, "to answer these questions". The specimen is a design choice made for the two questions.)
2. The answers rest on three contributions, one for the first question and two for the second. (Relation: then, the answers obtained with this specimen are broken into contributions.)
3. The two for the second question depart from the virtual implementation of Gomaa et al. [12]. (Relation: which means, it specifies what the second-question contributions change. Merged into proposition 2 as a restrictive clause, because on its own it would only elaborate.)
4. Exit: the numbered list states the three contributions, and items 2 and 3 open with "Instead of ...", which needs the Gomaa et al. antecedent given in proposition 3.

## Final sentences
To answer these questions, the physical specimen is a steel column that loses lateral stiffness as its anchorage to a concrete block is damaged. The answers rest on three contributions, one for the first question and two for the second that depart from the virtual implementation of Gomaa et al. [12].

Word counts: sentence 1, 24 words. Sentence 2, 24 words (counting "et al." as one token, excluding [12]).

## Link table

| Pair | Relation | Words that carry it |
|---|---|---|
| Entry: "...Second, can the NCF margin be estimated online ... with good tracking?" → S1 | Purpose (design choice serving the questions) | "To answer these questions" picks up both questions. New information at the end: steel column, anchorage to a concrete block, stiffness loss through damage. |
| S1 → S2 | Then (the answers obtained with this specimen consist of contributions) | "these questions" (S1) → "The answers" (S2). S2 cannot swap with S1 because "The answers" needs the purpose clause of S1. |
| Within S2: "two for the second" → "that depart from the virtual implementation of Gomaa et al. [12]" | Which means (specifies how those two contributions differ) | Restrictive "that" attaches to "two for the second". |
| Exit: S2 → list item 1 "Physical verification of gain amplification ..." | Hand-off: S2 announces three contributions, the list states them in the announced order (1 for the first question, 2 and 3 for the second). | "three contributions, one for the first question and two for the second". Gomaa et al. [12] gives the antecedent for "Instead of updating a parametric plant model ..." (item 2) and "Instead of switching between two controllers" (item 3). |

## Claims about later text checked against the brief

| Claim | What the brief says |
|---|---|
| Specimen is a steel column whose lateral stiffness drops as its anchorage to a concrete block is damaged | Facts: steel column anchored to a concrete block, loses lateral stiffness through anchorage damage (7.20 to 5.38 MN/m). |
| One contribution answers the first question, two answer the second | Facts: contribution 1 answers the first question, contributions 2 and 3 answer the second. |
| The two second-question contributions depart from the virtual implementation of Gomaa et al. [12] | Facts: contributions 2 and 3 differ from Gomaa et al.'s virtual implementation (stiffness-estimate plant update and controller switching). The reference adds this difference and does not repeat "extends the virtual results". |

## Removed restatements
- "This study answers both questions experimentally" (restated "verifies ... in physical hybrid simulation by addressing two questions") → replaced by a purpose clause that carries the new specimen information.
- "extending the virtual results of Gomaa et al. [12]" (restated "verifies these virtual findings") → replaced by what the two second-question contributions change relative to that virtual implementation.

## Rule checks
No semicolons, no "whose", "describe", "Moreover" or "ideally". Uses "specimen". Both sentences at or below 25 words. Causal words: none. The only relation word "To" expresses purpose for a design choice (protocol step 7).
