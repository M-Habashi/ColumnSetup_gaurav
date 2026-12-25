# R2 independent source and guide review

**Verdict: material revision needed.** The argument structure and most source safeguards are usable. Before release, replace the tool-label shortcut for body access with a claim-level completion gate, make title-only delivery explicitly provisional, and give a practical stopping rule for inaccessible central originals. These are targeted revisions, not a reason to restart the completed writer trials.

The reviewed object is `reviews/input_snapshot.md`, SHA-256 `c168a5f260ffde2a825d122127d74229b12c185c0e9dd886c732f8d90eaf06d5`. Locations below are its physical line numbers. `input_metadata.json` reports 33 completed writing trials and identifies the frozen v3 hash. I did not inspect writers, grades, comparisons, other reviews, or the separate frozen-core file. Lines 39–75 are the assembly's four-stage writing core. Lines 3–37 add assembly status, invocation, Paper 2 context and deliverables. The metadata supports the fact of completed trials, not any model ranking or claim that every addition was tested. This review is a source-based assessment of the assembly and its Paper 2 wrapper, not an isolated writer trial or a regrade.

## Sources and review limits

I read the approved `writing/md/paper2.md`, `paper1.md`, `writing_guide.md` and `dodo-writing-preferences.md`. I used `writing/ref_papers/manifest.json` and `README.md` to locate P05–P07, then read the original publisher PDFs directly with local PyMuPDF extraction. I visually checked their introduction layouts and selected evaluation/conclusion pages. PDF page numbers below equal the printed article page numbers. Paragraph numbers count continuous body paragraphs within Section 1, ignoring abstract, headings, captions and page/column breaks.

- **P05:** Aguila, Li, Palacio-Betancur, Ahmed, Kovalenko and Gutierrez Soto, 2024, *Conditional adaptive time series compensation and control design for multi-axial real-time hybrid simulation*. Published version of record, 13 May 2024, DOI `10.3389/fbuil.2024.1384235`, 16 pages.
- **P06:** Quiroz, Gálmez and Fermandois, 2024, *Robust decentralized adaptive compensation for the multi-axial real-time hybrid simulation benchmark*. Published version of record, 8 July 2024, DOI `10.3389/fbuil.2024.1394952`, 18 pages.
- **P07:** Gálmez and Fermandois, 2020, *Online Stability Analysis for Real-Time Hybrid Simulation Testing*. Published version of record, 25 August 2020, DOI `10.3389/fbuil.2020.00134`, 14 pages.

All three original hashes match the manifest. I did not independently verify the bodies of their cited predecessors, obtain supplementary files, run their code, inspect Paper 2 implementation/results, or perform new literature discovery/editorial-notice searches. No Scite request was made. No access blockage prevented this assigned review. Reading a paper's report of its predecessor supports analysis of its rhetorical attribution, not verification of that predecessor's technical result.

## P05 paragraph map and citation moves

| Introduction paragraph and anchor | Role and progression |
| --- | --- |
| 1, p. 2 left column, opening about benchmark control problems | Establishes the research community's need for common testbeds. Moves through structural-control benchmarks and applications, then motivates flexible experimental techniques and hybrid simulation. This starts with benchmarking rather than a single physical failure mechanism. The long application catalogue is an example to evaluate, not a required opening pattern. |
| 2, p. 2 lower left to upper right, opening about multiple actuators | Establishes the need for three-dimensional behavior. Contrasts pseudo-dynamic loading with real-time rate effects. This supplies a reason for RTHS before the definition in the next paragraph. |
| 3, p. 2 right column, opening defining RTHS | Explains physical/numerical partitioning and relevant specimen examples. Introduces transfer-system tracking, the single-actuator benchmark, a feedforward/feedback approach and a tracking-control review. The literature narrows from applications to the immediate control problem. |
| 4, p. 2 lower right to p. 3 upper left, opening defining maRTHS | Connects multi-directional loading to actuator assemblies and compensation. Identifies the virtual maRTHS benchmark as the evaluation setting, states a broad control-evaluation purpose, and introduces decoupled PID/CATS and MPC approaches. It ends with method composition rather than a detailed results claim or a separate roadmap. |

