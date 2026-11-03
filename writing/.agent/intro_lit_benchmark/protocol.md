# Introduction and literature-review benchmark protocol

Started 2026-11-03. This is a controlled instruction-development trial, not an edit to the Paper 2 manuscript.

## Corpus and access
Ten distinct structural RTHS works, beginning with the author's Paper 1. Prefer recent papers and Dyke coauthorship, exclude habitat papers. Count only a complete source with introduction, methods or review body, conclusion, and references. Record missing preferred papers separately. Scite abstract-only or citation-proxy text never counts as full text. Distinguish published and preprint versions of the same work.

## Trials
Use three fresh agents concurrently for each paper, with no more than three acquisition or writing agents running at once. A uses Sol 6.1 high and B uses Terra 6.1 high on the same candidate instruction. C uses the shorter baseline, alternating Sol and Terra across papers. Keep the model, effort, candidate version, input, output, and run link. No agent can start children.

Start with P01-P03 as development cases. Inspect concrete failures and revise the candidate. Use P04-P06 for another development round. Freeze the final candidate before P07-P10, which are held-out source cases. Revise and retest failed holdouts if a material error prevents acceptance, labeling them as reused tests. Do not promise that any model can guarantee publication-ready output in one request.

Each agent performs the same four exercises: (1) study-title and body-based proposition outline and complete introduction with integrated literature, (2) opening, middle, and closing sentence repairs from masked context, (3) live retrieval and verification of relevant original references, and (4) review and revision including repair of deliberately weak or false claims. The source introduction is withheld from exercise 1. Save that first response before opening the mask packet. No lookup of the target paper, its introduction, or another candidate output. Prior literature searches are permitted, with an as-of cutoff at the target's publication.

## Scoring fixed before trials
Grade the output, not its self-rating. Score six dimensions:
- O, outline and study alignment: 0-15.
- S, comparative literature synthesis: 0-20.
- E, citation existence, original-source support, attribution, and auditability: 0-25.
- G, bounded gap and contribution alignment: 0-15.
- F, sentence progression, opening, ending, and paragraph transitions: 0-15.
- R, masked/weak-text repair and meaningful self-revision: 0-10.

Record one or more quoted output examples for deductions, the source location that resolves factual questions, and unresolved checks. A fabricated citation, materially unsupported attribution, invented research gap, target-introduction leakage, or promoting simulation evidence to physical experiments is a critical failure even with a high sum. An inaccessible source may be an unresolved lead, never verified evidence.

Acceptance target: at least 85/100 and no critical failure on held-out cases. If evidence remains inaccessible, report that status and withhold affected claims. Root scores are an engineering judgment, not a blinded statistical experiment. Model identity can be hidden for grading views but the parent orchestrator knows the assignment. One run per model/case is exploratory, not proof of general model superiority. A one-shot output means one author request with internal retrieval, planning, drafting and revision, not zero reasoning or zero verification.

## Preservation
Do not modify the existing manuscript, builder, or approved guides. Store trial artifacts here, the ten reference works in writing/ref_papers, and the final standalone instructions in writing/md/writing_introduction_and_literature.md. Read-only code checks under main are allowed if Paper 2 claims require them. New computational code belongs in the existing writing/.agent/worktree Git worktree.
