# Dodo writing preferences

## Purpose

Learn the author's preferences from their comments as the work goes on.

- When the author asks for something, think about why. Work out what the request shows about what they prefer and what they do not.
- If the reason is unclear, ask the author why so the conversation stays open.
- If a request contradicts an earlier preference, raise it with the author and clarify before acting.
- Record each learned preference below with its reason. Merge it into an existing point when the two are strongly related, otherwise add a new point. Keep each point concise and give actual before → after examples from the manuscript. Update or replace a point when the author refines or reverses it.

## Preferences

Each point: the preference, **Why:** the reason ("inferred" when the author has not confirmed it), and examples with the version or comment they came from.

1. **Positive tone for this work, measured tone for the literature.** Leave out limiting or negative words such as "only" about our own method unless the sentence or the method truly needs them. When showing a gap in the literature, focus on what other authors did and what their work lacks. Negative words are acceptable there, but never aggressive.
   **Why:** limiting words give the method a negative feel that the sentence does not need.
   - v152: "$\hat{g}_n$ is reliable only when the observed power ratio …" → "is reliable when …"
2. **Separate the cited idea from this work.** After citing a source's idea, mark which method belongs to this study.
   **Why:** (inferred) the reader must tell the borrowed idea apart from this paper's own branch.
   - v150: "This idea inspired the output-power inference branch, which treats …" → "… branch employed in this study, which treats …"
3. **Plain, varied words.** Use the plain verb that names the action, and do not lean on one word across neighboring sentences.
   **Why:** "change" three times in a paragraph read as overuse. (inferred) "resolve" is vague about what the output power does.
   - v150 comment "Detect" on "cannot resolve it at the others"
   - v150: "this increase alone does not reveal the exact change of the loop" → "the identified loop alone does not reveal the amplification"
   - v156: avoid "curve" for the per-bin margins. Call them margins, and name $\beta_n(\omega)$ once. Avoid a vague "its own loop" and write "its own transfer function estimate" (the author's term). Keep the established "outer controller loop".
   - v154: "averaged recursively, as the spectra were in Equations (11)–(13)" → "similar to the spectra in …" (inferred: "as" can read as "because", and the log-scale average is analogous, not identical)
4. **Give the purpose where the choice appears.** State why an operation is used in the sentence that introduces it. Before an equation, say at a high level what it does: what it combines with what, compared with which reference, and what goes wrong without it. A mechanism alone ("pulls toward one") is not a purpose.
   **Why:** (inferred) the reader sees the purpose at the moment of the choice, not one equation later. The author could not see why $\tilde{g}_n$ pulls toward one or what it blends.
   - v155: frame a mechanism by the physical need and its benefit for the experiment, not by an internal property of the equations. The recovery update exists because a specimen with nonlinear hysteresis can regain stiffness that Equation (31) cannot detect, and the update is needed "to maximize tracking performance". Do not describe it through rates. The author said the "same rate for both directions" framing was wrong.
   - v153 discussion: "The confirmation acts by pulling the inferred amplification toward one, which represents an unchanged loop, and gives the accepted amplification" was unclear: "Blends what with what? Compared to what?"
   - v152: "The reference autospectrum is therefore the median of three raw autospectra …" → "… is therefore taken as the median of three raw autospectra … to reduce this fluctuation and reject outliers."
5. **Simple ideas in simple words.** Drop a converse or contrast that follows from the main claim. When the concept is simple, write it concisely in plain words, while keeping the purpose and the key number.
   **Why:** extra words add no information. A simple concept dressed in complicated wording reads as over-complicated.
   - v154 comment: the memory-release paragraph was "still over complicated" because "the concept is simple". Rewritten from five sentences to four.
   - v154: do not spell out what a test implies statistically. Drop "The output power is then below its initial reference at more than half of the frequencies" ("What is half of the frequency? Don't make it complicated").
   - v156: do not wedge a list of symbols between the subject and the verb, and do not split one idea over two thin sentences. "These per-bin values, $b_{\mathrm{id},n}$, $b_{\mathrm{pow},n}$ and $b_{0,n}$, form three margin curves over $\Omega$. The fusion combines the three curves bin by bin, and each weight should reflect the evidence available at that bin." sounded "weird" → "The fusion combines the resulting margin curves … over $\Omega$, weighting them at each bin by the evidence observed there."
   - v162: do not restate what the previous paragraph already argued. "Here $\kappa_{\mathrm{red}}$ and $\kappa_{\mathrm{rec}}$ are the reduction and recovery gains, and a smaller recovery gain makes recovery slower than reduction." was "a stupid sentence [that] adds no information" → "… are the reduction and recovery gains."
   - v154: remove a clause the author finds unclear rather than patching it: "a small $\eta_g$ that holds a detected amplification also delays it".
   - v152: "a real amplification is accompanied by an increase of $\hat{L}_n$ there, whereas a false one is not." → "… an increase of $\hat{L}_n$ there."
6. **Technical, exact statements.** Name a parameter by what it does in its equation. A recursive average gives the new value the weight η and the remembered value 1 − η. Never call η a "fraction". Replace loose phrases such as "the output power shows when this occurs" with the test that is actually used. When explaining a concept, do not quote parameter values or point to Table 1. The table holds the numbers.
   **Why:** the author said "fraction" "just doesn't make sense", and specific values are not needed to explain the concept.
   - v154: "moves the remembered value toward the newest one by only the fraction $\eta_g$" → "the newest accepted amplification is weighted by $\eta_g$ and the remembered value by $1-\eta_g$"
   - v159: give each direction its own parameter instead of a gain times a ratio: $\kappa$ and $\mu\kappa$ → $\kappa_{\mathrm{red}}$ and $\kappa_{\mathrm{rec}}$ (inferred: a ratio parameter adds a step the reader must undo). The gain paragraph dropped "With the values in Table 1, a margin 0.1 below the target reduces $\lambda$ by about 6% per update …".

7. **No jump without a transition.** Each sentence must follow from the one before it. Do not switch to a new quantity or test without a link that says why it comes next.
   **Why:** a sudden switch is "confusing and distracting".
   - v154 draft: after a sentence about the weight $\eta_g$, the next sentence jumped to "A median of $q_{\mathrm{obs},n}$ over $\Omega$ below one means …" with no link.

## Before presenting a draft

- Always run a reviewer subagent on the draft in its context, meaning the preceding and following paragraphs and the equations. It checks every adjacent sentence pair for a missing transition, plus unclear claims and repeated or vague words. Fix what it finds, then present the draft. This is a lighter, always-on step, separate from the optional GPT-6 Sol review in `writing_guide.md`.
  - From: the author on 2026-11-02: "You need to have a reviewer. Always think of the sub-agent reviewer."

## Reading the author's edits

- Always proofread the author's green edits for grammar and spelling after porting them. Keep their words and meaning otherwise.
  - From: the author on 2026-11-02: "always consider my changes which are in green require proofing revision, things like grammar and spelling revisions".
  - v158: "Without an identified loop increase evidence," → "Without evidence of an identified loop increase,"

## Reading comments

- A highlight only points to where the comment applies. Its start and end are approximate, so judge the affected words from the comment's meaning, not from the highlight's boundaries.
  - v152: the highlight "there, whereas a false one is not" began at "there", but the comment targeted the contrast, so "there" was kept.
