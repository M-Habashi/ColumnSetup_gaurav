# Purposeful literature additions for Paper 2

Research-only handoff, 2026-11-03. Seven additions to the v178 introduction/review coverage are recommended below. Dyke (1995) already has a methods-bibliography entry, so these correspond to six new bibliography identities and one existing identity brought into the introduction. P07, REFORM and Paper 1 are bridges, not counted additions. This is a source audit and integration plan, not a revised manuscript or a proposed replacement passage.

## Scope and evidence policy

Read `writing/md/paper2.md`, `paper1.md`, `writing_guide.md`, `dodo-writing-preferences.md` and `writing_introduction_and_literature.md`, together with the current `front_matter.json`, the relevant study-contract sections and existing literature ledger. Those files remain unchanged. The explicit task authorization permits scientific attributions supported by original-author abstracts and trusted fulltext citing accounts even when the original body is inaccessible. That authorization governs this research handoff without modifying the frozen writing instructions. Evidence classes below identify what was actually read, rather than treating every source as a complete-body reading.

The study remains physical verification and experimental implementation of Paper 1: physical identification, three displacement-estimation branches, continuous scaling by lambda, eight numerical calibration cases, two fixed/adaptive physical hybrid tests, the same El Centro record slowed tenfold, and a same-record calibrated numerical reference. Paper 1 supplies the established degradation-related outer-controller mechanism. Its controller-switching guarantees are not transferred to the continuously scaled implementation. The existing separate-factor/chordal formulation issue is outside this refinement and was not investigated or revised.

No children, email, Scite calls, MATLAB, physical runs, manuscript edits, builder edits, guide edits or changes under `main/` were made. Scite remains quota exhausted until December 1. The existing EEI fulltext email request needs no duplicate request here.

## Compact integration map

| Reader question and current location | Additional source keys | Exact purpose in the argument |
| --- | --- | --- |
| Why does the specimen affect the controlled plant? `sec1-p2` | `dyke` | Ground control–structure interaction in the established hydraulic actuator/structure feedback mechanism. |
| How is stability considered when designing the numerical substructure loop? One compact paragraph after `s11-p1` | `wallace2005stability`, `maghareh2014switch`, `maghareh2017psi`, `gao2019stability` | Explain critical-delay analysis, dependence on partitioning and structural properties, and extension to MDOF configurations. Group by design question, not a chronological catalogue. |
| What is already measured online, and what does each quantity mean? Lead into or expand `s11-p2` | `guo2014fei`, `ahmadizadeh2009eei` | Credit frequency-domain tracking assessment and energy-balance error monitoring before the existing SW discussion. Distinguish tracked quantities before discussing an outer-controller margin. |
| Why does the literature lead to Paper 1 and this experiment? Existing `s11-p6` and scope section | Existing `gomaa`, with the additions above as context | Retain Paper 1's specific gain-amplification mechanism, then the physical verification and displacement-based implementation. Do not invent a broad absence or priority claim. |

Use the design sources together to explain how delay tolerance depends on the selected system. Use FEI, EEI and the existing SW/REFORM coverage to distinguish tracking error, energy error, energy warning and model-based sensitivity. This supplies the needed comparison without expanding the historical background into a separate survey. Nothing here requires filling the benchmark median citation count.

## 1. Dyke et al. (1995): control–structure interaction

**Builder key:** `dyke`, already present in the builder. Reuse it rather than creating a duplicate reference.

