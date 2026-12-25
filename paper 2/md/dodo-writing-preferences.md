# Dodo writing preferences

## Purpose

Learn the author's preferences from their comments as the work goes on.

- When the author asks for something, think about why. Work out what the request shows about what they prefer and what they do not.
- If the reason is unclear, ask the author why so the conversation stays open.
- If a request contradicts an earlier preference, raise it with the author and clarify before acting.
- Record each learned preference below with its reason. Merge it into an existing point when the two are strongly related, otherwise add a new point. Keep each point concise and give actual before → after examples from the manuscript. Update or replace a point when the author refines or reverses it.

## Preferences

- Treat displayed equations as part of the surrounding sentence. Avoid introducing them with colons. Follow the sentence grammar, including continuations after the equation. Use a grammatical lead-in without a trailing comma or colon. Avoid repeating the symbol immediately before its display. Keep punctuation in the display where the sentence requires it.

Each point: the preference, **Why:** the reason ("inferred" when the author has not confirmed it), and examples with the version or comment they came from.

1. **Positive tone for this work, measured tone for the literature.** Leave out limiting or negative words such as "only" about our own method unless the sentence or the method truly needs them. When showing a gap in the literature, focus on what other authors did and what their work lacks. Negative words are acceptable there, but never aggressive.
   **Why:** limiting words give the method a negative feel that the sentence does not need.
   - v152: "$\hat{g}_n$ is reliable only when the observed power ratio …" → "is reliable when …"
   - v169: never call our estimate "low-biased" or an "underestimate". Explain a conservative result through the design instead, here the recovery gain being smaller than the reduction gain. Close a results paragraph with what the numbers show for the method, for example that the adaptive controller keeps the margin near or above the target for every excitation band and damage history.
2. **Separate the cited idea from this work.** After citing a source's idea, mark which method belongs to this study.
   **Why:** (inferred) the reader must tell the borrowed idea apart from this paper's own branch.
   - v150: "This idea inspired the output-power inference branch, which treats …" → "… branch employed in this study, which treats …"
