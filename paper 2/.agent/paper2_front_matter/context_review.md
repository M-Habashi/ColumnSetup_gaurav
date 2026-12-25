# Contextual review of Paper 2 front matter

Reviewed 3 November 2026 by a fresh Sol 6.1 high contextual reviewer.

**Verdict: needs revision for one inherited bibliography-status claim. The new Abstract and Introduction prose is ready at the evidence level stated below.** No required scientific or flow correction was found in the proposed passage. The bibliography correction does not require rewriting that passage or the protected methods and results.

Review inputs were `front_matter.json`, `new_refs.json`, `baseline_v177.html`, `study_contract.md`, `literature_evidence.md`, the five requested writing/context guides, and the actual originals identified below. The initial draft, writer's rationale, self-review, and benchmark reports/scores were not used as review evidence. Only this report was written. No children, manuscript edits, instruction edits, code changes, simulations, or physical runs were performed.

## Required finding

### R1. Remove the unsupported publication status from the inherited Paper 1 reference

**Location:** `baseline_v177.html`, `ref-gomaa`. This entry will remain in the unified bibliography because `new_refs.json` does not replace it.

**Exact affected entry:**

> Gomaa, M., Patino, E. D., Villamizar, J. N., Condori Uribe, J. W., and Dyke, S. J. (in press), “An online stability indicator for real-time hybrid simulation emphasizing physical substructure degradation,” author manuscript.

**Problem:** “in press” asserts an acceptance/publication status that the supplied original does not establish. The verified source is the submitted Rev1 author manuscript. Neither the file's modification date nor the virtual study's technical content establishes a publication year or acceptance. This is a bibliography evidence problem, not evidence that the paper has never been accepted.

**Original evidence:** `writing/ref_papers/P01_Gomaa_online_stability/paper1_full_manuscript.docx`, title/author front matter and body, opened directly, including native equation bookmarks `eq_37` and `eq_38`. Its scientific content and author list match the cited work. Its conclusion says, “Experimental validation of the proposed framework is currently in progress”. That statement establishes the evaluation boundary, not publication status. The companion `source.md` identifies the supplied file as `SCHM_Main_Manuscript_Rev1.docx` and explicitly does not assert a year or DOI.

**Smallest useful fix:** remove `(in press)` and identify the source as `submitted author manuscript, Rev1`, leaving the year unspecified. Alternatively retain a publication status only if an acceptance record or official publication record is supplied. Do not infer a year from the 2026 file timestamp. The new prose's attribution to Gomaa et al. needs no change.

## Optional style and metadata refinements

### O1. Prefer the original's full initials for Peiris

**Exact affected bibliography wording in `new_refs.json`:**

> Peiris, H., Bartl, A., du Bois, J. L., and Plummer, A. R. (2020)

The actual author-manuscript title page reads `L.D. Hashan Peiris`, and the saved Crossref author field also reads `L.D. Hashan`. The Bath cover's recommended citation shortens this to `Peiris, H`, so the supplied entry is identifiable and not a misattribution. For consistency with initials-based bibliography entries, `Peiris, L. D. H.` is preferable. No change to the in-text `Peiris et al.` is needed. The other authors, title, journal, volume, article number and DOI match the checked source. The [institutional original](https://researchportal.bath.ac.uk/files/204588868/Pure_Submission_Final_Manuscript.pdf) confirms the title-page spelling.

No optional sentence-level rewrite is necessary. In particular, extra abstract accuracy statistics, acronym expansions, and a longer gap statement would be choices rather than repairs to demonstrated reader difficulties.

## Context and progression checks

Each adjacent sentence pair and each paragraph boundary was read, including the entry into the existing Section 2.1. The paragraph-level record below summarizes that check. It does not replace a sentence-by-sentence reading with a heading-only assessment.

