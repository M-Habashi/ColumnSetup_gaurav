# Writing an introduction and literature review

Use this separate workflow for Paper 2 alongside the approved context and author preferences. It covers study-goal clarification, paragraph outline, literature research, drafting and refinement within one author request. The evidence determines whether the output can be a complete introduction, a bounded draft or a provisional outline.

## Invocation

```text
Use writing/md/writing_introduction_and_literature.md for a fresh Paper 2 introduction and integrated literature review.
Study title or goal: [current author-supplied title or specific goal]
Verified method and evaluation evidence: [approved files, figures, tables or saved results]
Target journal and requested length: [if known]
Proposed comparison or contribution to test: [if known]
Research date: [current literature unless a historical reconstruction is requested]
Return the study contract, paragraph outline, supported refined prose, unified references, compact source ledger, material revisions and exact unresolved facts. Preserve the initial draft. If essential study facts are absent, return the provisional outline and missing facts instead of inventing a contribution or evaluation. Use Scite for new full-text retrieval when available and explicitly report unavailable central originals.
```

## Paper 2 context and source use

Before actual Paper 2 writing, read [paper2.md](paper2.md), [paper1.md](paper1.md), [writing_guide.md](writing_guide.md) and [dodo-writing-preferences.md](dodo-writing-preferences.md). Locate the latest approved methods, results and computational evidence. The current context file leaves title, question and central contribution as placeholders. Do not treat its current formulation as a settled novelty or evaluation claim.

The approved context distinguishes the numerical substructure loop, which returns measured force, from the outer controller loop. Phase lead advances desired displacement d to reference u outside the outer controller loop. Plant H(s,k) maps command v to measured actuator displacement y, and the unity-feedback outer loop is L = λ C H. The transfer system includes the inner-loop controller, servo-valve, actuator and control–structure interaction. The current formulation estimates the outer controller loop from u and y without a stiffness estimate and scales the outer controller output using continuous adaptive factor λ. Paper 1 used stiffness-based plant updating and controller switching with virtual evaluation. Verify the current equations, implementation and actual evaluation before turning these distinctions into manuscript claims. Retain separate H(s,k) and λC(s) in the NCF formulation. Do not replace them by P=L and K=1 or infer a capped margin.

Define precisely which response reference is unavailable when describing reference-free monitoring. Do not equate this with no measured signals, no model, no prior identification or no calibration. Compare the monitored quantity, loop boundary, information requirements and evidence of the closest monitoring alternatives, including existing force-based indicators. Controller tracking papers can supply relevant context but cannot replace that central comparison.

Use [the reference archive](../ref_papers/README.md) for originals and writing examples. Learn paragraph functions, citation placement and fair comparison from the sources. Do not copy their sentences or inherit their third-party limitation claims without checking the relevant original. The benchmark preference for structural RTHS and Dyke coauthorship does not restrict technical literature selection. Ordinary Paper 2 research uses current literature. Target-paper blinding and historical cutoffs belong to controlled reconstruction tests.

Keep drafts and the audit separate from the manuscript. Before presenting an actual Paper 2 draft, run the contextual reviewer subagent required by dodo-writing-preferences.md and fix supported findings. Give it the preceding and following paragraphs and relevant equations. Controlled tests follow their explicit isolation and no-children rules. Follow the source-passage and author-review workflow in writing_guide.md before applying manuscript changes. The workflow below does not authorize changing the method, inventing study results or automatically replacing approved prose.

## Four-stage workflow

Build the argument within one author request through four stages: study contract and outline, original-source research, complete supported draft, then review and refinement. Keep manuscript prose separate from the evidence and revision audit. A one-request workflow includes internal research and revision. It does not create missing study facts or guarantee access to every source.

## 1. Establish the study and a provisional outline

Extract only supplied or verified facts. Record the physical problem, reader question, proposed method, available information, assumptions, evaluation and intended contribution. Distinguish a missing study fact from a missing literature source. Preserve the actual scope of physical tests, virtual tests and formal analysis. Treat a title as a topic and a possible direction, not evidence of the method, findings or novelty.

If the title or general goal is the only study input, return a provisional question-led outline, source needs and exact missing facts. Research supported background when useful. Do not invent a contribution, result, validation campaign or study-specific gap to complete the requested format. State which paragraphs remain provisional. Complete factual manuscript prose requires a sufficiently specified study contract and support for its essential claims.

Make each outline paragraph answer a reader question and advance a proposition. Begin with the practical problem and only the background needed to understand it. Explain the physical role of a quantity before introducing its technical name. Mark candidate citations as unverified source needs until their originals have been checked. Revise the outline and attach verified sources to particular propositions after research.