Three instructive citation moves:

1. **Concrete examples establish why the method is needed.** In paragraph 3, p. 2 right column, names such as Yuan et al. (2017) appear next to their respective specimen examples, rather than after the whole list. Each attribution assigns an application to an identifiable source. The paragraph then moves from the selected specimen to the need for effective transfer-system tracking. This is a useful citation-to-next-proposition link, but it does not establish those predecessors' bodies or justify importing every example into Paper 2.
2. **A testbed attribution narrows the comparison.** In paragraph 3, p. 2 right column, Silva et al. (2020) is named immediately before the description of the single-actuator three-story benchmark. Fermandois (2019) is then named before the model-based compensation discussion. The following feedforward/feedback sentences remain within that attributed source discussion. The sequence moves from a common evaluation platform to a control mechanism and then prepares the multi-axial extension.
3. **A review serves as a synthesis bridge.** Paragraph 3 ends by naming Palacio-Betancur and Gutierrez Soto (2023) with the claimed tracking-control review and benchmark comparisons. Its placement closes the single-actuator discussion before paragraph 4 introduces maRTHS. A review can orient the literature structure, while detailed claims about individual methods still need their originals.

**Body check of the paper's own evaluation:** Section 2.1, pp. 3–5, supplies the benchmark, linear-frame assumptions and evaluation criteria. Sections 2.3–2.4, pp. 5–11, give the decoupled PID/CATS, CATS/LQG and CATS/MPC designs and tuning. Section 3, pp. 11–15, and Table 4, p. 10, compare tracking, estimation and global-response errors for the virtual benchmark. The main displayed case uses 0.3-scaled El Centro input. Page 15 reports a supplementary Kobe analysis, which I did not inspect. Section 4, p. 15, summarizes the virtual evaluation and places physical case studies in future work. It is not evidence that the proposed control designs received new physical-testbed validation here.

Two cautions make this a useful completion-gate example. The abstract calls MPC coupled, whereas the introduction ending calls it uncoupled. The state-space formulation and diagram in Section 2.4.2, pp. 9–10, should govern a detailed architecture attribution. Also, Section 3 contains broad favorable summaries that need metric-level checking against Table 4. For example, the CATS/MPC first-actuator normalized error is 6.15% versus 4.82% for LQG, while its second-actuator value improves. The upper-floor criteria also do not all favor the proposed designs. Publication does not make every summary a safe general superiority claim.

## P06 paragraph map and citation moves

| Introduction paragraph and anchor | Role and progression |
| --- | --- |
| 1, p. 1 below Section 1 to p. 2 upper left | Establishes RTHS partitioning, rate-dependent testing and the practical reason to test selected components. |
| 2, p. 2 left column, opening about actuators imposing numerical response | Explains force feedback, compatibility/equilibrium and synchronization. Reviews fixed/model-based compensation and leads to model uncertainty as a reason for adaptation. |
| 3, p. 2 left column, opening about adaptive compensation | Groups adaptive approaches by model representation and parameter-update mechanism. This supplies alternatives rather than declaring the proposed method necessary immediately. |
| 4, p. 2 bottom left to top right, opening about realistic experiments | Moves from RTHS to multi-axial testing, coordinate transformations, coupling and MIMO control. Connects the expanded physical interface to the need to evaluate compensation beyond single-actuator problems. |
| 5, p. 2 right column, opening about displacement control | Compares centralized and decentralized control by coordinates, interaction treatment and tuning complexity. Presents coupling as the condition relevant to the comparison. |
| 6, p. 2 right column, opening introducing RoDeAC | States the proposed approach, benchmark setting, reason to avoid initial specimen identification, adaptation and offline calibration concept. Claims about uncertain/time-varying properties belong to this proposed approach and its actual evaluation scope. |
| 7, p. 2 lower right to p. 4 upper left, section roadmap | Separates the virtual problem, RLS methodology, calibration, numerical results and conclusions. Page 3 contains figures, not an extra introduction paragraph. |