3. **Plain, varied words.** Use the plain verb that names the action, and do not lean on one word across neighboring sentences.
   **Why:** "change" three times in a paragraph read as overuse. (inferred) "resolve" is vague about what the output power does.
   - v150 comment "Detect" on "cannot resolve it at the others"
   - v150: "this increase alone does not reveal the exact change of the loop" → "the identified loop alone does not reveal the amplification"
   - v156: avoid "curve" for the per-bin margins. Call them margins, and name $\beta_n(\omega)$ once. Avoid a vague "its own loop" and write "its own transfer function estimate" (the author's term). Keep the established "outer controller loop".
   - v154: "averaged recursively, as the spectra were in Equations (11)–(13)" → "similar to the spectra in …" (inferred: "as" can read as "because", and the log-scale average is analogous, not identical)
   - v166 general comment: use “adaptive controller” instead of “adaptive law” throughout manuscript prose and captions.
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
   - v167: cut detail the reader does not need. Drop "discussed in Section 3.1.2" when the concept was just explained, "linear" in "the linear plant", the 2 Hz lower band limit ("up to 80 Hz"), the "travel of λ" metric, the "−0.02" tolerance, and the full metrics table. State the single cost that the calibration minimizes instead. Table 1's last column is "Description", not "Role".
   - v162: do not restate what the previous paragraph already argued. "Here $\kappa_{\mathrm{red}}$ and $\kappa_{\mathrm{rec}}$ are the reduction and recovery gains, and a smaller recovery gain makes recovery slower than reduction." was "a stupid sentence [that] adds no information" → "… are the reduction and recovery gains."
   - v154: remove a clause the author finds unclear rather than patching it: "a small $\eta_g$ that holds a detected amplification also delays it".
   - v152: "a real amplification is accompanied by an increase of $\hat{L}_n$ there, whereas a false one is not." → "… an increase of $\hat{L}_n$ there."
   - v172: round dimensions to the precision the paper needs. "3.048 m bays" → "3 m bays", "20,121, 20,121 and 18,426 kg" → "20, 20 and 18 t", "1.016 m" → "1 m", "2.118 m" → "2.1 m". Drop explanations the reader does not need, such as "which divides its frequency content by 10" after the time scale factor, and an "Ideally, …" sentence that the closing sentence of the paragraph already states.
   - v172 draft: state an effect plainly without its visual signature. "The loops are narrow and pass close to the origin, so the specimen regains its stiffness …" → "The specimen regains some stiffness when it returns near its initial position."
6. **Technical, exact statements.** Name a parameter by what it does in its equation. A recursive average gives the new value the weight η and the remembered value 1 − η. Never call η a "fraction". Replace loose phrases such as "the output power shows when this occurs" with the test that is actually used. When explaining a concept, do not quote parameter values or point to Table 1. The table holds the numbers.
   **Why:** the author said "fraction" "just doesn't make sense", and specific values are not needed to explain the concept.
   - v170: use notation the hybrid simulation community knows. The indicator function $\mathbb{1}(\cdot)$ became a count, $U=100\,N_u/N$ with $N_u$ the number of unsafe updates.
   - v167: define a metric by an equation, not by a verbal description ("The roughness is the median absolute second difference of $b_{\mathrm{OSI}}$ …" → an equation for $r$).
   - v154: "moves the remembered value toward the newest one by only the fraction $\eta_g$" → "the newest accepted amplification is weighted by $\eta_g$ and the remembered value by $1-\eta_g$"
   - v159: give each direction its own parameter instead of a gain times a ratio: $\kappa$ and $\mu\kappa$ → $\kappa_{\mathrm{red}}$ and $\kappa_{\mathrm{rec}}$ (inferred: a ratio parameter adds a step the reader must undo). The gain paragraph dropped "With the values in Table 1, a margin 0.1 below the target reduces $\lambda$ by about 6% per update …".
   - v166 Table 1 comments: give $f_s$ its own row and omit $N$ and the analysis-band row. Remove the conversion formulas from the caption. Merge relevant time constants into the Role entries rather than retaining a separate $\tau$ column. (Inferred: keep the table focused on the parameter values and their roles.)
   - v166 follow-up: explain what the calibration cases test without listing the individual parameters assigned to each case. Describe the excitation limits as “frequencies up to 80 Hz” and “frequencies up to 10 Hz,” and attribute the 35–39 Hz minimum-margin frequencies to the experiments in Section 2.3.

7. **Plan the progression of information.** Identify the paragraph's reader question and outline the factual steps that answer it before drafting. Each sentence must add a needed relation or fact at the point the reader needs it. Open a section with its next task, using the established framework name when the framework is the subject. Introduce examples after the main operation or comparison is clear. Check the reasoning before choosing transition words or polishing sentence length.
   **Why:** a sudden switch is "confusing and distracting".
   - v154 draft: after a sentence about the weight $\eta_g$, the next sentence jumped to "A median of $q_{\mathrm{obs},n}$ over $\Omega$ below one means …" with no link.
   - Section 3.2 draft discussion, 2026-11-02: “The estimator and adaptive law … require parameter values that support accurate stability estimation and effective controller adaptation” restated general goals. The author requested the established “NCF OSI framework” and an explanation of the adopted calibration approach before parameter examples. The author approved replacing the guide's opening and flow rules with proposition planning and reviewing each sentence's contribution and placement.
   - Section 3.2 classification, 2026-11-02: “six … design values” and “remaining eight … hyperparameters” → present the calibration approach without classifying directly selected and calibrated parameters. This is an author-approved presentation choice, not a change to the implementation.
   - Section 3.2 order, 2026-11-02: explain how the true margin is obtained from the identified plants and their interpolation before introducing the two calibration categories. The fixed-controller cases assess estimation accuracy for the chosen parameter set. The active-controller cases assess the tradeoff between stability and tracking.
8. **Every sentence connects to the previous and the next.** A paragraph is an argument, not a list of separate facts. Each sentence picks up what the previous one gave and states its relation to it, and the paragraph enters from the preceding text and hands off to the next. Follow [connected_paragraphs.md](connected_paragraphs.md) and its independent checker for every draft.
   **Why:** the author rejected a draft because "each sentence is a separate fact. None of the two sentences connect to the previous or the next one."
   - v184 draft: "The test with the fixed outer controller serves as a baseline and shows the response … The test with the adaptive outer controller shows whether …" → a chain from the limits of the Section 3.2 calibration ("but its cases include neither hysteretic specimen behavior nor force feedback …"), through "To include both", "The first test", "To counter this expected loss of margin", to a roadmap into Section 4.1.

9. **Prefer the smallest change that resolves a comment.** When a reviewer's fix works as a one-word or one-phrase change, take it instead of rewording the sentence.
   **Why:** the author chose the one-word fix over a fuller rewrite ("go with astra, it is a one word"; "I prefer small changes when applicable").
   - Dyke R1 #11: "Experimental implementation of the NCF-OSI" → "Experimental verification of the NCF-OSI", not "implementation and verification … developed and verified for evaluating".

## Figures

- Describe every figure in the text before it appears, never after it. No section or subsection opens with a figure. Its first element is always a paragraph.
  **Why:** (inferred) the reader should know what to look for before reaching the figure.
  - Author's general instruction, 2026-11-04: "any figure should be described before it not after and no section or subsection can start with a figure". v191 moved the Figure 6, 7 and 8 paragraphs ahead of their figures, so Section 4.1 now opens with "The reference structure in Figure 8(a) …".
  - Introduce the subject first and then point to its figure. v193 comment: "The reference structure in Figure 8(a) is …" → "The reference structure used in this study is shown in Figure 8." Call the specimen part by the colour in the current figure (blue, not the old purple), and drop subplot letters when the figure has none.
- Every legend is a boxed MATLAB legend inside its own subplot, one entry per line, naming only that subplot's lines. Never use a shared legend above the figure.
  - Approved exception for Figures 6 and 7 (3.8 and 4.12). Use a centered, unboxed single-line legend below each of the displacement and margin rows, with thin gray dividers between rows. Keep the axis limits unchanged.
  - v199 general comment: "All legend should be boxed legend inside the subplot each in a separate line. It is the common matlab style."
- Use "subplot" instead of "panel" when referring to an individual plot within a figure.
  - Author's general comment, 2026-11-03: "use subplot instead of panel". "The first panel" → "The first subplot".
- "Black-and-white friendly" means keep the colours and add distinct line styles where two lines would merge in grayscale. Do not lighten or desaturate the colours.
  - v168: λ became a dash-dot line so it separates from the black $b_{\mathrm{NCF}}$, and the command kept its full copper colour.
- Open each results subsection with the test: what is applied and what is expected of the specimen, for example that the concrete around the anchors is expected to crack. Do not start directly with the result. Place the observation paragraph before its figure. Cover which line represents which signal, what each subplot shows and what its values mean, what is observed in each case, and why cases differ. Do not write "ideally" or state an ideal result.
  - v173 comments, 2026-11-03: "Starting directly by the result is not recommended", the paragraph "should be before the figure", and "stop ideally". "Ideally, $y$ follows $d$." was removed. Give results in physical units the reader can picture, such as the unsafe time in seconds, rather than a summary paragraph of percentages.
  - v168: the summary "With λ fixed, the estimation error stays at or below 0.032 … at most 9.6% …" was replaced by observation paragraphs for Figures 6 and 7.
- Say what a figure plots, never that it "shows the test". Do not repeat the test name that the heading and the opening paragraph already gave.
  **Why:** "Shows the test what? Results? Recording? What?" and "We already said it is fixed?"
  - v194 → v195: "Figure 9 shows the test with the fixed outer controller." → "The displacements and this margin estimate are plotted in Figure 9 against time from the start of the earthquake."
- A test figure shows only the signals its paragraph needs to make the point. (Inferred: a signal that is hard to explain invites reviewer questions.)
  - v172: the fixed-controller test figure shows only the desired displacement, command and measured displacement. The adaptive test figure drops $b_{\mathrm{OSI}}$ and keeps $\lambda$, and the text drops the $b_{\mathrm{OSI}}$ statistics with it.
- Every hybrid simulation test of a specimen has a force–displacement hysteresis figure, and the substructuring has a schematic of the reference structure and the numerical and physical substructures.
  - v172 comments "You must have a figure for hysteresis" and "Figures with the reference and the numerical physical substructuring".

## Reporting experiments

- Call an experiment an experiment (or a test, or a hybrid simulation), never "loading". Write "a stable experiment", "the experiment was completed", "the planned ground motion", not "stable loading" or "the planned loading". "Loading rate" as a technical term and quoted reference titles stay.
  - Author's comment, 2026-11-23: "dont call an experiment loading / An experiment is experiment". v219 → v220 fixed five places. The author kept "during loading" in the last introduction paragraph.

- Fit a constitutive model to the specimen hysteresis, then fix its parameters before evaluating the hybrid/reference comparison. Do not refit to reduce the J criteria.
  **Why:** the author accepts comparison errors and wants the reference specimen to represent the measured hysteresis independently of those errors.
  - Author's comment, 2026-11-03: "Dont refit to minimize the j values / Fit it to match hysterises / I accept J errors it is fine".
  - Present the fit through the hysteresis only, with no force-history plot or wording. v200 → v201: Figure 12 lost its force-history subplot, and "fitted so that $\hat f_m$ matches the measured force history" → "fitted to the measured force–displacement loops … at every point of these loops".
- Report what supports the message and nothing that is hard to explain or would invite reviewer questions. Do not list internal file or design names (such as `sp2_sat`). Describe the item technically instead, for example by giving the phase-lead transfer function. Skip minor settings such as the PID derivative gain, comparison tables that add nothing, and differences between tests that need justification. State the common setting instead, such as the 0.4 target.
  - Section 4 outline, 2026-11-02: removed the test-summary table, the D value of the PID, the phase-lead file names, the discussion of the fem_5k source specimen, the different targets of the two tests, and the low λ tracking discussion.
- Do not justify routine test settings or identities that the reader does not need. Say "a column specimen in the setup of Section 2.2" without stating whether it is the same specimen. Give the time scale factor without a reason.
  - Section 4 draft, 2026-11-02.
  - Refined by the v195 comment "On a new identical specimen": the adaptive test does state that it uses a new identical specimen. "This test applies the same ground motion with the adaptive outer controller active." → "… the same ground motion to a new identical specimen with …"
- Describe a figure only through what it plots. Leave out sentences that explain what a plotted signal does not do, such as λ staying at one in the fixed test.
  - v196 draft: "This low margin estimate does not change the outer controller, because λ (green line) stays at one for the whole test." was removed.
- Name the two tests by their outer controller: "a fixed outer controller" and "the adaptive outer controller", not "the adaptive factor fixed at one". Write a stopped test in the past: "the planned loading could not be completed".
  - v172 comment and follow-up.
- Name an established model by its established name, credit its original authors and introduce it the way published papers do. Trace a borrowed model through the cited paper's own references to its originals. Do not name model terms after code variables.
  **Why:** the author rejected “the force formulation used by Gomaa”: “it is a Bouc–Wen model and it is not by Gomaa”. The introduction was a “completely weird way to introduce bouc wen model … no need to add much details”, and “effective viscous” is “very weird terminology … it is called damping”.
  - v179 → v181: “The force formulation used by Gomaa et al. [22] … combines specimen inertia, an effective viscous term and the Bouc–Wen restoring force” → “This spring follows the Bouc–Wen model introduced by Bouc [34] and extended by Wen [35]. Its restoring force is”, followed by one display each for F_BW and ż, one parameter sentence, and only then the inertia and damping terms. “Effective viscous coefficient” → “damping coefficient”. “The nine criteria of Gomaa” → “the nine evaluation criteria of the benchmark problem presented by Silva et al.”
  - v179 comment: open a section with its goal: “To provide a reference response that includes the nonlinear behavior of the anchorage, a numerical model of the specimen is needed.”
- When the author names a mechanism, verify it before writing it. The author suggested pinching for the stiffness regained near the origin, but pinching is a loss of stiffness near the origin. The sentence therefore states the effect without a mechanism name.
  - v172 follow-up, 2026-11-03.
- Measure time from the start of the earthquake, both in the text and in the figures. The pre-earthquake part of a record adds nothing.
  - Section 4 outline, 2026-11-02: "the earthquake starts at about 99 s" was dropped. Figures start at the earthquake.

## Before presenting a draft

- Always run a reviewer subagent on the draft in its context, meaning the preceding and following paragraphs and the equations. It identifies sentences that repeat an established point, introduce detail prematurely, leave a necessary relation unstated, or use a generic benefit instead of an explanation. For each finding, it quotes the sentence and explains the reader's difficulty. It also checks factual support, adjacent sentence pairs, and paragraph boundaries. Fix supported findings before presenting the draft. This is a lighter, always-on step, separate from the optional GPT-6 Sol review in `writing_guide.md`.
  - From: the author on 2026-11-02: "You need to have a reviewer. Always think of the sub-agent reviewer."

## Reading the author's edits

- Always proofread the author's green edits for grammar and spelling after porting them. Keep their words and meaning otherwise.
  - From: the author on 2026-11-02: "always consider my changes which are in green require proofing revision, things like grammar and spelling revisions".
  - v158: "Without an identified loop increase evidence," → "Without evidence of an identified loop increase,"

## Reading comments

- Show each written comment with the full source paragraph. Highlight the selected words and lightly shade the surrounding sentence so even a one-word selection is clear.
- Always show a rendered diff for each proposed manuscript change, including responses to written comments. When the proposed wording differs from reviewer markup, show both separately. Keep the orange suggestion brief.
- Make each suggestion specific enough to approve with “Apply”. State exactly what changes and where. For new wording, show the final text and any affected numbering. When the reviewer’s markup already shows the exact edit, “Apply as shown” is enough.

- Review up to five decisions for the current author, starting at the focus. Show each recommendation and continue while it is to apply directly. Include the first item needing discussion, then stop. Stop at five or the end of this author, whichever comes first. Showing an item leaves it open until approved.

- **Handle one co-author at a time** using the five-decision limit above. Show the author and item progress bars on each review turn. Keep Motahareh last because her review is the longest. Mohamed works through chat, so preserve the current item and all prior tracked changes between sessions.
  - Round 03, item 2.1, December 23, 2026. Review Gaurav’s own note before moving to his setup edits. See the [co-author workflow](../submittals/03_Coauthors_R1_2026-12-14/WORKFLOW.md).

- **Keep review previews comfortable on a phone.** Use gray body text at the suggestion’s size. Separate distant excerpts with a divider and labeled locations so they cannot be mistaken for consecutive paragraphs.
  - Round 03, 2.3–2.4. Section 2.1 ran straight into [44] and [45] → separate headings for the experimental setup and the reference list.

- **Group one reviewer’s tracked edits by paragraph.** Show their exact markup once, followed by a brief orange suggestion inside the rendered review. Preserve the reviewer's wording unless there is a substantial error.
  **Why:** Mohamed wants to decide on a paragraph once and quickly distinguish the recommendation from the reviewer’s edits.
  - December 23, 2026. Separate decisions for 2.3 and 2.4 → one decision on Gaurav’s actuator rating and dissertation citation. The approved opening remains in context.

- **Show all comments on one paragraph together.** When several written comments fall in the same paragraph, present them at once with one combined diff and one decision.
  **Why:** "It easier to work on everything in one paragraph together."
  - Round 03, December 24, 2026. Edwin’s 5.7 and 5.8 on the same Section 4.1 paragraph were shown separately → 5.9 and 5.10 on the same Conclusions paragraph shown together.

- A highlight only points to where the comment applies. Its start and end are approximate, so judge the affected words from the comment's meaning, not from the highlight's boundaries.
  - v152: the highlight "there, whereas a false one is not" began at "there", but the comment targeted the contrast, so "there" was kept.
- Treat the author's comment and chat wording as intent, not text to paste. Keep the meaning and key words, and write them as connected prose.
  **Why:** the author rejected a draft that followed the notes "literally".
  - v198 → v199: the note "the specimen is expected to oscillate aggressively / … exhibit oscillation" → "As the NCF margin falls, the specimen response is expected to oscillate." The note "as shown by the matching with .." → "This peak matches the displacement at which the specimen stiffness begins to degrade in Test 2, as shown by the hysteresis in Figure 11."


## Introduction and literature workflow

- Keep introduction and literature-review instructions in the separate `writing_introduction_and_literature.md` workflow, covering outline from the study goal, original-reference research, drafting and refinement.
  **Why:** the author explicitly requested a separate workflow that develops an introduction and literature review from scratch within one request.
  - Author request, 2026-11-03: “These instructions are separate from the other writing instructions” → a dedicated `writing_introduction_and_literature.md` file. This records a workflow preference, not a change to the manuscript or its technical claims.
- Open the abstract and the introduction at a high level and narrow to the specific problem. Connect each sentence to the previous one and each paragraph to the next, so the ideas move smoothly. State the research gap explicitly before the contribution. For Paper 2 the message is the experimental verification of the Paper 1 mechanism on a degrading specimen and an experimental implementation of the NCF OSI that drives an adaptive controller.
  **Why:** the author judged the v179 abstract and introduction acceptable in content but not following the benchmark papers' "style, the flow of the ideas". The author named the missing "transition, the connection between the sentences and the paragraphs" and asked whether the gap is emphasized.
  - v179 discussion, 2026-11-03: "usually you start by a general idea maybe? higher level understanding".
  - v180 draft comment, 2026-11-03: the opening must give the importance and motivation of hybrid simulation in three steps. First the importance of experimental testing, then its limitation for full-scale tests, then how hybrid simulation addresses it. Only then narrow to the outer controller loop. "Hybrid simulation tests physically the components that are difficult to model, and the specimen forms part of the outer controller loop …" → "Experimental testing is essential to develop reliable structural systems, but the size and payload limits of shake tables often lead to scaled rather than full-scale tests. Hybrid simulation addresses this limitation by …"
- Abstract structure (v204, 250–300 words): high-level motivation (testing, facility capabilities, HS), how the specimen enters the control loop, the degradation mechanism from previous research, then susceptibility to instability as a safety hazard. After that come the two aims stated up front (verify the mechanism, establish the monitoring framework with an adaptive PID controller), the results in the same order ("For the first aim", "For the second aim"), and a positive closing. Abbreviate hybrid simulation as HS. Attribute results to the tests ("The performed tests show that"). Avoid repeating a verb such as "verify" in neighbouring sentences. v205: write the whole abstract in the present tense, including the test outcomes ("appears as the specimen degrades, necessitating test termination"), and leave out values from the hybrid simulation tests (no "reduced its output to 24%"). The identification numbers stay. v210: open with one sentence that names the actual constraint, not a weak "but" contrast. "Experimental testing is essential … systems. However, the capabilities of laboratory facilities often allow only scaled specimens to be tested." → "Experimental testing is essential to develop reliable structural systems, yet full-scale tests often exceed the capabilities of laboratory facilities." The author found "but" "technically weak".
  **Why:** the author rebuilt the abstract over v203–v204 along these lines and judged the two-aim framing and the early safety motivation "very good".
- Cite general statements about hybrid simulation to the oldest original sources, the people who started it, not to recent reviews or newer studies. Open the introduction with a short history of when and by whom hybrid simulation started. Paper 1 is a good source of ideas.
  **Why:** "there is no meaning to add a recent study of new people who has less expertise to this general rule".
  - v210 comments: "no need to cite twice in the same paragraph" (Najafi et al. [1] cited twice in I1). "More context is needed here to justify the citation, even one more sentence. Also saying this part, ..., is not a good idea" (Ou et al.). Author follow-up, 2026-11-10: use the oldest citations and add a historical opening.
- Order citations by lineage and link them by what each built on, never by a contrast. Credit a benchmark for what it gave the community. Do not re-explain a loop the history already described.
  **Why:** the author marked the Silva paragraph as "redundancy" and "However" as the wrong connection, because "Silva's work was built on" Dyke.
  - v211 → v212: "In the displacement-controlled arrangement presented by Silva et al. [8], a transfer system imposes … However, Dyke et al. [9] showed …" → Dyke et al. [8], then Carrion and Spencer [9] (parametric transfer-system model used to design the outer controller), then "Building on these studies, Silva et al. [10] presented a benchmark problem that provides the community with …".
- Close the literature review with the gap first, then name the prior method as what addresses it ("The NCF OSI proposed by Gomaa et al. [12] addresses …"), then why it differs (it does not rely only on knowledge of the system dynamics and can detect instabilities from unmodeled dynamics or unexpected events), then the experimental verification as this paper's focus.
  **Why:** the author asked that the closing paragraph follow how Gomaa et al. concluded and showed their novelty. (Inferred) the reader should see the gap before the method that fills it.
  - v216 comments, 2026-11-22: a draft that opened with "The NCF OSI proposed by Gomaa et al. [12] differs from the reviewed methods …" → "I prefer starting with the gap in the reviewed studies. Then … the NCF OSI proposed by Gomaa … addresses …".
- A bare number is acceptable for a general statement whose source needs no attribution in the sentence, and the author may ask for it in place of a named citation. Avoid repeating the same source in one paragraph: after a named citation, refer back with "They".
  **Why:** (inferred) a named attribution such as "as Shing and Mahin [1] noted" adds words to a general claim, and repeated "Gomaa et al. [n]" reads as redundant.
  - v217 → v218: "evaluate it, as Shing and Mahin [1] noted. They pointed out, however, that the shake tables …" → "evaluate it [1]. However, the shake tables …". The uncited v212 sentence "Specimen degradation changes the plant dynamics … laboratory equipment." gained "[11]" (Gomaa et al.), and the later "Gomaa et al. [11] therefore proposed" → "They therefore proposed".
- Hedge broad statements that carry no citation and leave obvious field knowledge uncited. Prefer high-level needs (safety through stability, more complex and highly nonlinear experiments) over method detail in the paragraph before the literature review.
  **Why:** "strong statement, can be inaccurate", "no need for citation it is straightforward for anyone in the field", and the needs paragraph "should be more higher level".
  - v211 → v212: "Simplified models make analytical predictions … uncertain" → "Simplified models reduce confidence in predictions …". "the changed loop dynamics make the hybrid simulation susceptible to instability. Gálmez and Fermandois [11] pointed out …" → one uncited sentence: "Specimen degradation changes the plant dynamics and may reduce the effectiveness of the controller tuning, leading to instability …". "Gomaa et al. showed how degradation causes this instability" → "demonstrated numerically a possible mechanism by which …". The author chose Sol 6.2's needs paragraph ("… become a matter of laboratory safety …") over the pipeline draft that enumerated "the first need … the second need".
- Opus subagents draft and refine manuscript prose. Sol is used only for research and finding references. The main agent manages them and reviews their work.
  **Why:** (inferred) Sol's v179 front matter was correct in content but did not follow the benchmark flow and transitions.
  - Author instruction, 2026-11-03: "send opus agents to redraft sol is only for research and finding references ! You review their work".
- Draft small fixes directly and discuss larger changes before drafting (December 24, 2026). Run the connected-paragraph pipeline only when the author asks for it explicitly, not by default. When delegating, any working provider is acceptable.
  **Why:** running the full multi-agent pipeline by default adds unnecessary overhead for routine or targeted edits, and provider rate limits should not block work when another working provider is available.
  - Author instruction, 2026-11-23: "Use any provider that works it is fine but no need for pipeline by default use the pipeline when i tel you explicitely".
- Do not mention or refer to any appendix anywhere in the manuscript body text.
  **Why:** the appendices are internal/supporting notes rather than sections the manuscript body should point readers to.
  - Author instruction, 2026-11-23: "Also domt mention or refer to any appendix anywhere in the text".
- Do not use colons (`:`) in manuscript prose sentences (split into separate sentences or connect with a comma/conjunction instead).
  **Why:** (inferred) colons read as informal or abrupt in technical prose, whereas short connected sentences read more cleanly.
  - v233 draft, 2026-11-23: "This reduction in $\lambda$ shows the tradeoff required for stability: $y$ lags $d$ and reaches a smaller peak near 90.6 s…" → "This reduction in $\lambda$ shows the tradeoff required for stability. After $\lambda$ drops, $y$ lags $d$ and reaches a smaller peak near 90.6 s…".
- When simplifying prose, keep all display equations in their existing format (do not merge or reformat them) and never drop symbol definitions. Use "proposed by [Author]" rather than "of [Author]" when attributing a method.
  **Why:** symbol definitions are essential for readers to follow every equation, and keeping equations separate preserves clarity and existing numbering.
  - v234 draft (Section 3.1.1), 2026-11-24: author rejected merging `dftu`/`dfty`, `puu`/`pyy`/`pyu`, and `ewuu`/`ewyy`/`ewyu`, rejected "geometric moving average of Roberts" → "proposed by Roberts", and required keeping every symbol definition and a clear explanation of $\ell_{\mathrm{th}}$.
- When explaining edits in chat, always name manuscript locations in plain terms (section, paragraph, figure, or equation — e.g., "the closing paragraph of Section 3.1 after Equation (4)"), never by `build_manuscript2_journal.py` line links as sentence subjects.
  **Why:** T3 replaces `file://` links with truncated filename chips on mobile, hiding line numbers and breaking sentence readability.
  - v237 discussion, 2026-11-24: author shared a mobile screenshot showing `[L222–L227](...)` rendered as `build_manuscript2_journal.py · L2...`, making the sentence unreadable.
- Section introductions should give a brief substantive overview of what is in the section and the purpose of each major part/test (not just a bare list of subsection numbers).
  **Why:** readers should understand what each test/part is and why it is included before entering the subsections.
  - v239 draft (Section 4 intro), 2026-11-24: author requested keeping a concise explanation of both Test 1 (fixed baseline) and Test 2 (adaptive verification) and the purpose of running both in the Section 4 opening.
- Do not over-compress distinct technical details by cramming multiple sentences into one packed sentence; keep sentences natural and readable with one clear idea each.
  **Why:** forcing conciseness by merging unrelated clauses makes prose dense and unnatural to read.
  - v239/v240 draft (Section 4.1 frame model), 2026-11-24: author flagged a 3-sentence packed rewrite of the frame-model DOFs/stiffness/damping paragraph as over-merged and asked for natural, separate sentences.
- Keep the Conclusions section free of citations (refer to prior findings in plain terms, e.g., "Previous virtual hybrid simulations showed...").
  **Why:** (inferred) matches the benchmark journal convention (9 of 10 primary reference papers carry zero citations in Conclusions) and keeps the closing focused on this paper's contributions and findings.
  - v245 draft (Section 5 Conclusions), 2026-11-24: author approved the Section 5 draft with the instruction to remove the Gomaa et al. citation from the conclusion.
- Frame future directions with "Future work can …" rather than "Future work will …".
  **Why:** avoids implying a commitment that the authors themselves will perform the follow-up work; keeps future directions open to whether and by whom they are pursued.
  - v247 (Section 5 Conclusions), 2026-11-24: "Future work will therefore extend this framework …" → "Future work can therefore extend this framework …".
- In Conclusions, avoid generic purpose openers ("To verify this mechanism physically", "To estimate this margin online"); state explicitly what was experimentally verified and implemented in this study, and spotlight the experimental implementation of the NCF OSI adaptive control framework rather than online estimation alone.
  **Why:** generic infinitive openers understate this paper's concrete experimental contributions and narrow the second contribution to estimation alone.
  - v248 (Section 5 Conclusions), 2026-11-24: "To verify this mechanism physically, the plant … was identified …" → "This mechanism was experimentally verified in this study by identifying the plant …"; "To estimate this margin online, this study implemented …" → "To meet this need, the NCF OSI framework was experimentally implemented in this study for adaptive control in hybrid simulation."
