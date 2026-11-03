# Additional adaptive-compensation and online-identification sources

Research handoff, 2026-11-03. This is a claim and placement audit, not a manuscript draft. Nine sources are additional to the nine works cited in the current introduction/review. Aguila (2024), Calayir (2025), Peiris (2020), and Chen (2026) remain existing sources and are not counted again. Inclusion of all nine additions would give 18 distinct introduction/review sources. The benchmark median is context, not a reference-count target.

## Scope and evidence policy

Read the five requested writing guides, `front_matter.json`, the study contract, and the existing literature evidence. The user's present instruction expressly permits scientific attributions supported by original abstracts and trusted full-text citing accounts. That instruction governs this audit despite the frozen workflow's stricter original-body rule. The guides and frozen instruction were not changed. Abstract-supported statements below are usable scientific attributions under that authorization, with their basis recorded. A later author's account is identified as such rather than presented as an original body that was read.

Paper 2 remains physical verification of Paper 1 with a displacement-based implementation and continuous controller scaling. Its evidence comprises physical identification, the three-branch displacement estimator, eight numerical calibration cases, and two fixed/adaptive physical hybrid tests. The earthquake is El Centro slowed tenfold. The complete-frame response comparison uses a numerical reference calibrated to the completed test's own measured specimen history. These facts are supplied by the study contract and current front matter. None of the added literature changes that scope.

No manuscript, builder, existing draft, writing guide, or file under `main/` was edited. No children, emails, Scite calls, MATLAB sessions, or physical runs were used. The previously identified separate-factor/chordal issue is outside this refinement. No source's formal guarantees are transferred to Paper 2.

All nine identities and bibliographic fields were checked against live Crossref deposits, saved in `metadata_crossref.json`. Publisher abstracts or indexed publisher text were checked where original bodies were not locally available. Publication dates are article dates, not search-engine crawl dates. Editorial status was not independently cleared.

Evidence labels: **primary body** means the listed original method/evaluation sections were read. **primary abstract** means the original authors' abstract or summary was read. **citing body** means a specified later full-text source supports the attribution. **partial primary body** means selected original publisher body passages were retrieved, including indexed publisher passages. None implies whole-paper reading.

## Source audit

### 1. `chae2013` — online coefficients represent changing actuator/specimen behavior