Adapt the ending to the genre. A research paper normally ends with the verified contribution and evaluation scope, in one or more concise paragraphs. A review states its question, coverage, organizing comparisons and synthesis contribution. Compare earlier reviews and relevant original studies. State a selection or search procedure only when it was actually used and documented. Do not invent a systematic review protocol or a new experimental campaign for a synthesis paper.

## 2. Gather original evidence and test the comparison

Identify the central comparison axes before searching. These may include the assessed quantity, loop boundary, mechanism, measured information and model requirements, uncertain or changing condition, intervention, calibration and evaluation. Define exactly what reference-free excludes in the study. Reference-free, no stiffness estimate, no experimental-plant model and no calibration are different claims. Credit existing online indicators before identifying a different mechanism, assessed loop or evaluation condition. Seek the nearest methods on those axes, including methods that already address part of the proposed need. Author preference in a writing benchmark does not determine which technical competitors deserve citation.

Use relevant complete local originals, then Scite for discovery and full-text retrieval when available. Search the exact original through its publisher, author or institutional repository when Scite cannot supply it. Use a review or another introduction to discover references, then read the original for its own contribution. Cross-disciplinary work belongs when its mechanism or evidence is relevant. Record service quotas once and use available lawful alternatives rather than repeating blocked calls.

For ordinary research, use current literature. Apply a historical cutoff and target-paper blinding only when the task explicitly requires reconstruction. Verify the actual version and publication date from the original or official metadata. Do not infer a date from DOI digits, a crawl date or a later journal issue. Identify a preprint, accepted manuscript, dissertation or original article embedded in a carrier as the version actually read. An inaccessible journal article and an accessible related report are distinct sources.

A service's fulltext label is an access lead, not proof of coverage or reading. Check the retrieved source's own title, authors and version. Confirm that the relevant complete original method and evaluation passages, figures and tables are present, legible and actually read. Finish paged retrieval. Check overview and conclusion claims against those supporting sections. Inspect the PDF or native original when extraction loses equations, figures, columns or paragraph order. A complete source can be available without having been read in full. Record the sections used rather than claiming whole-paper reading. Abstracts, citation statements, previews and reference lists do not establish original-body access.

For each central attribution, record the exact supported proposition, authors, title, year, DOI or stable link, actual version, section or page, and a brief evidence anchor. Read the overview and the specific formulation or results needed for that proposition. Check editorial notices when access permits. Empty metadata fields do not establish that no notice exists.

An original-author abstract can identify the work and its explicit broad aim or scope, with that basis marked in the audit. Do not use it to certify a mechanism, assumption, result, limitation or superiority comparison. Those claims need the relevant original body. A citation proxy establishes only what another paper said about the source. Keep plausible unread competitors as unresolved leads, not verified findings.

Build a compact claim-source matrix during research:

| Paragraph question | Supported prior finding | Relevance or comparison | Original version and location | Access and unresolved proposition |
| --- | --- | --- | --- | --- |
| [Reader question] | [What the authors actually established] | [Why it matters here] | [DOI, version, section or page] | [Body verified, limited scope only, or unread] |

Before drafting, check the central mechanism and nearest comparisons. A collection of broad benchmark or monitoring papers cannot replace a specific missing competitor. Explain what earlier work achieves, under which conditions, and what question this study examines. Distinguish an author's explicit limitation, your supported comparison of scope, and an unresolved question. A numerical example's limited axis or metric does not establish a general inability of the method. Preserve demonstrated capabilities such as regulation of coordinates commanded to zero.

Use a practical search stop. Each central proposition should have study evidence or an original-body anchor, and the nearest accessible methods should have been examined. Follow relevant references from a suitable review or original and make targeted follow-up searches for remaining comparison axes. Stop when these checks no longer change the central comparison, or reasonable access routes are exhausted. This is a working coverage decision, not proof that every relevant paper has been found. Reopen research when a changed claim, contrary finding or new central lead requires it. Do not pad a reference count.

For an unread central source, try Scite if available, its publisher and a targeted author or repository route. When these fail, record the exact source, routes attempted, why it is relevant and the proposition that cannot be checked. Missing access is not evidence of absence. Withhold affected novelty or superiority claims. A bounded draft may proceed when its actual essential claims stand on verified evidence. Mark the unresolved central comparison separately. If the missing proposition is indispensable to the requested argument, return the supported outline and partial prose with that precise limitation. Never label polished prose as an evidence-complete review merely because it is fluent.

## 3. Draft a connected scientific argument