| Block | Reader progression and boundary assessment |
| --- | --- |
| Abstract | Practical interruption problem → experimental purpose → identified physical mechanism → displacement-based estimation and its retained references → adaptive intervention → numerical calibration → physical comparison and calibrated response reference → stopped versus completed loading. The final sentence ends on the physical outcome, as requested. The method detail remains understandable without equations. |
| `sec1-p1` | Introduces the partition, each substructure's role, displacement enforcement and measured-force return before requiring knowledge of either feedback loop. Its closing tracking requirement motivates the next paragraph's transfer-system explanation. |
| `sec1-p2` | Explains hydraulic action, control–structure interaction, the controlled plant and displacement feedback in that order. The final distinction between errors and stability supplies the question answered at the start of 1.1. |
| `s11-p1` | Benchmark tracking and structural-response criteria lead to the unavailable complete-structure reference and the resulting need for monitoring during a test. Both benchmark citations have a local purpose. |
| `s11-p2` | The energy comparison follows the monitoring need. Inputs and demonstrated warning behavior precede the comparison of assessed feedback paths. It credits an existing online warning without claiming that the method cannot detect other mechanisms. |
| `s11-p3` | Moves to monitoring changing specimen properties through model updating. It connects parameter uncertainty, critical-delay sensitivity, a tracking threshold and decoupling. The 50% stiffness-change example arrives after the monitoring/protection operation is clear. |
| `s11-p4` | Connects online estimation to compensation, then gives two purposeful examples. The final two sentences synthesize their tracking and structural-response evaluation rather than asserting an inability to monitor degradation. |
| `s11-p5` | Broadens the evidence to actual physical stabilization. The damping action, nonlinear test conditions and offline robust-control design are distinguished before continuous controller-output scaling is introduced as the present intervention. |
| `s11-p6` | Explains why that particular intervention is considered: the Paper 1 gain-amplification mechanism, assessed robustness, stiffness-based updating, controller transition and virtual evaluation. The closing physical question follows from that evidence boundary. |
| `s12-p1` | Answers the follow-on question through physical verification and the present implementation. Frequency-dependent excitation explains the need for the three branches before their weighting and connection to the adaptive factor. Initial identification and power-reference requirements are retained. |
| `s12-p2` | Separates physical identification, numerical calibration and physical hybrid tests. Output mixing is named accurately. The common slowed record and outcome comparison make the evaluation scope concrete. |
| `s12-p3` → existing 2.1 | Distinguishes tracking from structural-response agreement and labels the same-record calibrated reference. The section map is accurate. Existing 2.1 then supplies the physical consequences and specific identification motivation. There is some natural recap of the mechanism and virtual antecedent, but it serves that subsection's local experimental question. It does not justify changing approved 2.1 or deleting necessary introductory context. |

The Introduction, Literature review, and Scope and objectives headings each deliver their stated purpose. The text develops the two feedback paths before introducing loop monitoring. It credits prior monitoring, adaptation and physical intervention before positioning the Paper 1 follow-on study. No broad inability, first-ever, or superiority claim needs repair.

## Scientific and notation checks that passed