**Metadata:** Yunbyeong Chae, Karim Kazemibidokhti, and James M. Ricles (2013). *Adaptive time series compensator for delay compensation of servo-hydraulic actuator systems for real-time hybrid simulation*. Earthquake Engineering & Structural Dynamics 42(11), 1697–1715. [DOI / publisher](https://doi.org/10.1002/eqe.2294). First online 22 April 2013, issue September 2013.

**Exact supported claim:** Chae et al. developed ATS compensation that updates system transfer-function coefficients online using linear regression to accommodate nonlinear actuator/specimen behavior.

**Basis and location:** **Primary abstract**, Wiley SUMMARY, paragraphs 2–4. [Original summary](https://onlinelibrary.wiley.com/doi/10.1002/eqe.2294). Corroborating **citing body**: Ruiz and Song (2024), Introduction, PDF p. 2, `writing/ref_papers/P11/fulltext.txt`, describes LS updating of transfer-system coefficients.

**Evidence quotation:** “The ATS compensator continuously updates the coefficients of the system transfer function during a real-time hybrid simulation”.

**Role:** Expand `s11-p4` before the existing Aguila attribution. Establish why changing dynamics are represented by updated coefficients before discussing conditions on adaptation.

**Fair limits:** The original body was not acquired. The summary reports prescribed-motion and RTHS comparisons, but the hardware configuration was not audited here. Do not infer that ATS has no tuning parameters from the narrower statement about no user-defined adaptive gains in its identification procedure.

### 2. `chen2015` — adaptive feedforward with physical hybrid evidence

**Metadata:** Pei-Ching Chen, Chia-Ming Chang, Billie F. Spencer Jr., and Keh-Chyuan Tsai (2015). *Adaptive model-based tracking control for real-time hybrid simulation*. Bulletin of Earthquake Engineering 13(6), 1633–1653. [DOI / publisher](https://doi.org/10.1007/s10518-014-9681-2). First online 27 September 2014, journal issue June 2015. Use 2015 in the bibliography.

**Exact supported claim:** Chen et al. estimated feedforward-controller system parameters during testing to accommodate specimen nonlinearity, and reported physical RTHS of a nine-story building coupled to a full-scale MR damper. Their abstract also reports Routh stability criteria and parameter projection for the adaptive controller.

**Basis and location:** **Primary abstract**, Springer abstract paragraphs 2–4. [Original abstract](https://link.springer.com/article/10.1007/s10518-014-9681-2). Original body is subscription content and was not read.

**Evidence quotation:** “This adaptive strategy is used to estimate the system parameters for the feedforward controller online during a test.”

**Role:** Pair with Chae in the expanded `s11-p4`, or connect to physical-control evidence at the start of `s11-p5`. Credit physical adaptive tracking before introducing Paper 2's particular physical follow-on question.

**Fair limits:** The physical component is the MR damper, with the building represented in the hybrid calculation. The abstract supports the reported stability construction, not an independently checked proof or a guarantee for Paper 2's different adaptive controller. Keep this key distinct from existing `chen` for Chen et al. (2026).

### 3. `palacio2019` — conditional adaptation connects estimation to signal quality

**Metadata:** Alejandro Palacio-Betancur and Mariantonieta Gutierrez Soto (2019). *Adaptive tracking control for real-time hybrid simulation of structures subjected to seismic loading*. Mechanical Systems and Signal Processing 134, 106345. [DOI](https://doi.org/10.1016/j.ymssp.2019.106345). Publisher issue date 1 December 2019.

**Exact supported claim:** Palacio-Betancur and Gutierrez Soto proposed CATS with RLS parameter estimation for a virtual structural RTHS benchmark. Their later coauthored paper explains that conditional adaptation addresses a high noise-to-signal ratio.

**Basis and location:** **Primary abstract** and original section previews, [publisher record](https://www.sciencedirect.com/science/article/abs/pii/S0888327019305667). **Citing body for the conditional rationale:** Aguila et al. (2024), Section 2.3.3, PDF pp. 7–8, `writing/ref_papers/P05/fulltext.txt`, lines 424–445, [publisher body](https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2024.1384235/full).

**Evidence quotation:** “A recursive least square (RLS) algorithm is adopted for the parameter estimation of the controller”.

**Role:** Place immediately before the existing Aguila discussion in `s11-p4`. Group original CATS and its multi-axial extension in one explanation of conditioning updates on signal quality.

**Fair limits:** The 2019 study is virtual. The low-signal rationale is accepted from the later coauthor account, not claimed as a reread of the 2019 body. The existing `runs/P05/C/sources/Palacio2019.txt` is a 383-byte metadata-only API response, not full text. Do not equate CATS's adaptation condition with Paper 2's three-branch spectral fusion.

### 4. `tao2019` — tracking indicators drive a compensation adjustment

**Metadata:** Junjie Tao and Oya Mercan (2019). *A study on a benchmark control problem for real-time hybrid simulation with a tracking error-based adaptive compensator combined with a supplementary proportional-integral-derivative controller*. Mechanical Systems and Signal Processing 134, 106346. [DOI](https://doi.org/10.1016/j.ymssp.2019.106346). Publisher issue date 1 December 2019.

**Exact supported claim:** Tao and Mercan combined an adaptive phase-lead compensator based on frequency-domain error indicators with supplementary PID feedback and evaluated it in the virtual RTHS benchmark.

**Basis and location:** **Primary abstract plus partial primary body**, indexed publisher Introduction final paragraph. [Publisher record](https://www.sciencedirect.com/science/article/pii/S0888327019305679). Corroborating **citing body**: Quiroz et al. (2024), Introduction p. 2, `writing/ref_papers/P06/fulltext.txt`, identifies frequency-domain command/measurement evaluation in adaptive phase-lead compensation.

**Evidence quotation:** “an adaptive phase-lead compensator (APLC) was developed based on frequency domain-based error indicators.”

**Role:** Pair with coefficient-estimation approaches in `s11-p4`. Explain that online tracking information can change compensator settings as well as identify model coefficients.

**Fair limits:** The 2019 paper improves an earlier APLC rather than establishing priority for APLC itself. The tested evidence here is virtual. Exact update equations and universal robustness claims are not imported from the inaccessible complete body.

### 5. `ning2020` — displacement-based identification supplies a predicted command

**Metadata:** Xizhan Ning, Zhen Wang, and Bin Wu (2020). *Kalman filter-based adaptive delay compensation for benchmark problem in real-time hybrid simulation*. Applied Sciences 10(20), 7101. [DOI / publisher](https://doi.org/10.3390/app10207101). Published 13 October 2020.

**Exact supported claim:** Ning et al. used a Kalman filter to estimate time-varying coefficients of a discrete plant model from command and measured displacements, then used that model and desired displacement to generate the compensated command.

**Basis and location:** **Primary body**, complete publisher original at `writing/.agent/intro_lit_benchmark/source_library/retest_bank/Ning2020.pdf` and `.txt`. Read Sections 3.1–3.3, PDF pp. 7–9, Section 5 and conclusion pp. 16–17. [Publisher body](https://www.mdpi.com/2076-3417/10/20/7101).

**Evidence quotation:** “the RTHS system is assumed to be a slow time-varying system”.

**Role:** Pair Chae's regression-based updating with KF estimation in `s11-p4`, followed by Ruiz and Song for the move to coupled multi-axial models. The displacement signals connect directly to Paper 2's online-information choice.

**Fair limits:** Model orders are selected beforehand. The coefficient prediction uses a slow-variation assumption between time steps. Evaluation is 252 virtual benchmark simulations, not physical tests. Estimator convergence analysis does not establish Paper 2's fused-indicator or adaptive-controller guarantees.

### 6. `tsokanas2022` — an updated model enters constrained prediction

**Metadata:** Nikolaos Tsokanas, Roland Pastorino, and Božidar Stojadinović (2022). *Adaptive model predictive control for actuation dynamics compensation in real-time hybrid simulation*. Mechanism and Machine Theory 172, 104817. [DOI](https://doi.org/10.1016/j.mechmachtheory.2022.104817). Online 14 March 2022, issue June 2022.

**Exact supported claim:** Tsokanas et al. updated an MPC prediction model through online ARX identification, used a time-varying Kalman filter for state/output estimates, and solved a constrained control problem to compensate actuation dynamics.

**Basis and location:** **Primary body**, complete publisher article with ETH cover at `writing/.agent/intro_lit_benchmark/source_library/retest_bank/Tsokanas2022.pdf` and `.txt`. Read Sections 2.1–2.3, printed pp. 2–7, case-study Sections 3.2–3.3, and conclusion p. 14. PDF page numbers are one higher because of the ETH cover. [Repository original](https://www.research-collection.ethz.ch/bitstreams/44ced751-181d-4cd5-88db-89a95c275965/download).

**Evidence quotation:** “an ARX polynomial model of the plant is identified and used to adapt the prediction model of MPC”.

**Role:** Extend `s11-p4` with the next decision made from an identified plant. Group with Uemura to compare prediction-based command generation and force-feedback correction.

**Fair limits:** The formulation explicitly admits MIMO systems. The motorcycle example uses one SISO actuation plant and 200 virtual evaluations with varying plant dynamics. Its electric actuation example supplies a relevant mechanism, not evidence of a hydraulic column experiment. The Kalman filter estimates states, while a separate recursive algorithm identifies the prediction-model parameters.

### 7. `quiroz2024` — decentralized adaptation for multiple actuators

**Metadata:** María Quiroz, Cristóbal Gálmez, and Gastón A. Fermandois (2024). *Robust decentralized adaptive compensation for the multi-axial real-time hybrid simulation benchmark*. Frontiers in Built Environment 10, 1394952. [DOI / publisher](https://doi.org/10.3389/fbuil.2024.1394952). Published 8 July 2024.

**Exact supported claim:** Quiroz et al. initialized compensator parameters with offline data and updated separate actuator compensators online through RLS for a virtual multi-axial benchmark with plant uncertainty.

**Basis and location:** **Primary body**, complete publisher original `writing/ref_papers/P06/original.pdf` and `fulltext.txt`. Read Sections 3.1–3.2 and 4, PDF pp. 10–12, evaluation pp. 15–17 and conclusion p. 17. [Publisher body](https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2024.1394952/full).

**Evidence quotation:** “for each actuator, there is a different compensator that works independently from each other”.

**Role:** Group with Ruiz and Song in the expanded `s11-p4` to show two ways of organizing online adaptation for coupled multi-actuator plants. Also supports a concise reminder that online updating retains initialization and noise-processing choices.

**Fair limits:** Decentralized compensators are applied to a multi-axial task with displacement and rotation targets. Do not call the overall application SISO. The paper tests a virtual plant family and names physical testbed validation as future work. Its RLS method builds on Gálmez and Fermandois (2022), so do not attribute the underlying RLS approach's invention to this paper.

### 8. `ruiz2024` — nonlinear parameter estimation retains coupled MIMO dynamics

**Metadata:** Santiago Ruiz and Wei Song (2024). *Adaptive compensation for multi-axial real-time hybrid simulation via nonlinear parameter estimation*. Frontiers in Built Environment 10, 1477804. [DOI / publisher](https://doi.org/10.3389/fbuil.2024.1477804). Published 17 December 2024.

**Exact supported claim:** Ruiz and Song used EKF and UKF estimation with transfer-function and discrete state-space plant descriptions to update parameters for inverse-dynamics compensation of a coupled MIMO plant. The command law uses a transfer-function representation even when estimation uses the state-space model.

**Basis and location:** **Primary body**, complete publisher original `writing/ref_papers/P11/original.pdf` and `fulltext.txt`. Read Sections 2.1–2.3, PDF pp. 2–6, and Sections 3.1–3.4, pp. 6–12. [Publisher body](https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2024.1477804/full).

**Evidence quotation:** “only the transfer function model is used during the command generation (control law).”.

**Role:** Pair with Quiroz to compare coupled model estimation and decentralized compensator updating. Pair with Ning to connect displacement-based KF identification to nonlinear parameter estimation.

**Fair limits:** Virtual benchmark evidence includes 1,000 uncertain-plant simulations per reported scenario. The formulation retains cross-actuator coupling. Reported MATLAB simulation times are explicitly not real-time hardware execution measurements. Do not equate nonlinear parameter-estimation equations with a demonstrated nonlinear degrading specimen experiment.

### 9. `uemura2025` — specimen-model updates correct the feedback force

**Metadata:** Keita Uemura, Ryota Tsutaba, Sho Kameda, Yuya Morishita, and Yoshikazu Takahashi (2025). *Efficient data assimilation for delay compensation in real-time hybrid simulations*. Structure and Infrastructure Engineering, online 22 October 2025, pp. 1–16. [DOI](https://doi.org/10.1080/15732479.2025.2575024). Current Crossref deposit has no volume or issue, so none is invented. Primary publisher PDF and Crossref spell Kameda's given name Sho.

**Exact supported claim:** Uemura et al. used UKF updates of a nonlinear specimen compensation model to correct delay-related measured-force error for feedback to the numerical calculation, evaluated in virtual bridge examples.

**Basis and location:** **Partial primary body**, indexed original publisher HTML, Sections 2, 3.1 and 3.3, including the bilinear-model parameter-update description. [Publisher body](https://www.tandfonline.com/doi/full/10.1080/15732479.2025.2575024?af=R). [Indexed publisher PDF](https://www.tandfonline.com/doi/pdf/10.1080/15732479.2025.2575024). Complete original body was not acquired. The previous local `web_original_retrieval.txt` records a failed 403 retrieval and is not full-text evidence. The method/scope above was rechecked in indexed publisher body passages during this task.

**Evidence quotation:** “In the proposed method, the compensation model is updated using UKF.”.

**Role:** Group with Tsokanas after online identification, showing that an updated experimental-system description may change a predicted command or the force returned to the numerical model. Connect to `s11-p5` by identifying where the intervention acts.

**Fair limits:** The updated model represents the specimen's restoring force, not the same command-to-displacement plant identified by several other sources. The virtual actuator study considers phase delay without amplitude error. That is its evaluated axis, not an inherent limit on the method. Real-time software and reflective-memory communication do not make these virtual cases physical actuator tests.

## Exact additions supported at the current paragraph locations

These are audited propositions for the root writer, not proposed replacement paragraphs.

| Current location | Additional supported proposition | Sources and placement |
| --- | --- | --- |
| `sec1-p2`, final changing-dynamics sentence | Adaptive tracking literature already connects nonlinear actuator/specimen behavior to online updating of a plant or compensator description. | Chae and Chen 2015. Prefer developing this in `s11-p4` rather than adding a citation catalogue to the physical-system explanation. |
| `s11-p3`, after REFORM | Evolving descriptions serve different decisions: REFORM updates specimen properties for sensitivity/protection, while the added tracking works use online descriptions to determine compensation. | Keep Maghareh's specific protective action. Bridge into Chae, Ning and Ruiz in the next paragraph. Do not merge all estimated models into one physical object. |
| `s11-p4`, before Aguila | ATS uses online regression, CATS uses RLS, and conditional adaptation responds to low signal relative to noise. | Chae, Palacio-Betancur/Gutierrez Soto, then existing Aguila. The conditional rationale for 2019 is supported by the later coauthor body. |
| `s11-p4`, alongside Calayir | Tracking information changes either model coefficients or a compensator setting, with KF-based discrete identification and indicator-driven phase lead providing specific alternatives. | Ning and Tao, alongside existing Calayir. Explain the estimated quantity before the action it drives. |
| expanded `s11-p4` | Multi-axial adaptation can use decentralized actuator compensators or a coupled MIMO plant representation with nonlinear parameter estimators. | Quiroz and Ruiz. Preserve the shared multi-axial application and distinguish implementation organization. |
| expanded `s11-p4`, ending | Updated models can enter constrained command prediction or specimen-model force correction. | Tsokanas and Uemura. Identify plant prediction versus specimen force modeling explicitly. |
| `s11-p5`, physical-control context | Physical hybrid evidence for adaptive tracking precedes Paper 2, including Chen's full-scale MR damper test. | Chen 2015 before existing Peiris/Chen 2026, or earlier in the expanded compensation discussion. Avoid repeating the same physical-example detail twice. |
| `s11-p6` / `s12-p1` | The follow-on question remains physical verification of Paper 1's degradation mechanism and displacement-based monitoring that guides continuous scaling of the outer-controller output. | Existing Gomaa and the present study contract. The added sources provide context, not evidence for this study's measured outcomes. |

## Coherent synthesis plan

Develop the present `s11-p4` into a short sequence answering what is learned online, when the update is accepted, and what action follows. Use paired contributions and shared propositions rather than one sentence of praise per source.

1. **Changing dynamics to an updated description.** Chae and Chen 2015 establish online coefficient/parameter updating, with Chen supplying reported physical hybrid evidence. Ning and Ruiz give the next useful comparison: KF updating of a discrete plant description and EKF/UKF estimation of coupled MIMO plant parameters. Existing Calayir fits this line through online feedforward-coefficient updating. These works can share one paragraph centered on the estimated description and its use in command generation.
2. **Observed tracking information to a qualified or organized update.** Palacio-Betancur/Gutierrez Soto and existing Aguila form a direct CATS lineage around conditional adaptation. Tao provides a complementary path from tracking-error indicators to phase-lead compensation. Quiroz and Ruiz can share a concise comparison of decentralized actuator updating and coupled MIMO estimation. Depending on length, keep the Quiroz/Ruiz pair with the first group rather than making the conditional-adaptation paragraph carry both subjects.
3. **Updated description to the location of compensation.** Tsokanas and Uemura form a useful two-work synthesis because one updates a constrained prediction model for command generation and the other updates a specimen model for force-feedback correction. This establishes that the same broad online-information principle supports different interventions. It leads naturally into existing `s11-p5`, which distinguishes numerical-substructure damping from controller design and scaling.

The literature relation is a synthesis inference: online observations update a description or a tracking assessment, and that update changes a specified compensation/control decision. The sources support the individual mechanisms. They do not assert this exact organizing taxonomy. Paper 2 then selects a different monitored quantity and intervention within that landscape. Its empirical contribution is stated positively through the verified physical question and evidence, without claiming that preceding adaptive methods lack stability treatment, physical demonstrations, MIMO capability, or usefulness during changing conditions.

## Builder handoff and stop

`new_refs_adaptive.json` follows the existing `new_refs.json` and builder `REFS` contract: each citation key maps to `[in-text author name, year, formatted HTML bibliography entry]`. All nine keys are new relative to the current builder. A later approved integration may merge this object into `REFS` and use `{citet:chae2013}`, for example. Leave numbering to first appearance. This research role did not merge or insert anything.

The nine selected sources cover the requested adaptive-compensation questions with bounded evidence. A separate 2026 addition is unnecessary because existing Chen 2026 and Calayir 2025 already provide current context and Uemura adds a distinct 2025 intervention. The pending EEI2009 full-text request remains with the root agent. No additional email or quota retry is needed for this handoff.