Organize the literature around the reader's questions and comparison axes rather than one summary per paper. For each useful finding, explain what was done, what it established within its actual evidence, and why it advances the current argument. Compare mechanisms and conditions consistently. Add or recheck evidence whenever drafting or repair changes a proposition, then reconcile the citation and ledger. Integrate contradictory or differently conditioned findings when they affect the question. Avoid a long catalogue of adjacent methods that does not establish the central comparison.

Place each citation next to the proposition it supports. Match attribution verbs to the original evidence. A proposed method, simulated evaluation, physical demonstration and formal proof support different statements. Do not infer that a method cannot do something merely because a particular example did not test it. Do not turn missing access or limited search coverage into an absence claim. Build a gap from the practical need and verified comparison. A bounded formulation or evaluation contribution is useful without priority rhetoric.

Use the author's citation style and the target venue's compatible formatting. For Paper 2, name the author beside every numeric citation, including repeated citations and repairs. Several sources may support one genuine synthesis sentence, with each number beside its author. Number sources by first appearance and maintain one matching bibliography. This is the author's style requirement, separate from the requirement that every attribution have adequate evidence.

Use precise, impersonal engineering prose and established terminology. Keep controller and loop, tracking and stability, reference-response accuracy and reference-free monitoring, parameter error and model-form error, and virtual and physical evidence distinct. For Paper 2, do not use semicolons or the word `whose` in manuscript prose, including repairs. Apply the approved author preferences on wording. These are author-specific style requirements, not universal evidence rules. State the objective, contribution and evaluation positively without repeating them. Retain scientific qualifications needed to make a claim accurate. Keep retrieval history, access attempts and corrections to false priority assertions in the audit. Avoid defensive universal-guarantee disclaimers and generic future-work endings. Report future work only when the authors actually state it and it is relevant.

## 4. Review, repair and deliver

Check every central sentence against the study contract or source ledger. Verify identities, versions, attribution verbs, reference numbering and support for comparisons. Check the actual evidence type and what serves as a reference. A calibrated analytical model, a material-test-based hybrid reference and an independent whole-structure physical test are different validation bases. Simulation-time measurements alone do not verify hardware execution deadlines.

Review every adjacent sentence pair and paragraph boundary. Each next sentence should add a needed explanation, comparison or consequence. Remove repeated aims, premature settings, unsupported generalizations and audit-like prose. Check the contribution ending against the actual study and genre. Perform the author-style check on the finished text, including repaired passages, rather than assuming the drafting instructions were followed.

For a masked opening, middle or ending, identify the logical relation missing from its neighbors and write an original supported sentence. If a neighbor is false, overbroad, malformed or carries an unverified attribution, provide the complete corrected local passage with updated citations and bibliography. Do not merely recommend that a later writer fix it. Do not invent a section map, source identity or result to join broken text. Preserve known facts and put unresolved details in the audit. Correct weak paragraphs for scientific scope and evidence before polishing style.

Return outputs appropriate to the evidence:

- The study contract and its missing facts.
- A concrete paragraph outline showing questions, propositions, source needs or verified support, and forward relations.
- Complete refined prose when the essential facts and claims support it. Otherwise return a provisional outline or explicitly bounded partial draft, not a fabricated complete contribution.
- One matching bibliography and a compact claim-source ledger with actual versions and locations.
- Material revisions, exact unresolved sources or study facts, and separate verdicts for prose completion and central evidence coverage.

Preserve the initial draft when requested and in controlled tests. Keep drafts and the audit separate from the manuscript. Follow the existing author-review workflow before applying text to the manuscript. Report what was completed, what is supported and the exact remaining evidence need. Do not equate a completed draft, an exhaustive landscape review and publication readiness.

## Evidence and model choice

Developed on ten primary benchmark works plus one supplementary structural HS case, using 33 full writing trials, three independent original-paper reviews and three further full writing trials with nine targeted probes. The final revision 4 core passed the reused P11 case and all probes with Sol 6.1 and Terra 6.1 at high effort. The frozen v3 control also passed. The revised core was not rerun on all ten primary works, and the Paper 2 wrapper was source-reviewed rather than isolated-trial-tested.

Use Sol 6.1 high as the working default for this task. In the original five matched pairs retained after exposure/sensitivity exclusions, its parent-graded writing score averaged 5.6 points higher than Terra. This is an exploratory result from one run per case, related papers, changing source access and an unblinded grader. Terra high also passed the revised workflow. The tests support using the workflow, not guaranteeing a complete factual introduction when study facts or central evidence are missing.

See the [benchmark report](../.agent/intro_lit_benchmark/benchmark_report.md), [revised-workflow checks](../.agent/intro_lit_benchmark/retests/comparison.md) and [complete-source archive](../ref_papers/README.md) for results, versions and access limitations.