- **Length and register:** the abstract has 244 whitespace-delimited words. The introduction has approximately 1,100 words when each inline expression and citation placeholder is treated as one token. Both meet the requested ranges. No semicolons, `whose`, first-person claims, or instructional imperatives occur in the new prose.
- **NCF continuity:** the passage accurately attributes the separate-controller/plant construction to Paper 1. It does not say that the present loop-only chordal formula equals that construction. It imports no guaranteed NCF margin, gain/phase bound, physical true-margin trajectory, or adaptive stability proof. Calling the experimental extension an implementation of the NCF OSI *framework* is acceptable name continuity under the review scope.
- **Protected formula issue:** baseline Equations (1) and (4) use the loop-only chordal expression. Paper 1 Section 4 and native Equations (37) and (38) distinguish the separate-factor and scaled formulations. The already reported mismatch remains material. This review neither resolves it nor turns it into a request to redesign protected sections. The new passage does not add a false equivalence.
- **Identification result:** the abstract states an approximately 25% stiffness reduction and 2.4-fold amplification as the result of the damaged-state comparison. It does not present an isolated stiffness-only perturbation or a universal proportional law.
- **Estimator information:** reference displacement `u` and measured actuator displacement `y` are consistent with the outer-loop equations. The text retains initial identification and an initial output-power reference. It claims no online stiffness estimate, rather than model-free operation or absence of force measurements from the experiment.
- **Adaptation:** the indicator guides the adaptive factor `λ` scaling the outer controller output. Nothing transfers Paper 1's controller-switching proof to this intervention. The parsed inline `H_\infty` and `\lambda` each contain the proper single LaTeX command backslash.
- **Evaluation:** eight numerical cases are calibration cases, and their mechanism is output mixing of identified plants. The physical tests are single-actuator hybrid simulations, not independent full-frame experiments. The El Centro record is explicitly slowed tenfold.
- **Physical result:** the approximately 4.7 s stopping time is measured from shaking onset and is not called warning lead time. Completion without a growing oscillation is an observed outcome, not a universal safety guarantee. Physical observations are checked against the approved reported results, not represented as a new raw-data rerun.
- **Accuracy reference:** both the abstract and scope identify the complete-frame numerical reference as calibrated to the completed test's measured specimen history. The scope states that parameters are fixed before error calculation. No independent validation or high-precision actuator tracking is claimed.

## Actual originals and citation audit

The following originals were opened or their saved original-body retrievals read. Ledgers supplied locators rather than serving as independent proof of the claims. Selected relevant sections were checked, not every page of every paper.

| Citation | Actual version and relevant original locations | Review result |
| --- | --- | --- |
| Silva et al. | `writing/ref_papers/P08/original.pdf`, 40-page author preprint dated 6 February 2019, Updated_V23. Title page, Introduction, and Section 3.5, especially PDF p. 17. | Supports the interface-control arrangement, separate tracking/global criteria and normally unavailable reference response. The bibliography identifies the 2020 journal article. The body checked here is its preprint, not a newly verified final journal PDF. This difference is recorded rather than silently treating the file as the version of record. |
| Condori Uribe et al. | `writing/ref_papers/P02/original.pdf`, publisher article, 2023. Title page and Introduction, performance-criteria material on pp. 14 and 20, and physical implementation/identification in Section 5, pp. 20–21. | Author list, DOI, article number and physical multi-axial scope agree. Translation/rotation and identified uncertainty are supported. No independent whole-frame validation is attributed. |
| Gálmez and Fermandois | `writing/ref_papers/P07/original.pdf` and its original PDF text extraction, publisher article, 2020. Sections 2.2–2.3, results for constant delay and adaptive compensation, and conclusion on p. 13. | Supports feedback-force work versus numerical dissipated energy, model requirements, linear virtual evidence, early warning and separation of error from instability. |
| Maghareh et al., REFORM | `writing/ref_papers/P03/original.pdf`, publisher article, 2020. Native PDF pp. 4–8 for control, particle filtering, indicators, emergency action and virtual studies. Stored original text was also consulted for overview and conclusion. | Supports updated specimen parameters/uncertainties, critical-delay sensitivity, tracking threshold and protective decoupling. Studies 2–3 explicitly include a 50% stiffness reduction. The passage fairly acknowledges this close prior work. |
| Aguila et al. | `writing/ref_papers/P05/original.pdf`, publisher article, 2024. Title/overview, Introduction, Sections 2.3–2.4 on pp. 7–9 and conclusion on p. 15. | Authors and bibliographic identity agree. Delay/amplitude compensation and conditional adaptation for high noise relative to small displacement are supported. The text says “studied by”, preserving earlier ATS/CATS provenance. |
| Calayir et al. | Saved original publisher body in `research/new_sources/publisher_scope_and_version_checks.txt`, especially Section 2.4.2 and the Figure 11 discussion. Saved Crossref metadata independently matches authors, date, volume/issue and DOI. | Supports online least-squares coefficient updating and virtual uncertain-plant evaluation. The separately named `Calayir2025/web_original_retrieval.txt` contains a failed request, so it is **not** the supporting body file. No full-PDF reading is claimed. |
| Peiris et al. | `writing/.agent/intro_lit_benchmark/runs/P07/A/sources/Peiris2020.pdf`, complete peer-reviewed author manuscript with Bath cover. Sections 2.2–2.3, PDF pp. 8–9, physical experiments pp. 17–18 and conclusion p. 19. | Supports virtual damping acting on the numerical substructure, adaptive feedforward, a stiffening physical specimen and a step in numerical-substructure stiffness. These changes are not confused with physical specimen degradation. Metadata agrees, subject to optional initials refinement O1. |
| Chen et al. | `research/new_sources/Chen2026/complete_publisher_pdf_text.txt`, saved complete paginated text of the 18-page publisher PDF. Title/author/date material, Section 2.3, particularly original lines 385–391 on PDF p. 5, and physical Sections 4–5. | Supports offline optimization followed by fixed controller parameters, frequency-domain delay/amplitude objectives, and physical single/dual-actuator tests with nonlinear viscous dampers. Authors, 2026 year, article number and DOI agree. No binary-PDF or current notice clearance is claimed. |
| Gomaa et al. | `writing/ref_papers/P01_Gomaa_online_stability/paper1_full_manuscript.docx` and its original body extraction. Sections 2, 4–7 and native Equations (37)–(38). | Supports the mechanism, separate-factor definition, moving stiffness identification, controller transition and virtual evaluation. Publication status remains the required metadata repair R1. |

