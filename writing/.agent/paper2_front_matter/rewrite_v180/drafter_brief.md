# Drafter brief: Paper 2 abstract and introduction (v180)

Root: `C:\Users\Victus\Desktop\folder_working\a purdue\aa reasearch\Gaurav Setup\ColumnSetup_gaurav\writing`

## Task

Rewrite the Abstract and Section 1 (1 Introduction, 1.1 Literature review, 1.2 Scope and objectives) of Paper 2. The v179 content is technically sound. Its problems are structure and flow: it opens on mechanics, the literature review reads as a catalogue, the gap is never stated, and the contribution mixes novelty with methods detail.

## Read first, in this order

1. `md/paper2.md`: central contribution, research question, gap, key results. This is the author's message.
2. `md/writing_introduction_and_literature.md`: Section 3 (structure rules) and "The abstract". Follow them.
3. `md/dodo-writing-preferences.md` and `md/writing_guide.md`: author style and citation rules.
4. `md/paper1.md`: vocabulary.
5. `.agent/paper2_front_matter/rewrite_v180/research_ledger.md`: the verified evidence. **Every limitation, comparison and gap sentence must stay within what this ledger supports.** Its Section 5 lists over-claims to avoid.
6. Current v179 text: `C:\Users\Victus\AppData\Local\Temp\claude\C--Users-Victus-Desktop-folder-working-a-purdue-aa-reasearch-Gaurav-Setup-ColumnSetup-gaurav\967c8006-8aa7-4ea0-98d6-2d61b6ffb574\scratchpad\v179_full.txt`. Lines 1–37 are the front matter to replace. Read Sections 2.1, 2.3, 2.4, the start of Section 3, and Section 4 to keep facts consistent and to avoid repeating Section 2.1 word for word.
7. Benchmark models for flow (abstract and introduction only): `ref_papers/P07/fulltext.txt`, `ref_papers/supporting/EEI2009/fulltext.txt`, `ref_papers/P11/fulltext.txt`, `ref_papers/P10/fulltext.txt`. Learn the moves and transitions. Do not copy sentences.

## Ledger-driven constraints (do not violate)

- Do not say [4]–[7] model the transfer system as delay only or are all linear. Supported: they predict stability of a chosen configuration before loading, mostly through delay (critical delay, stability boundaries), and they do not supply an online margin of the outer controller loop as the specimen changes.
- REFORM (Maghareh et al. 2020, key `maghareh`) includes self-tuning robust control and particle-filter updating, and its emergency decoupling is triggered by a negative run-time stability threshold on the compact tracking error. Credit the adaptation. Its evaluation is virtual, including 50% stiffness loss.
- Peiris et al. (`peiris`) is a stability-directed intervention (passivity damping) with a physical stiffening spring. Chen et al. 2026 (`chen`) is a fixed offline H∞ design.
- The tracking-adaptation works mostly adapt the command to improve tracking. Do not claim they ignore stability. Keep the low-displacement noise point attributed to Aguila et al. (`aguila`), with its high noise-to-signal conditional adaptation.
- Instability can damage the specimen or equipment (Gálmez and Fermandois). Repeating a test can be costly when specimens are damaged (Ahmadizadeh and Mosqueda). Do not write that a stopped test must always be repeated with a new specimen.
- Physical substructures are the components expected to be significantly nonlinear or difficult to model (Ou et al. 2020, new key `ou2020`).
- New references you may cite (keys): `bartl2020` (Bartl et al. 2020, power-flow supervision adjusts adaptive feedforward filters, physical nonlinear spring tests, no degrading specimen, no outer-loop NCF margin), `maghareh2020srcsys` (Maghareh, Dyke and Silva 2020, self-tuning robust control system for nonlinear RTHS, abstract-level aim only, cite only its broad aim), `ou2020`.
- The gap must be scoped like the ledger's recommendation: experimental verification of online estimation of the outer controller loop's stability margin coupled to controller adaptation during physical specimen stiffness degradation. No "never" or "first" claims. A measured "remains unverified" or "has not been verified experimentally" scoped to this specific combination is fine.

## Author style (mandatory)

- "hybrid simulation", never "RTHS" in prose. "initial", never "healthy". "adaptive controller", "adaptive factor λ", "outer controller loop", "transfer system", "specimen".
- No semicolons. No "whose". No "Moreover", "describe", "It should be noted". Impersonal voice, no "we".
- Every numeric citation sits beside the author name with a verb stating the contribution. Write citations as `{citet:key}` for "Name [n]" and `{citep:key}` only when the name is already in the sentence. Existing keys: silva, dyke, condori, wallace2005stability, maghareh2014switch, maghareh2017psi, gao2019stability, guo2014fei, ahmadizadeh2009eei, galmez, maghareh, chae2013, calayir, palacio2019, aguila, ning2020, ruiz2024, tsokanas2022, chen2015, peiris, chen, gomaa, plus the new ones above.
- Positive tone for this work, measured tone for the literature. Plain words. Sentences of roughly 15–25 words. Give the purpose of a choice where it appears.

## Targets

- Abstract: about 200–250 words, 8–11 sentences, following "The abstract" moves. The first three sentences must make clear that this paper experimentally verifies the Paper 1 mechanism and implements the NCF OSI with an adaptive controller.
- Introduction plus literature review plus scope: about 1000–1300 words. Keep about 20–25 distinct references. Drop or merge citations only where they add nothing to the argument, and say which.
- 1.2 Scope and objectives: open with the contribution mirroring the gap, two or three clearly separated contributions stated as contrasts with Gomaa et al., one or two sentences on the tests, and a roadmap. No estimator internals, no case list, no El Centro or scale factor, no reference-calibration details, no repeated abstract sentence. A short statement of the outcome (fixed controller stopped, adaptive completed) is allowed once, in the abstract only.

## Output

Write ONE file at the path given in your instructions. Contents:

1. The full draft (Abstract, 1 Introduction, 1.1 Literature review, 1.2 Scope and objectives) in markdown with `{citet:key}` citations.
2. A paragraph outline: for each paragraph, its reader question, its closing limitation or hand-off, and how the next paragraph's opening answers it.
3. A short list of citations dropped or added, with a reason each.
4. Any sentence in Section 2.1 or the start of Section 3 that the new introduction now duplicates and could later be trimmed.

Do not edit any other file. Do not spawn subagents. Do not run MATLAB.