**Metadata:** S. J. Dyke, B. F. Spencer Jr., P. Quast and M. K. Sain. *Role of Control-Structure Interaction in Protective System Design*. Journal of Engineering Mechanics 121(2), 322–338, February 1995. DOI [10.1061/(ASCE)0733-9399(1995)121:2(322)](https://doi.org/10.1061/(ASCE)0733-9399(1995)121:2(322)). [Publisher record and abstract](https://ascelibrary.org/doi/10.1061/%28ASCE%290733-9399%281995%29121%3A2%28322%29).

**Exact supported claim:** Dyke et al. developed a hydraulic-actuator model that identifies a natural velocity-feedback path coupling actuator dynamics to the attached structure.

**Evidence quotation, 18 words:** “a natural velocity feedback link is shown to exist which tightly couples the dynamics of the hydraulic actuator”.

**Basis and location:** Primary publisher abstract, read through the indexed ASCE record. Original full body was not read. The same abstract explicitly identifies coupling to the attached structure. P01's introduction and bibliography [8], P07 p. 2 and P09 bibliography [33] corroborate identity and relevance. A direct ASCE open returned 403 after the indexed abstract had been obtained. The abstract remains the claim basis.

**Paragraph role:** Support the definition of control–structure interaction in `sec1-p2` and why the plant includes the specimen.

**Fair limits:** This is a protective-system modelling result, not experimental evidence for the particular anchorage damage in Paper 2. The cited abstract supports the coupling mechanism, not a quantified gain change or a guarantee for the present controller.

## 2. Wallace et al. (2005): delay stability of the force-feedback coupling

**Builder key:** `wallace2005stability`.

**Metadata:** M. I. Wallace, J. Sieber, S. A. Neild, D. J. Wagg and B. Krauskopf. *Stability analysis of real-time dynamic substructuring using delay differential equation models*. Earthquake Engineering & Structural Dynamics 34(15), 1817–1832 (2005). DOI [10.1002/eqe.513](https://doi.org/10.1002/eqe.513). [Publisher metadata/abstract](https://onlinelibrary.wiley.com/doi/abs/10.1002/eqe.513) gives first publication on 26 July 2005. [Complete author-hosted original](https://empslocal.ex.ac.uk/people/staff/js543/documents/MSNWK05.pdf).

**Exact supported claim:** Wallace et al. represented delayed substructure-force feedback with a delay differential equation and determined critical delays for a linear mass–spring example, with experimental assessment of delay compensation.

**Evidence quotation, 13 words:** “techniques to determine the critical delay beyond which the substructured system is unstable.”

**Basis and location:** Primary original body, complete 16-page author-hosted manuscript downloaded to `evidence/Wallace2005_DDE_author_repository.pdf`. Relevant Sections 2–3 and 4–5 were read. Section 2, PDF pp. 3–4, places the delay in the restoring-force feedback. Section 3 treats characteristic roots and numerical stability calculations. Section 5, PDF pp. 14–15, summarizes analytical/numerical solutions and experimental assessment. PDF p. 4 was also visually inspected. This author manuscript has 2004 copyright/template footers and provisional journal pagination. Cite the verified 2005 publication metadata, not the template year, and do not call the acquired PDF the final journal version.

**Paragraph role:** Establish what a critical-delay calculation assesses in the numerical substructure loop before discussing online monitoring.

**Fair limits:** The worked physical substructure is a spring and the mass is in the numerical model. Do not inherit P01's introductory classification of this example as a physical mass-and-stiffness substructure. Its critical delay is not the present outer-controller NCF margin. The experimental component also prevents describing established delay-stability work as wholly virtual.

**Identity correction:** The pre-existing `intro_lit_benchmark/runs/P08/A/Wallace2005.pdf` is *An adaptive polynomial based forward prediction algorithm for multi-actuator real-time dynamic substructuring*, DOI 10.1098/rspa.2005.1532. It is not this DDE stability paper. That existing file was not changed. An extracted copy is explicitly labelled `evidence/Wallace2005_compensation_NOT_DDE.txt`.

## 3. Maghareh et al. (2014): stability-switch design criterion

**Builder key:** `maghareh2014switch`.

**Metadata:** Amin Maghareh, Shirley J. Dyke, Arun Prakash and Jeffrey F. Rhoads. *Establishing a stability switch criterion for effective implementation of real-time hybrid simulation*. Smart Structures and Systems 14(6), 1221–1245 (2014). DOI [10.12989/sss.2014.14.6.1221](https://doi.org/10.12989/sss.2014.14.6.1221). [Publisher record](https://www.techno-press.com/papers/18791). Existing local Crossref metadata gives issue publication on 25 December 2014. [Author-hosted journal-layout original](https://engineering.purdue.edu/~jfrhoads/Publications/SSS_2014.pdf).

**Exact supported claim:** Maghareh et al. developed a stability-switch criterion and design diagrams relating feedback delay and structural partitioning to feasible RTHS configurations, and demonstrated their use in physical and numerical studies.

**Evidence quotation, 7 words:** “serves as an experimental design guideline associated”.

**Basis and location:** Primary original body. Complete original already available at `writing/.agent/intro_lit_benchmark/runs/P07/A/sources/Maghareh2014.pdf`. Reread modelling/formulation in Sections 2–3, especially printed pp. 1224–1225 and 1228–1230, Section 5.1 at pp. 1238–1240, and conclusions at p. 1242. The physical-experiment page 1238 was visually inspected. Page-labelled extraction is `evidence/Maghareh2014switch_local_original.txt`. Section 3 includes numerical and physical mass, damping and stiffness in the delayed-force model. Section 5.1 presents a whole-structure shake-table test, reference-model simulation and physical RTHS as its illustrative experiment.

**Paragraph role:** Connect a stability boundary to partition selection and transfer-system/sampling requirements. This is a purposeful companion to Wallace, not a second generic assertion that delay matters.

**Fair limits:** A stability switch here means crossing a stability boundary as delay varies, not switching between controllers as in Paper 1. The main criterion is formulated for linear SDOF systems. Section 4 also examines weak nonlinearity, so do not say the article excludes all nonlinear behaviour. Its design diagram and physical validation do not validate the present online estimator.

**Identity correction:** This is the Rhoads coauthored stability-switch article. It is not the separate 2014 Bunting coauthored *Establishing a predictive performance indicator for real-time hybrid simulation*, DOI 10.1002/eqe.2448, which appears in P01 bibliography [5].

## 4. Maghareh et al. (2017): MDOF predictive stability indicator

**Builder key:** `maghareh2017psi`.

**Metadata:** Amin Maghareh, Shirley Dyke, Siamak Rabieniaharatbar and Arun Prakash. *Predictive stability indicator: a novel approach to configuring a real-time hybrid simulation*. Earthquake Engineering & Structural Dynamics 46(1), 95–116 (January 2017). DOI [10.1002/eqe.2775](https://doi.org/10.1002/eqe.2775). [Publisher record and Summary](https://onlinelibrary.wiley.com/doi/10.1002/eqe.2775). First published online 19 July 2016, journal citation year 2017.

**Exact supported claim:** Maghareh et al. extended the predictive stability indicator to linear MDOF systems using a matrix conversion of the delay differential equation to a generalized eigenvalue problem, enabling assessment of partitioning choices.

**Evidence quotation, 12 words:** “In this study, PSI is extended to any linear multi-degree-of-freedom (MDOF) system.”

**Basis and location:** Primary publisher Summary, specifically the extension, matrix-method and validation statements. Original body not read. P07's introduction and reference list and P09 reference [67] corroborate identity. The Summary reports two illustrative examples and comparison with a dynamic model incorporating hydraulic-actuator and control–structure interaction effects. Those details are abstract-reported, not independently checked results.

**Paragraph role:** Extend the design discussion beyond the SDOF criterion and show why partitioning is a substantive stability variable for a multistory experiment.

**Fair limits:** The Summary calls PSI independent of transfer-system and controller dynamics. Interpret this as the configuration-level indicator's construction, not as a claim that the physical experiment's stability is independent of those dynamics. It does not supply an online identified outer-controller margin. Do not claim a physical MDOF validation from the accessible Summary, which describes a dynamic-model comparison.

## 5. Gao and You (2019): generalized MDOF equation and partition dependence

**Builder key:** `gao2019stability`.

**Metadata:** Xiuyu S. Gao and Shawn You. *Dynamical stability analysis of MDOF real-time hybrid system*. Mechanical Systems and Signal Processing 133, 106261 (1 November 2019). DOI [10.1016/j.ymssp.2019.106261](https://doi.org/10.1016/j.ymssp.2019.106261). [Publisher abstract and highlights](https://www.sciencedirect.com/science/article/abs/pii/S0888327019304765). New Crossref record saved as `evidence/gao2019stability_crossref.json`.

**Exact supported claim:** Gao and You derived a generalized MDOF hybrid-system equation that quantifies delay-related negative damping as a function of motion-control performance and numerical/experimental mass and stiffness partitioning.

**Evidence quotation, 12 words:** “The negative damping due to delay is quantified for any substructure partition.”

**Basis and location:** Primary publisher abstract and highlights, obtained from publisher search content. The abstract explicitly relates negative damping to actuation/control and partitioning, and reports agreement with virtual benchmark testing. Original formulation and results body not read. Direct publisher open returned 403. P07 Section 3 separately uses this equation framework in its own virtual hybrid-system formulation.

**Paragraph role:** Finish the compact design paragraph with the particular feedback mechanism and dependence on structural partitioning, before moving to measured indicators.

**Fair limits:** The reported validation is virtual benchmark comparison. Do not upgrade it to a physical demonstration or state that this equation measures the actual evolving outer-controller gain margin. The abstract supports its stated negative-damping mechanism, not a universal account of every instability.

## 6. Guo et al. (2014): frequency-domain actuator tracking

**Builder key:** `guo2014fei`.

**Metadata:** Tong Guo, Cheng Chen, WeiJie Xu and Frank Sanchez. *A frequency response analysis approach for quantitative assessment of actuator tracking for real-time hybrid simulation*. Smart Materials and Structures 23(4), 045042 (2014). DOI [10.1088/0964-1726/23/4/045042](https://doi.org/10.1088/0964-1726/23/4/045042). [Publisher endpoint](https://iopscience.iop.org/article/10.1088/0964-1726/23/4/045042). Exact title, author list, year, volume, article number and DOI are corroborated in P07's bibliography. [Purdue/MECHS abstract catalogue, entry 224](https://engineering.purdue.edu/IISL/MECHS/index.html) supplies the expanded author names and a reproduced abstract.

**Exact supported claim:** Guo et al. proposed a frequency-domain measure, termed FEI in the later fulltext account, to quantify actuator tracking in real-time hybrid simulation.

**Evidence quotation, 11 words:** “evaluate the tracking performance of an actuator in the frequency domain”.

**Basis and location:** Trusted citing original body: Gálmez and Fermandois (2020), Introduction, printed/PDF p. 2, `writing/ref_papers/P07/fulltext.txt`, lines 80–84. [Complete citing article](https://doi.org/10.3389/fbuil.2020.00134). The Purdue/MECHS catalogue reproduces the original-author abstract, reporting spectral leakage, record-length/sampling considerations and computational/laboratory demonstrations. That reproduction corroborates the frequency-domain tracking contribution. It is not original-body access or a directly retrieved publisher abstract. The IOP endpoint is robots-blocked. A Crossref metadata request did not produce a saved Guo record during the bounded attempt. No precise first-online date is asserted.

**Paragraph role:** Establish tracking-error assessment as a monitored quantity before EEI and SW. This connects the current review's opening distinction between tracking, response agreement and stability to named prior work.

**Fair limits:** Attribute online moving-window FFT implementation to the separate Xu et al. (2019) study if that implementation is ever discussed. P07 distinguishes that later work from Guo's 2014 contribution. The audited claim here needs no additional Xu citation. Do not import P07's broad statement about FEI and stability as a universal inability theorem. Do not use the record-processing details or laboratory metrics as though their original formulation/results had been read.

## 7. Ahmadizadeh and Mosqueda (2009): online energy-error monitoring

**Builder key:** `ahmadizadeh2009eei`.

**Metadata:** Mehdi Ahmadizadeh and Gilberto Mosqueda. *Online energy-based error indicator for the assessment of numerical and experimental errors in a hybrid simulation*. Engineering Structures 31(9), 1987–1996 (September 2009). DOI [10.1016/j.engstruct.2009.03.002](https://doi.org/10.1016/j.engstruct.2009.03.002). [Publisher abstract, introduction and section previews](https://www.sciencedirect.com/science/article/pii/S0141029609001096). New Crossref metadata saved as `evidence/ahmadizadeh2009eei_crossref.json`.

**Exact supported claim:** Ahmadizadeh and Mosqueda proposed online monitoring of the structural energy-balance error to assess combined numerical and experimental errors, extending earlier experimental-error monitoring to signal corrections and integration errors.

**Evidence quotation, 8 words:** “monitoring the energy balance of the structural system”.

**Basis and location:** Primary publisher abstract and introduction, with partial section previews. The abstract explicitly names both extensions and reports numerical and experimental demonstrations. The introduction explains online assessment of simulation components and separates modelling error from its scope. Full formulation/evaluation body remains unavailable and was not read. Existing local Elsevier retrieval is metadata only, so it does not substitute for the publisher abstract/introduction accessed through web search.

**Trusted citing-body support, distinguished from the original:** P07, Section 3, Eqs. (18)–(19), reproduces an EEI energy-balance expression with numerical energy terms and experimental work, and compares it with SW in its own virtual cases. This is credible evidence of the EEI implementation and comparison used by P07. It supports an explanatory account of what P07 monitored. It does not establish that every normalization or derivative choice in that reproduction exactly matches the inaccessible 2009 body. P07's introduction identifies EEI as accumulated-error monitoring. Its categorical criticism is not needed for the present positive attribution.

**Paragraph role:** Credit an established online, force/work-based error assessment before the existing SW account. Distinguish the energy-balance error quantity from the particular outer-controller robustness quantity considered by Paper 1 and Paper 2.

**Fair limits:** Do not assert that EEI cannot detect instability, requires the complete-frame reference response, or has a universal warning-lead-time limit. The original introduction expressly motivates online accuracy/stability assessment and stopping excessive-error tests. Its own numerical/experimental demonstrations may be reported as abstract-reported findings under the authorized policy. Exact universal thresholds, formulas and superiority comparisons are unnecessary to this refinement and are not claimed.

## Handoff checks and practical stop

- Seven distinct additional introduction/review identities are supplied. `dyke` reuses an existing bibliography identity. P07, REFORM and Paper 1 do not inflate this count.
- `new_refs_monitoring.json` uses the existing builder convention: each key maps to `[in-text name, year, formatted HTML bibliography entry]`. Use `{citet:key}` for author-attributed citations. There is no new wrapper or audit metadata inside the builder dictionary. No builder was run or modified.
- Primary body supports Wallace and the 2014 stability-switch criterion. Primary abstracts or partial original support Dyke, 2017 PSI, Gao–You and EEI. Guo's supported FEI attribution uses a trusted citing body plus a reproduced original-author abstract. Abstract-reported results are usable under the task authorization and are not labelled original-body findings.
- Each numbered source has one short evidence quotation below 25 words. The FEI quotation is from P07. No second verbatim P07 quotation is used for the EEI discussion.
- Identity checks used the P01/P07/P09 bibliographies. The 2014 Maghareh paper and the two Wallace 2005 papers are explicitly disambiguated. The 2017 PSI article's 2016 online date is separate from its 2017 issue year.
- A parallel Crossref metadata attempt saved only the Gao and EEI records. Existing local Crossref metadata supports the 2014 switch paper. Other identities rely on the publisher records and the identified local bibliographies. Access failures were not repeatedly pursued. The correct Wallace author-hosted manuscript was acquired successfully. No claim of a comprehensive editorial-notice check is made.

This bounded search supplies a usable, connected stability/monitoring expansion. The outstanding EEI full body could deepen a later mathematical comparison, but it does not block the supported attribution above. The next writing step is to integrate the compact paragraph roles, preserving the current contribution and experiment scope. The audit does not reopen Paper 1's accepted science or transfer its guarantees to Paper 2.
