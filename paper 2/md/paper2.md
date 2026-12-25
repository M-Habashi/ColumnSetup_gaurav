# Paper 2 — Context

This file is the single working context for Paper 2: what the paper is about, the system it describes, its notation, and its wording rules. Write every sentence by [writing_guide.md](writing_guide.md). Paper 1 background and vocabulary are in [paper1.md](paper1.md).

## Co-author review

For the December 14 co-author round, follow the [workflow](../submittals/03_Coauthors_R1_2026-12-14/WORKFLOW.md) on each prompt. The tracker identifies the active Word master and item. Its revision state takes precedence over the historical drafting notes below.

## Current status

- **Working title:** TBD
- **Target journal:** Mechanical Systems and Signal Processing (MSSP, Elsevier), the venue of Patino et al. 2026 cascade-control paper (MSSP26-4867R1, accepted 2026-10-05). Hybrid journal: subscription route has no APC; Elsevier allows arXiv preprints at any time (check MSSP Guide for Authors before posting).
- **Status:** Drafting. Front matter rewritten in v180, conclusions not yet written
- **Last updated:** 2026-11-03
- **Manuscript:** `paper 2/manuscript2_journal.html` (built by `paper 2/.agent/build_manuscript2_journal.py`) and `paper 2/Paper2_Manuscript.docx`
- **Submittals:** every version sent out (Dyke rounds, co-authors, journal) is frozen in `paper 2/submittals/NN_<Who>_R<k>_<date>/` with `sent/`, `received/` and `response.md`; the log is `paper 2/submittals/README.md`. Address comments against that round's `sent/` copy.

## Central contribution

Author-stated message, 2026-11-03. Paper 2 experimentally verifies the gain-amplification mechanism that Paper 1 showed in virtual tests, on a physical, nonlinear and degrading specimen. It also presents an experimental implementation of the NCF OSI as a stability indicator that drives an adaptive controller, so the hybrid simulation can be completed as the specimen degrades.

## Research question and scope

- **Research question:** Does specimen degradation threaten the outer controller loop through gain amplification in a physical experiment, and can the NCF OSI be implemented from measured signals to adapt the outer controller so the planned hybrid simulation is completed?
- **Gap to state in the introduction:** among the reviewed studies, online estimation of the outer controller loop margin coupled to controller adaptation has not been verified experimentally while a physical specimen loses stiffness. Do not claim "first" or "never". Bartl et al. 2020 stabilized physical tests of a nonlinear spring through power-flow supervision while adaptation continued, so the gap is bounded to the margin of the outer controller loop and a degrading specimen. Paper 1 showed the mechanism and the indicator in virtual tests only, with a stiffness estimate and controller switching. Delay-based analyses assess the numerical substructure loop and miss gain amplification. Online indicators warn or decouple the substructures, which ends the test. Adaptive compensation targets tracking rather than the margin of the outer controller loop.
- **Specific objectives:**
  1. Identify the plant before and after anchorage damage with the same outer controller, and show gain amplification with little phase change (Section 2.3).
  2. Estimate the NCF margin of the outer controller loop online from the reference u and the measured displacement y, without an online stiffness estimate (Section 3.1).
  3. Scale the outer controller output by the continuous adaptive factor λ instead of switching controllers (Section 3.1.4), calibrated in numerical cases with a known margin (Section 3.2).
  4. Compare a fixed and the adaptive outer controller in physical hybrid simulations and compare the completed test with a calibrated reference frame (Section 4).
- **In scope:** single-actuator column specimen anchored to a concrete block, anchorage damage, three-story steel frame numerical substructure, El Centro record slowed by a factor of 10, target margin 0.4.
- **Out of scope:** multi-actuator tests, delay compensation design, nonlinear specimen behavior in the calibration cases (Appendix A).

## Key results for the front matter

| Result | Value | Location |
| --- | --- | --- |
| Lateral stiffness loss after anchorage damage | 7.20 → 5.38 MN/m, 25% | Section 2.3 |
| Loop-gain amplification | about 2.4, with little phase change | Section 2.3, Figure 3 |
| NCF margin | 0.59 at 35 Hz → 0.34 at 39 Hz, below the 0.4 guideline | Section 2.3 |
| Fixed outer controller | growing oscillation from 4.3 s, stopped at about 4.7 s | Section 4.3, Figure 9 |
| Adaptive outer controller | λ between 0.24 and 1.0, planned loading completed | Section 4.4, Figure 10 |
| Specimen nonlinearity in the adaptive test | about 3.4 kN/mm within ±1 mm, about 1.4 kN/mm beyond ±2.5 mm | Section 4.4, Figure 11 |
| Floor-response agreement with the reference frame | RMS errors 13.95–14.14%, peak errors 9.97–12.32% | Section 4.5, Table 4 |