Paths beginning `research/` in this table are relative to `writing/.agent/paper2_front_matter/`.

Every new citation is named and locally relevant. The two current sources serve specific roles: Calayir supplies recent online adaptive compensation, and Chen supplies recent physical robust control designed offline. They are not padding for recency.

After removing the temporary familiarity note, global first appearance should be:

1. Silva
2. Condori Uribe
3. Gálmez and Fermandois
4. Maghareh, REFORM
5. Aguila
6. Calayir
7. Peiris
8. Chen
9. Gomaa
10. Vinnicombe
11. Bendat and Piersol
12. Dyke
13. Glover and McFarlane
14. Blackman and Tukey
15. Welch
16. Roberts
17. Di Matteo
18. Wu and Wang
19. Neumann

This is an integration expectation derived from the new placeholders followed by baseline citation targets. It is not a claim that the finished HTML has already been renumbered or rendered.

## Unresolved evidence and practical limits

- Paper 1's year, acceptance and publication status remain unestablished. R1 removes the unsupported assertion without inventing a replacement status.
- The known chordal/separate-factor mismatch remains in the protected manuscript. No new guarantee depends on it in the reviewed passage.
- The two large physical raw records were not independently recomputed or rerun in this review. Reported stiffness/gain and physical outcome statements were checked at the approved-manuscript/study-contract verification level. The passage does not imply replication.
- Current publisher retrieval of Calayir's body and version-notes page returned HTTP 429. A Wiley article open timed out, while indexed official publisher content remained discoverable. Saved original body passages support the used claims. The reported later MDPI HTML update and its exact changes were not independently reverified here. No notice-free status is certified for any source.
- Ahmadizadeh and Mosqueda (2009) remains an incomplete-formulation-access source in the research handoff. The passage makes no attribution to that unread formulation and no superiority claim over EEI. Its absence does not defeat this bounded physical-verification argument.
- The final integrated HTML, reference renumbering, and inline-math rendering await the root's version-workflow application. No browser rendering was undertaken for this read-only prose review.

There is no need to reopen the literature search, alter the approved method, or obtain another author approval merely to complete the authorized front-matter integration. Repair R1 and retain the stated evidence boundaries.
