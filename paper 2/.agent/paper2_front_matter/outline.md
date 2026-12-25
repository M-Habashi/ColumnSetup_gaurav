# Paper 2 front-matter plan

The user authorizes drafting and applying the abstract, introduction and literature review. Existing Sections 2–4 and Appendix A remain the factual context. The separate instruction file is frozen. Title and target journal remain unspecified, so no publication-specific format or title is invented.

## Abstract propositions

1. Changing specimen stiffness can undermine the outer controller during hybrid simulation.
2. This study experimentally examines the mechanism established in Paper 1 and implements its stability-monitoring objective with displacement-based estimation and continuous controller scaling.
3. Physical identification compares initial and damaged states. Numerical calibration addresses sudden/gradual changes and wide/narrow excitation. Physical hybrid simulations compare fixed and adaptive controllers.
4. The fixed-controller test stops at about 4.7 s. The adaptive test completes the loading without a growing oscillation.
5. Floor-response errors are reported against a computational reference calibrated to the completed test's measured specimen response. This is not independent physical validation or a claim of uniformly accurate actuator tracking.
6. Close on the demonstrated experimental capability, without transferring Paper 1's switching proof or NCF guarantees to a different implementation.

## Introduction propositions and forward relations

Each paragraph must answer a question, not merely name a topic. Candidate literature below must be reconciled with the original-source research report before prose is finalized.

| Passage | Reader question and needed answer | Forward relation |
| --- | --- | --- |
| Introduction opening | Why use a physical component inside a computed structure? Establish hybrid simulation, the force return and displacement imposition, and structural testing purpose. | The interface must function as its specimen changes. |
| Introduction motivation | Why does initial controller tuning not settle reliability? Distinguish displacement tracking and stability, introduce the outer controller loop and its coupling with the specimen. | Prior work addresses these needs by different mechanisms. |
| Literature review: compensation | What can adaptive compensation already accomplish? Group representative benchmark/controller papers by updating plant descriptions or compensation parameters, not publication order. | Tracking adaptation supplies context but does not replace a quantified stability objective. |
| Literature review: monitoring and intervention | What stability information and interventions already exist? Credit energy-based online warning, integrated performance management and relevant physical interventions from their originals. Compare their assessed quantity and required information fairly. | Establish the particular outer-loop degradation mechanism and Paper 1's contribution. |
| Literature review: Paper 1 | What is already established by Paper 1? State the degradation-driven gain amplification, separate-factor NCF approach, stiffness updating and virtually demonstrated controller switching. | Physical implementation and verification are the present question. |
| Study scope and objectives | What does this paper experimentally examine and implement? State physical identification, displacement-based branches with initial identification, and continuous adaptive scaling. | Show exactly how the question is tested. |
| Study evaluation and section map | What evidence answers the question? Distinguish numerical calibration, physical identification, fixed/adaptive hybrid tests and the calibrated computational reference. Link to actual Sections 2–4 and Appendix A. | Section 2 begins the physical examination of degradation. |

An explicit `1.1 Literature review` and `1.2 Scope and objectives` can sit within Section 1 without renumbering the approved Sections 2–4. The final paragraph count follows the argument rather than a fixed template.

## Claim constraints

- Use the existing framework name, but do not assert that the current loop-only chordal computation equals Paper 1's separate-factor NCF margin.
- No first-ever monitoring, model-free, unqualified reference-free, all-frequency robustness, guaranteed safety or optimal-tracking claim.
- No equivalence between a low positive indicator and observed instability.
- Identify the computed floor responses and the calibrated reference when reporting response errors.
- Cite named authors beside every numbered citation. Use one reference list in first-appearance order.
- Use source evidence and original wording. Rhetorical benchmarks guide sequencing and attribution, not phrase copying or unsupported criticism.