## The system (learn this before writing)

**Hybrid simulation** splits a reference structure into two substructures:
- the **numerical substructure**, computed in real time and driven by the ground acceleration and the measured force
- the **physical substructure**, which is the specimen

The **transfer system** enforces compatibility and equilibrium at their interface by making the specimen follow the numerically computed response.

Blocks, and what each one does:
- **Numerical substructure**: computes the desired displacement d(t) from the ground acceleration and the measured force f_m(t).
- **Phase-lead compensator**: advances d(t) to give the reference u(t). It is designed to offset the transfer-system lag and improve tracking. It acts on the reference, outside the outer controller loop.
- **Outer controller C(s)**: user-designed and run on the real-time computer. It acts on the tracking error u − y and produces the command v(t) to the inner loop. In Paper 2 its output is scaled by the adaptive factor λ.
- **Plant H(s,k)** (Paper 1 calls it T): the transfer system plus the specimen, from command v(t) to measured actuator displacement y(t). In Paper 2, the **transfer system** means the inner-loop controller (the hardware PID), servo-valve, actuator and control–structure interaction. Account for all four when defining the transfer system. Explain them across clear sentences if needed. Do not repeat the inventory every time the term appears.
  - The servo-valve regulates the oil flow into the actuator.
  - The actuator converts hydraulic power into the displacement imposed on the specimen.
  - Control–structure interaction is the physical coupling between the actuator and the specimen, which makes the plant depend on the specimen dynamics.

Two loops:
1. **The numerical substructure loop** runs from the numerical substructure through the transfer system and specimen, and returns through the measured force f_m.
2. **The outer controller loop** runs from u to y: L = λ C H, with unity feedback.

**Paper 2's current formulation:**
- It estimates the loop directly from the measured u and y at each frequency, with no stiffness estimate.
- Its current NCF formulation retains separate plant $H(s,k)$ and scaled outer controller $\lambda C(s)$. Do not describe it as $P=L$ with $K=1$ or claim a capped margin. Check the current equations before explaining differences from [2].
- It replaces controller switching with a continuous adaptive factor λ.

## Terminology and notation

Use the project-level RTHS notation in the repository instructions unless this paper explicitly establishes a different convention.

- `λ` is the dimensionless adaptive factor that scales the controller output.
- `γ_n²(ω)` is the magnitude-squared coherence used in the estimator confidence.
- Evidence sources: direct identification b_id, output-power inference b_pow, and prior identification of the initial state b_0.

## Technical accuracy

- Use only established terms: hybrid simulation, numerical substructure loop, outer controller loop, inner loop, transfer system, specimen. Never invent names such as "hybrid loop".
- State causes correctly. Degradation does not "act on" anything. The specimen degrades, its stiffness decreases, and the dynamics of the outer controller loop change.
- Before introducing a method, quantity, setting, or equation, establish why it is needed if the reader cannot already infer that need. Let the reason lead into the specific quantities or operations used, and keep the explanation within what the subsection delivers.
- Check every technical statement against Paper 1 and the code in main/ before writing it. If unsure, ask rather than guess.
- Treat every statement in Paper 1 as correct (author, 2026-11-19). Do not narrow or re-verify a Paper 2 sentence that Paper 1 already supports, for example its classification of delay-margin studies as using a lumped pure time delay.

## Paper 2 wording

- Never use semicolons, in the paper or in these guides.
- Use "hybrid simulation", "experiment", and "initial". Call λ the "adaptive factor".
- Spell out "Figure N". Name each evidence source and its symbol when introduced.
- Link the estimator to the adaptive controller when explaining the framework. Present each designed component through its purpose.
- Avoid "describe", "It should be noted", and "Moreover" before a major idea. Keep references concrete and preserve wording the author has approved unless it needs correction.

## Editing the manuscript HTML

Before editing a manuscript HTML file, search it for `<meta name="review-workflow" content="enabled">`.
- If the flag is present, follow [REVIEW_WORKFLOW.md](../.agent/REVIEW_WORKFLOW.md) for versions, comments and the user's saved and unsaved edits.
- If it is missing or not "enabled", tell the user that this HTML file may not have a versions workflow, and ask before editing.

## Manuscript outline

Current headings (v180). Conclusions are not yet written.