Three instructive citation moves:

1. **Physical requirements precede the control literature.** Paragraph 2, p. 2 left column, places Dermitzakis and Mahin (1985) after interface compatibility/equilibrium, then Horiuchi et al. (1996) after the synchronization concern. These citations attach to distinct propositions and prepare the ensuing list of compensation mechanisms. The rhetorical lesson is to establish why control is needed before enumerating controllers.
2. **Sources are grouped by an actual comparison axis.** Paragraph 3, p. 2 left column, places Tao and Mercan (2019) and Xu et al. (2019) beside the FEI-based approaches, and Chae et al. (2013) and Palacio-Betancur and Gutierrez Soto (2019) beside time-series estimation. Attribution is local to each mechanism. That structure supports the next question of how compensation transfers to a multi-actuator setting. It is stronger than an unrelated one-sentence history per paper.
3. **A review organizes a contrast without replacing the originals.** Paragraph 5, p. 2 right column, cites Najafi et al. (2023) immediately after introducing centralized/decentralized approaches, then places Fermandois and Spencer (2017) beside centralized Cartesian treatment and Najafi et al. (2020) beside decentralized actuator-coordinate compensation. The comparison prepares the proposed decentralized approach in paragraph 6. The uncited broad caution about strong coupling still needs independent evidence before reuse as a limitation claim.

**Body check of the paper's own evaluation:** Section 2.3.2, p. 10, defines the coupled plant and a family of perturbed FRF models. Sections 3–4, pp. 10–13, give the RLS compensator, separate per-actuator adaptation, offline initialization and forgetting-factor selection. Section 5, pp. 14–17, evaluates the nominal and 100 perturbed plants with three earthquake inputs. The paper explicitly reports real-time MATLAB/Simulink Desktop Real-Time simulations on p. 14. Its Table 2 and Section 5.2 distinguish tracking/estimation improvement from upper-floor response errors, which can be larger than the virtual baseline. Section 6, p. 17, explicitly places physical-testbed validation in future work. Therefore, real-time virtual evaluation is supported, physical implementation of this proposed compensator is not established by this article. I did not read the entire geometry/kinematics derivation on pp. 5–9 or its supplements.

## P07 paragraph map and citation moves

| Introduction paragraph and anchor | Role and progression |
| --- | --- |
| 1, p. 1 below Section 1 | Introduces structural testing, shake-table cost/capacity and the practical role of RTHS. |
| 2, p. 1 to p. 2 upper left | Defines the physical/numerical partition and the computational-displacement/actuator/force-feedback sequence. |
| 3, p. 2 left column, opening about synchronization | Links transfer-system dynamics and interaction to amplitude/delay error. Reviews offline stability analyses, then states the authors' grouped limitations concerning linear systems, experimental properties and online use. These are claims made by this source, not independently verified findings about all predecessors. |
| 4, p. 2 left column, opening about compensation methods | Reviews fixed and adaptive compensation by mechanism and introduces the compensation used later in the numerical application. |
| 5, p. 2 upper right, opening about residual synchronization errors | Establishes a need for online monitoring despite compensation, especially when a reference response is unavailable. |
| 6, p. 2 right column, opening about online indicators | Distinguishes tracking/error indicators from the stability question. Discusses FEI and EEI and motivates an interpretable stability-warning criterion. |
| 7, p. 2 right column, opening introducing energy analysis | States the indicator and its early-warning purpose, then maps the numerical benchmark, adaptive-compensation scenarios, results and conclusions. Method, evaluation and roadmap are combined in one ending paragraph. |

Three instructive citation moves:

1. **The foundational citations attach to different parts of the signal path.** Paragraph 2, p. 1, places Nakashima et al. (1992) after the partition definition. The same paragraph closes on p. 2 left column with McCrum and Williams (2016) after the feedback-force/next-step explanation. The first establishes the testing concept, while the second anchors how the simulation advances. This prepares the synchronization problem rather than dropping citations onto a general claim about this work.
2. **A literature sequence supports a bounded comparison, but its scope must be checked.** Paragraph 3, p. 2 left column, names Wallace et al. (2005a), Mercan and Ricles (2008), Maghareh et al. (2017), and Gao and You (2019) immediately before describing each analysis. It then groups them under three limitations. That is an identifiable attribution chain, but its generalized limitation is precisely the part that cannot be inherited without opening each original.
3. **The citation supplies the alternative before the gap is stated.** Paragraph 6, p. 2 right column, names Guo et al. (2014) with FEI and Ahmadizadeh and Mosqueda (2009) with EEI, with Xu et al. (2019) beside the online FEI implementation. Each contribution precedes the authors' assessment of what it does not answer. The following paragraph introduces SW. The useful move is capability → remaining reader question → purpose, not a blanket assertion that existing monitoring fails.

**Body check of the paper's own evaluation:** Sections 2.2–2.3, pp. 3–4, derive numerical-substructure energy balance and the feedback-work/dissipation indicator. Section 3, pp. 4–6, defines a linear virtual benchmark, energy calculation and a critical-delay reference. Section 4.1, pp. 6–8, compares constant delays, SW and EEI. Section 4.2, pp. 8–13, uses an actuator model, sensor noise and different adaptive-compensation gains. Section 5, p. 13, states that SW requires measured experimental force and numerical-substructure information, does not require an experimental-substructure or transfer-system model, and is not an accuracy guarantee. It explicitly limits demonstrated effectiveness to linear systems and places nonlinear/physical validation in future work. This is substantive reference-response-free monitoring evidence, not proof of monitoring every internal feedback loop or of a general outer-controller robustness margin.

## Ranked findings and minimal proposed wording

Findings 1–4 concern factual/source completion requirements. Findings 5–6 make the workflow more actionable. Findings 7–8 concern scope and style. Proposed wording is for the parent author's consideration. Nothing in the frozen guide was edited or retrial-tested here.

### 1. Replace the fulltext-label shortcut with a completion gate — required, core

**Guide quotation/location:** line 53, “Scite source=fulltext counts as body access.” The same line requires “the original overview and the specific method/result supporting it.”

**Problem:** Body access, relevant body availability and completed reading are different states. A label can accompany a partial response, omitted tables/equations, or a paged response that has not been collected completely. The current phrase is too easy to use as an evidence-completion stamp. P05's introduction/abstract architecture discrepancy and Table 4 versus broad Section 3 summaries show why even available overview prose is insufficient. P06 Section 5 and Conclusion establish the virtual/physical distinction that its broad introductory wording alone cannot settle.

**Minimal replacement:** “Record access and reading separately. A fulltext label identifies a retrieval type, not completion. For every central claim, confirm that its relevant complete body sections, figures and tables are available and read. Check the abstract, introduction and conclusion against the supporting method/results. Finish paged retrieval and inspect the original where extraction is incomplete or ambiguous. Record the actual sections/pages and version read.”

No instruction can supply a source that is unavailable. If it remains inaccessible, the claim gate stays open.

### 2. Make the title-only deliverable exception explicit — required, wrapper plus core interaction

**Guide quotation/location:** line 5 correctly says “A title alone supports a provisional outline and research questions.” But line 33 requires “A complete refined introduction”, line 47 says to “end with one concrete contribution-and-evaluation paragraph”, and line 75 again requires “complete refined introduction/integrated review”.

**Problem:** These can pressure a writer to complete an unknown contribution/evaluation despite the correct title safeguard. The attached probe shows that the hypothetical title supplies no monitored quantity, signal set, intervention or validation result. P05 paragraph 4, P06 paragraph 6 and P07 paragraph 7 have concrete endings because their actual bodies supply the missing facts.

