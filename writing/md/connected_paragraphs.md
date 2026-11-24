# Connected paragraphs: drafting and checking pipeline

Applies automatically to every Paper 2 manuscript draft, revision and comment fix, without being asked. Skip it only when the prompt says "no pipeline". End every reply that used it with the note: "Used the connected-paragraph pipeline. To skip it, say 'no pipeline' in your prompt next time." Tested on 2026-11-04: drafter alone passed 0–4 of 5 independent trials, drafter followed by the independent checker passed 5 of 5, and the rejected list-style draft failed every blind grade.

## Pipeline

1. **Manager brief.** The main agent writes one brief for the drafter. It gives the reader question, the preceding and following paragraphs verbatim, the facts, what each later section actually shows, the known limits (for example, what a test did not show) and the author's protected wording. It never dictates the content of individual sentences.
2. **Drafter.** A Claude Opus subagent reads this file, the brief and the guides, then follows the protocol below.
3. **Independent checker.** A fresh Claude Opus subagent that did not write the draft applies the checker steps below and revises the draft.
4. **Manager review.** The main agent checks the revision against the facts before showing it to the author as a tracked-changes draft.
5. **Benchmark council (introduction and literature).** For introduction and literature paragraphs, the council in [council.md](council.md) rates the reviewed draft against the benchmark papers. Fix the supported findings before showing the draft, and report both ratings.

## Protocol

A paragraph is an argument, not a list of facts. Every sentence must take something the reader already holds and do something with it.

1. **Reader question.** Write the one question this paragraph answers for a reader who has just finished the preceding paragraph.
2. **Proposition chain.** List the propositions in the order the reader needs them. For each one after the first, name its relation to the one before: because, therefore, so (that), but / however, which means, for example, then (a step in a sequence), or to do this (purpose). "Also", "in addition", "another" and parallel listing ("X shows A. Y shows B.") are not relations. If a proposition has no relation to its neighbor, reorder the chain, merge the two, or drop it.
3. **Given before new.** Open each sentence with what the reader got from the previous sentence: the consequence just stated, the concept just introduced, or a pronoun with a clear antecedent. End it with the new information. Repeating a noun alone is not a link. Words such as "this", "these", "the same" and "the first" need an antecedent that the reader has already met.
4. **One relation per sentence.** Keep each sentence at 25 words or fewer. When a sentence carries two relations, split it at the second relation word instead of packing both in.
5. **Entry and exit.** The first sentence picks up the last point of the preceding paragraph or section. The last sentence hands off to the paragraph that immediately follows, by stating why the reader needs what comes next. Do not jump ahead to a later section, and do not close by restating a shared setting ("Both tests use X"). The reason for the handoff must follow from the paragraph's own last proposition. A "because" clause that brings in a new fact, linked only by a repeated noun, fails. When the paragraph opens a section and the next text is a setup subsection, close with a short roadmap that starts from the paragraph's last point and names the subsections in order, for example "Before Sections 4.3 and 4.4 report these tests, Sections 4.1 and 4.2 present …". Do not invent a causal "so" to reach the setup.
6. **Swap test.** If two adjacent sentences could trade places without loss, they form a list. Merge them into one sentence that states how they relate, or rewrite one so that it depends on the other. The same holds for two clauses joined by a bare "and": state their relation or split them.
7. **True causes only.** For every "so", "therefore", "because" and "thus", check that the stated cause is the real physical or logical cause. A design choice (keeping a tuning, activating a controller) relates to an expected effect by purpose ("to show", "to counter"), never as its cause. For example, degradation shrinks the margin, keeping λ at one does not.
8. **Promise only what follows.** A sentence that says what a later test or section shows must match what that section actually shows, as listed in the brief. State an expected outcome as expected, never as a finding.
9. **Link table before returning.** For each adjacent pair, including entry (preceding text → first sentence) and exit (last sentence → following text), write the relation and the exact words that carry it. A pair with no relation, or a relation carried only by a repeated noun, fails. Then list each claim about a later section next to what the brief says that section shows. Revise until every pair and every claim passes.

## Checker steps

The checker did not write the draft and must not trust the drafter's own link table.

1. Read this file, the brief and the guides.
2. Build a new link table: entry, every adjacent pair, exit. Apply protocol steps 2 to 8 strictly. Look especially for:
   - causal words whose stated cause is not the real cause (step 7)
   - "this", "the same" or "the first" without an antecedent (step 3)
   - adjacent sentences that could swap, and clauses joined by a bare "and" (step 6)
   - claims that later sections do not deliver, and expectations stated as findings (step 8)
   - sentences over 25 words, semicolons, "ideally" and "whose"
3. List every failure with the quoted words.
4. Revise with the smallest changes that fix every failure, keeping the wording that passes.
5. Rebuild the link table for the revision and confirm that every pair passes.
