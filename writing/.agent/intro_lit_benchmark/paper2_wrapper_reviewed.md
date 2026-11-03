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