**Minimal addition after line 35:** “For a title-only request, deliver the provisional paragraph outline, literature questions and exact missing study facts. Complete the contribution/evaluation paragraph and manuscript prose after those facts are verified. An unknown study fact remains an audit item, not an invented result or gap.”

This clarifies delivery, rather than treating the current title sentence as absent.

### 3. Add a practical search/access stopping rule — required, core

**Guide quotation/location:** line 51, “Use relevant complete local originals, then Scite and targeted publisher/author-repository searches.” Line 55, “Try lawful fallback access”. Line 59 correctly says unread central alternatives keep affected claims provisional.

**Problem:** There is no operational point for deciding that reasonable acquisition is complete. A writer can repeatedly retry a quota-blocked service, over-search for tangential citations, or quietly substitute broad benchmark papers for a missing central method. The three assigned originals are already local. P07 is substantially closer to a monitoring claim than P05/P06, even though those are recent RTHS papers. Its online force-based capability makes it a comparison that cannot simply be replaced by additional controller papers.

**Minimal addition after line 59:** “Stop source search when the central claim/comparison rows have direct evidence and a targeted search for the nearest contrary or overlapping method adds no unresolved central lead. For an inaccessible central original, check the relevant local archive, publisher and a plausible author/institutional repository, plus any supplied lawful route. Record the routes tried once. Stop on a known quota block. If access remains unresolved, deliver the supported argument with the affected novelty/superiority claim withheld or provisional and name the exact missing original. Do not substitute a broad review for that evidence or keep retrying indefinitely.”

This is a task-scoped stopping rule, not proof of exhaustive field coverage or an arbitrary required source count.

### 4. Compare the actual assessed loop and information requirements — required factual distinction, mostly a clarification

**Guide quotation/location:** line 23, “The current method estimates the loop from u and y without a stiffness estimate”. Line 51 lists comparison axes beginning with “the assessed quantity, physical mechanism, available signals”.

**Problem:** The wrapper's controller/loop distinctions are consistent with the approved context. The remaining risk is treating reference-free monitoring, no stiffness estimate and no experimental-plant model as equivalent novelty claims. P07 Sections 2.2–2.3 and 5 already establish an online indicator based on numerical-substructure information and measured force without requiring an experimental/transfer-system model. P05/P06 address tracking compensation, which answers a different immediate question. The title cannot decide which is central.

**Minimal replacement in line 23:** “The current method estimates the outer controller loop from its reference u and measured displacement y, without a stiffness estimate.”

**Minimal addition to line 51:** “Include the assessed loop boundary and each signal/model requirement. Define what ‘reference-free’ excludes in the present study. Credit existing online indicators before identifying a different mechanism, monitored loop or evaluation condition.”

Keep the separate plant H(s,k) and scaled controller λC(s), phase lead outside the outer controller loop, continuous adaptive factor, and Paper 1's virtual switching evidence as already specified. The approved context also requires the inner-loop controller, servo-valve, actuator and control–structure interaction when defining the transfer system. No new technical result or code verification is asserted here.

### 5. Put citation work at every stage without repeating the search — actionable clarification, core

**Guide quotation/location:** line 32 requests an outline with “supporting sources”, line 47 makes that outline provisional, and line 49 starts evidence gathering. Line 71 requires checking central sentences against the ledger.

**Problem:** The order is sensible, but the status of a source in the initial outline is not explicit. A title-only writer could populate it with guessed citations. A later paragraph repair can also leave a citation attached to a proposition it no longer supports. P05 paragraph 3 changes roles from specimen examples to testbed to compensation to review. Citation identity alone does not say which proposition it supports.

**Minimal addition after line 47:** “At Stage 1, mark source needs and any known leads without treating unread leads as evidence. At Stage 2, verify sources for the planned propositions. During Stage 3 and every repair, add or recheck evidence when a proposition changes. At Stage 4, reconcile the prose, named citations, bibliography and claim ledger.”

This makes citation gathering iterative while keeping acquisition logs out of the prose.

### 6. Keep claim-changing uncertainty in the prose — clarification to prevent audit/prose conflict, core