1. Introduction: 1.1 Literature review, 1.2 Scope and objectives
   - Introduction order (v212): experiments and shake-table limits (Shing and Mahin 1984) → history of hybrid simulation (Hakuno et al. 1969, Takanashi et al. 1975) → substructuring and real time (Dermitzakis and Mahin 1985, Shing and Mahin 1983, Nakashima et al. 1992, Horiuchi et al. 1995) → actuator modeling and the outer controller loop in lineage order (Dyke et al. 1995 control–structure interaction → Carrion and Spencer 2007 parametric transfer-system model and outer controller → Silva et al. 2020 benchmark built on these) → degradation and instability, uncited general statement, then Ahmadizadeh and Mosqueda and the numerical mechanism of Gomaa et al. → high-level needs (safety through stability, more complex and highly nonlinear experiments) → literature in four groups (predictive analyses, online indicators, adaptive compensation, stability-directed interventions) → gap and two experimental questions → three contributions.
   - The abstract follows the same order in 13 sentences, about 280 words.
2. Problem formulation: 2.1 Motivation, 2.2 Experimental setup, 2.3 Effect of degradation on stability, 2.4 Problem statement
3. Online NCF stability indicator framework for adaptive control: 3.1 Framework architecture (3.1.1 direct identification, 3.1.2 output-power inference, 3.1.3 per-frequency fusion, 3.1.4 adaptive controller update), 3.2 Calibration
4. Experimental verification: 4.1 Reference structure and substructuring, 4.2 Ground motion and test implementation, 4.3 Fixed outer controller, 4.4 Adaptive outer controller, 4.5 Comparison with the reference structure
5. Appendix A: Assumptions and limitations

## Claims and evidence

For each important claim, record the supporting result, figure, table, source file, or citation. Do not promote an interpretation to a conclusion until its evidence is identified.

| Claim | Evidence | Source / location | Status |
| --- | --- | --- | --- |
| TBD | TBD | TBD | Open |

## Planned figures and tables

Record the purpose of each figure or table, not just its filename.

| Item | Purpose | Evidence / source | Status |
| --- | --- | --- | --- |
| TBD | TBD | TBD | Open |

## Open decisions and next actions

- Target margin b_tar = 0.40 follows the Paper 1 guideline (b ≥ 0.4). Table 1 and `paper2_bench` both use 0.4.
- Calibration damage model: output mixing of the two identified plants through the damage index δ(t), as in `OSI_tests/fable/fable_synthetic_suite.m`. Do not call it an in-between stiffness.

## Limitations and provenance notes

- Keep computational truth in the relevant files under `main/`.
- Link paper claims to reproducible analysis, saved results, or source literature whenever possible.
- Record assumptions, exclusions, and unresolved limitations rather than silently filling them in.
- Expected paper–code differences (accepted by the author 2026-10-20, keep the paper as written and do not raise them again):
  - Equation bosi uses the minimum of the fused curve. `paper2_bench/paper_osi.m` reports the second-smallest bin (`bs(2)`).
  - Equation gfit minimizes over g with no grid. The bench code searches a 25-value grid from 0.5 to 6.
  - Equation rho is 0/0 for an idle command. The code clamps it, which gives c_n = ε. The paper does not state this edge case.

## Revision log

| Date | Change | Reason |
| --- | --- | --- |
| 2026-09-21 | Created Paper 2 context file | Initial setup |
| 2026-09-21 | Set the simplified SOL-OSI page as the primary HTML | Clarified the default page |
| 2026-09-22 | Reserved `λ` for the adaptive factor and `γ²` for coherence | Avoided a notation conflict between controller adaptation and estimator confidence |
| 2026-09-30 | Merged writing.md into this file and renamed it from journal_paper.md | One Paper 2 context file |
| 2026-11-03 | Filled central contribution, research question, gap, objectives, key results and outline | The author stated the paper's message for the front-matter rewrite |
| 2026-11-03 | v180 front matter applied. The opening motivates hybrid simulation, the gap is bounded to the reviewed studies, and najafi2023, ou2020, bartl2020 and maghareh2020srcsys are added. condori and guo2014fei are no longer cited | Author approved the v180 draft |
| 2026-11-18 | Introduction order updated to v212. najafi2023 and ou2020 replaced by the historical originals (v211), carrion2007 added, Gálmez and Fermandois no longer cited in the introduction opening | Author comments on v210 and v211 |
| 2026-11-19 | v213–v214: literature paragraphs 1 and 2 rephrased by Sol 6.2. Paragraph 1 states the lumped pure time delay, and paragraph 2 states that the indicator demonstrations covered delay-caused instability, not gain amplification. Appendix B reproduces the Paper 1 indicator table (Z1–Z15) | Author requests on v212 and v213 |