**Guide quotation/location:** line 65, “Keep search history, access caveats and corrections to false priority claims in the audit.” Line 67 correctly says “Keep scientific qualifications where they affect the claim”.

**Problem:** The second instruction should explicitly govern the first. P06 Section 6's pending physical validation and P07 Section 5's linear-system demonstration alter what a source can support. Those scientific limits cannot disappear into an audit while the prose claims general or physical validation. Conversely, the manuscript need not narrate failed downloads or announce that a discarded priority claim was corrected.

**Minimal replacement of the last sentence at line 65:** “Keep retrieval attempts, quota history and revision administration in the audit. Keep the scientific scope needed for a true claim in the prose. An unresolved central source requires narrowing or withholding the affected claim, even when its access record stays in the audit.”

The guide already contains the correct principle. This removes an avoidable ambiguity.

### 7. Add a review-genre branch — scope clarification, not a demand for new experiments

**Guide quotation/location:** line 41, “Write a complete engineering-paper introduction and integrated literature review”, and line 47, “one concrete contribution-and-evaluation paragraph”.

**Problem:** This works for the empirical research-paper task. If reused for a standalone review, it can invite an invented method/evaluation campaign or force every literature strand to become a competitor's deficiency. The assignment includes a review among the ten primary works, but I did not open P09 and make no independent assessment of its synthesis. P05 paragraph 3 and P06 paragraph 5 demonstrate legitimate use of a review to organize a field, distinct from direct primary-method verification.

**Minimal addition after line 41:** “For a review article, establish the review question, scope, selection basis and synthesis axes. End with its verified synthesis contribution and organization rather than inventing an experimental campaign. Use primary originals for detailed method claims and identify a review's own comparative synthesis as synthesis.”

A research introduction can integrate literature without adopting a systematic-review protocol. The branch should follow the requested genre.

### 8. Label author-specific style and retain structural flexibility — optional style clarification

**Guide quotation/location:** line 65, “Every prose citation ... names the author beside the reference number”. Line 47 prescribes a single ending paragraph. Line 67 prohibits semicolons and “whose”.

**Assessment:** Named authors beside every number are an explicit approved Paper 2 preference and should be retained. They are not a universal evidence standard. The assigned originals use author-year parenthetical groups as well as narrative attributions. Good placement means that the supported proposition and source identity are clear, irrespective of a publication's house style. P06 separates contribution and roadmap, P07 combines them, and P05's ending introduces methods without reporting a full evaluation summary. These are useful roles, not one required paragraph count. No source's published style overrides the author's preferences.

**Minimal addition after line 67:** “These voice, punctuation and author-plus-number rules follow this author's preferences. For another author or journal, preserve clear attribution while applying the requested style. The proposed ending is a default role sequence and may span a contribution/evaluation paragraph and a short roadmap. Several named sources may support one genuine synthesis sentence, with each number beside its author.”

This preserves the tested attribution behavior while avoiding a universal claim about good scientific writing.

## What passes and what remains untested

The practical-problem → necessary background → comparison → bounded purpose progression is well supported by these originals, with different paragraph layouts. Lines 55–59 correctly separate abstract scope, original-body evidence, unresolved leads and bounded comparisons. Lines 63–75 correctly prioritize propositions, consistent comparison axes and repair in context. The wrapper correctly loads the approved guides, distinguishes actual Paper 2 work from controlled reconstruction, respects current research rather than trial cutoffs, and puts computational claims behind evidence verification. No semicolon or named-citation preference should be weakened merely because these published papers use another style.

The attached title-only probe remains provisional and imports no Paper 2 facts. The citation probe uses P06 and P07 for their own contributions, connects compensation to a separate monitoring question, and withholds a gap claim pending an exact matched comparison. Neither probe is a new controlled writer trial. The wrapper additions and all proposed clarification wording remain reviewed but not isolated-trial-tested. There is no basis here to name a winning model or to claim that wording fixes unavailable source access.
