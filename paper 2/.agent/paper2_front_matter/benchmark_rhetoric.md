# Paper 2 front matter: original-source rhetorical research

Research date: 3 November 2026. Research report, not manuscript prose. No manuscript, `main/` file, or `writing/md/` instruction file was edited. No children were used. Scite was not called because the reported quota remains blocked until 1 December. This is an analysis of the eleven saved benchmark originals, not an exhaustive or current-literature novelty review.

## Recommendation

Frame Paper 2 as **experimental verification and implementation of the NCF online stability indicator introduced in Paper 1**. Build the introduction around a concrete question: **Can that indicator be implemented from experimental signals to monitor the outer controller loop and adapt the controller as the specimen changes, so the planned hybrid simulation can be completed?** The physical mechanism, practical estimator, and resulting experiment are the argument. A claim to have introduced online, reference-free, adaptive, or degradation-aware hybrid simulation is unnecessary and would conflict with capabilities already present in these originals.

Use `1 Introduction`, `1.1 Literature review`, and `1.2 Research objectives and scope`. Retain Sections 2–4 and their subsection numbers. The outline below gives each paragraph a reader question and an ordered sentence plan. It is deliberately an outline rather than unreviewed prose to paste into the manuscript.

The most useful models are:

- **Paper 1 / P01:** distinguish the assessed loop and physical mechanism before choosing the indicator. Preserve its attribution and distinguish its virtual evidence from Paper 2's physical experiment.
- **P07:** separate tracking error, response accuracy, and stability. Credit the existing online, force-based indicator before explaining the different quantity Paper 2 monitors.
- **P10:** pose a small number of testable questions and explicitly match each question to its assessment. Preserve the distinction between local model fit and whole-system response, and identify what actually supplies the reference.
- **P03:** connect monitoring to an action. It already integrates estimation, run-time indicators, adaptive control, and protective decisions, including numerical component failure.

## Reading basis and anchor convention

The manifest is [manifest.json](../../ref_papers/manifest.json). The originals, not saved citation statements or trial outputs, supply the analysis. All eleven abstracts and complete introductions were read. Selected original-body sections and conclusions were also read to establish the scope of the rhetorical claims. Whole-paper reading is not claimed.

PDF page numbers below mean the original file's one-based PDF pages. For these files the article's printed page usually agrees. P01 is a DOCX without reliable fixed pagination. Its anchors therefore use original section headings and the direct-body paragraph IDs in [paper1_paragraphs.json](../paper1_paragraphs.json). `I1`, `I2`, etc. count introduction paragraphs, following column order and joining a paragraph across a page break. Opening labels in the tables are paraphrases identifying the paragraph's subject, not quotations. `S1`, `S2`, etc. record sentence functions in reading order. A source sentence containing a list or several claims remains one sentence.

| ID | Original and version actually read | Abstract / introduction | Supporting body inspected |
| --- | --- | --- | --- |
| P01 | [Gomaa et al., *An Online Stability Indicator for Real-Time Hybrid Simulation Emphasizing Physical Substructure Degradation*](../../ref_papers/P01_Gomaa_online_stability/paper1_full_manuscript.docx), author-provided submitted Rev1, publication year and DOI unestablished | Abstract ¶4, §1 ¶9–20 | §2 mechanism and Figures 4–5, §3 short-window approximation, §4 margin construction, §5 switching, §6.1, §6.3–6.4 and §7 |
| P02 | [Condori Uribe et al. (2023), experimental maRTHS benchmark](../../ref_papers/P02/original.pdf), version of record, DOI 10.3389/fbuil.2023.1270996 | p. 1 / §1 pp. 2–3 | §2–3 opening pp. 3–4, §5.1 p. 20, §5.2–5.4 p. 22, §6 pp. 25–26 and Table 3 |
| P03 | [Maghareh et al. (2020), REFORM](../../ref_papers/P03/original.pdf), version of record, DOI 10.3389/fbuil.2020.568742 | p. 1 / pp. 1–2 | Framework description pp. 2, 4–7, numerical validation pp. 7–8, conclusions p. 12 |
| P04 | [Salmeron et al., degradation-assessment framework](../../ref_papers/P04/original.pdf), arXiv 2404.01575v1, 2 April 2024 | p. 1 / §1 p. 1 | §2–3 pp. 1–4, §4 p. 4. The saved source is not the unavailable later journal version |
| P05 | [Aguila et al. (2024), CATS compensation and control](../../ref_papers/P05/original.pdf), version of record, DOI 10.3389/fbuil.2024.1384235 | pp. 1–2 / §1 pp. 2–3 | §2.1 pp. 3–4, §3 p. 11, §4 p. 15 |
| P06 | [Quiroz, Gálmez and Fermandois (2024), RoDeAC](../../ref_papers/P06/original.pdf), version of record, DOI 10.3389/fbuil.2024.1394952 | p. 1 / §1 pp. 1–2, ending p. 4 after figures | §2 opening p. 4, §5 and Table 2 p. 14, §6 p. 17 |
| P07 | [Gálmez and Fermandois (2020), online stability analysis](../../ref_papers/P07/original.pdf), version of record, DOI 10.3389/fbuil.2020.00134 | p. 1 / §1 pp. 1–2 | §2.1–2.3 pp. 2–4, §3.1–3.2 pp. 4–6, §4.1 p. 6, final §4 discussion and §5 p. 13 |
| P08 | [Silva et al., single-actuator RTHS benchmark](../../ref_papers/P08/original.pdf), author preprint dated 6 February 2019, journal work 2020, DOI 10.1016/j.ymssp.2019.106381 | p. 1 / §1 pp. 2–4 | §2 opening p. 4, plant modeling p. 21, §5.4 and §6 pp. 29–31. Do not call this file the final journal article |
| P09 | [Najafi et al. (2023), multi-actuator review](../../ref_papers/P09/original.pdf), 48-page line-numbered author manuscript, DOI 10.1016/j.engstruct.2022.115284 | p. 1 lines 10–23 / §1 pp. 3–5 lines 66–129 | §2 opening p. 5, §6.1 p. 25, §6.3–6.4 p. 27, §6.5–7 p. 28 |
| P10 | [Ou et al. (2020), HSMU compared with shake-table testing](../../ref_papers/P10/original.pdf), version of record, DOI 10.3389/fbuil.2020.00103 | p. 1 / §1 pp. 1–2 | §2–3 pp. 2–3, §4–4.1 p. 6, final results, Tables 4–5 and §5 p. 13 |
| P11 | [Ruiz and Song (2024), nonlinear parameter estimation for maRTHS compensation](../../ref_papers/P11/original.pdf), version of record, 17 December 2024, DOI 10.3389/fbuil.2024.1477804 | p. 1 / §1 pp. 1–2 | §2–2.2 pp. 2–3, estimator implementation and §3.1 p. 6, final results and §4 p. 12 |

The five requested guides were read. Their frozen text was left unchanged. Paper 2's builder and the actual v177 article were read for placement and study scope. Numerical facts below are facts reported in that manuscript, not independently rerun or recalculated results. No new source retrieval or editorial-notice clearance is claimed.

## P01 / Paper 1: mechanism and loop boundary before intervention

### Introduction sentence functions

| Original anchor and opening subject | Each sentence's role | Connection and citation placement |
| --- | --- | --- |
| §1 ¶9, need for experiments despite computation | S1 establishes the practical need. S2 explains the limitation of idealized models. S3 states the resulting calibration and validation need | Moves from modeling to testing. Citation [1] closes the supported validation proposition |
| ¶10, ideal full-scale experiment | S1 states the desirable test. S2 gives feasibility constraints. S3 explains why alternative methods developed. S4 introduces quasi-static testing. S5 explains its operation. S6 lists three consequential limitations | The last sentence supplies the antecedent for ¶11. Citations [2] and [3] accompany the named technique and limitations |
| ¶11, alternative motivated by those limitations | S1 announces the needed technique. S2 places HS historically. S3 defines partitioning. S4 assigns the two substructures. S5 explains the transfer system's interface role | Gives the reader the physical objects before discussing control. Citations [4] and [5] accompany history and interface enforcement |
| ¶12, real-time extension | S1 explains rate dependence. S2 identifies transfer-system performance as the challenge. S3 connects hardware and controller design to the experiment. S4 identifies accuracy and safety consequences | Establishes why the next paragraph reviews transfer-system knowledge. Citations [6]–[7] occur at the controller-design claim |
| ¶13, prior improvements to transfer-system performance | S1 opens the research category. S2 credits CSI understanding. S3 credits parametric modeling. S4 introduces shared benchmarks. S5 records community use. S6 adds nonlinear experimental components | Organizes contributions by function, then turns to stability. Citations sit at each contribution rather than supporting the whole paragraph indiscriminately |
| ¶14, stability studies | S1 establishes the stability topic. S2 introduces delay analysis. S3 states its initial specimen assumptions. S4 records inclusion of specimen mass. S5 adds mechanism studies. S6 extends to MDOF. S7 credits an eigenvalue-based partitioning tool. S8 introduces online energy indicators. S9 gives their observed-signal basis. S10 states a claimed lead-time limitation. S11 assigns a complementary safety role | Progresses from offline analysis to online observation. Each named advance has a local citation. S10–S11 are Paper 1's interpretation and cannot be inherited as verified limitations of all energy methods |
| ¶15, pure-delay representation | S1 identifies the shared approximation under discussion. S2 explains why it may omit gain amplification from stiffness loss | Converts the literature into a physical question. Do not generalize the shared assumption to every monitoring paper |
| ¶16, work extending beyond pure delay | S1 reports a high-order predictor. S2 reports combined gain/delay measures. S3 identifies a pre-identified-model restriction claimed for those studies. S4 flags MIMO extension difficulty. S5 directs the reader to the comparison table | Credits closer alternatives before narrowing the remaining question. [27]–[28] are local attributions. Their originals need separate reading before Paper 2 repeats the detailed restrictions |
| ¶17, comparison table and assessed loop | S1 summarizes the table. S2 separates the numerical substructure loop from the outer controller loop. S3 states that the governing loop depends on dynamics and disruption. S4 announces a counterexample and its implication | The strongest move is S2–S4: identify the object being assessed, then show why the distinction matters. The table and Figures 1–2 support the local explanation |
| ¶18, computational and interpretation limits | S1 contrasts offline margin usefulness with online computation. S2 adds coupled MIMO perturbations. S3 characterizes energy indicators. S4 returns to proactive intervention | Bridges the chosen quantity to the implementation need. [32] belongs to the MIMO comparison. Do not reuse broad energy-method conclusions without original verification |
| ¶19, study contribution | S1 states the indicator and assessed stability. S2 bounds the disruption of interest. S3 states analytical and benchmark evidence. S4 links the indicator to switching. S5 states the transition criterion | Closes the exact question rather than announcing an unrelated controller. No citation is needed for the paper's own study inventory |
| ¶20, organization | S1 announces the organization. S2–S7 assign one task each to Sections 2–7 | Roadmap follows the argument's order. Paper 2 needs a much shorter map if one is retained |

### Abstract and reusable lesson

Abstract ¶4, S1–S9: practical testing value → enabling developments → degradation/stability problem → framework and degradation analysis → NCF indicator → controller-switching intervention → Lyapunov condition → benchmark evaluation → virtual result and implication. No citations appear.

For Paper 2, retain **problem → mechanism → indicator → action → evidence**. Shorten broad history and do not present the NCF indicator as newly introduced. Paper 1's §6.3 explicitly estimates effective stiffness with a moving least-squares fit, normalizes it to a stiffness factor, updates the parametric transfer-system model, and then computes the margin. §6.4 evaluates virtual cases. §7 explicitly leaves experimental validation to a future manuscript. These are direct anchors for a bounded experimental follow-on, independent of any claim about the rest of the literature.

Useful precise vocabulary: physical substructure, specimen degradation, initial stiffness, control–structure interaction, outer controller loop, gain amplification, stability margin, tracking performance, high-performance controller, high-robustness controller, controller switching. Keep the controller distinct from the loop. Do not transfer the switching proof to continuous adaptive scaling.

## P02: justify a benchmark through a specific change of control objective

| Original §1 anchor and opening subject | Each sentence's role | Connection and citations |
| --- | --- | --- |
| I1 p. 2, need for realistic experimentation | S1 states demand. S2 introduces RTHS. S3 identifies remaining adoption barriers | Broad scene-setting leads to the research agenda. Citations close S3 |
| I2 p. 2, community research agenda | S1 identifies the agenda. S2 selects multidimensional testing. S3 names the control, boundary-condition and computation tasks. S4 states the resulting experimental capability | Narrows the topic before introducing hardware. Citations attach to agenda and facilities |
| I3 p. 2, preservation of MDOF response | S1 defines the goal. S2 derives the need for multiple actuators and MIMO control. S3 gives multi-story examples. S4 links specimen stiffness and actuator coupling to performance. S5 introduces additional interface hardware. S6 explains kinematic complexity. S7 states the resulting research and dissemination need | Physical requirements justify technical complexity. Citations follow the particular examples and interactions |
| I4 p. 2, role of benchmarks | S1 supports the benchmark strategy through prior structural-control examples | One long synthesis sentence. Its historical citation catalogue is not needed in Paper 2 |
| I5 p. 2, previous single-actuator work | S1 bounds past motion. S2 states the existing benchmark's use. S3 lists what a benchmark needs. S4 explains the code package's role. S5 summarizes its benefit | Defines the comparison instrument before reviewing participants. Final citation supports the synthesis |
| I6 pp. 2–3, earlier RTHS benchmark | S1 identifies the predecessor. S2 states its control objective. S3 explains partitioning and uncertainty. S4 records participation. S5–S8 group control approaches and outcomes. S9 notes methodological work. S10 identifies a stability-design example. S11 synthesizes engagement. S12 explains what the ready-to-use environment lets participants do. S13 states its consequence | The paragraph crosses the page break. Citations accompany individual approaches. Its reported third-party percentages are not evidence for Paper 2 without those originals |
| I7 p. 3, proposed change to maRTHS | S1 introduces the new benchmark. S2 specifies translation and rotation. S3 explains why the change matters. S4 states the problem-definition contents. S5 identifies data and models. S6 identifies the code package. S7 gives the sample controller's role. S8 lists the benchmark objectives | A concrete before/after comparison bounds the contribution. No priority claim is needed |
| I8 p. 3, intended use | S1 identifies participant action. S2 lists assessable questions. S3 closes with anticipated community use | A benchmark invitation, not a suitable ending for an experimental-verification article |

Abstract p. 1, S1–S9: multidimensional opportunity → coupling challenge → proposed benchmark → tracking task and plant → experimental development and feasibility → identification/model resources → sample design → objectives → expected community benefit. No citations.

Body check: §5.4 p. 22 and Table 3 p. 26 explicitly distinguish tracking, estimation, and global performance, with both physical and virtual results. Copy that **separation of assessment tasks**, not the benchmark's community invitation or its MIMO scope. Precise terms: boundary conditions, internal coupling, translation and rotation, actuator coordinates, tracking performance, global RTHS performance.

## P03: integrate capabilities around a run-time decision

| Introduction anchor and opening subject | Each sentence's role | Connection and citations |
| --- | --- | --- |
| I1 pp. 1–2, future infrastructure experiments | S1 establishes demand. S2 gives examples. S3 demands evidence. S4 specifies extreme loads. S5 restates experimental importance. S6 calls for realistic platforms. S7 lists platform properties. S8 identifies the proposed platform shortfall | General-to-specific opening. Citations accompany extreme-load context and platform claim. Paper 2 can reach its actual problem sooner |
| I2 p. 2, RTHS operation | S1 introduces the technique. S2 defines coupling. S3 assigns transfer, numerical and measurement roles. S4 explains the controller's role. S5 states timing constraints | Gives an operational chain before uncertainty. Citation appears with the technique's application |
| I3 p. 2, uncertain plant and aggressive control | S1 motivates combined capabilities. S2 notes separate developments. S3 groups interface improvements. S4 groups adaptive compensation. S5 adds MIMO control. S6 connects stability/accuracy metrics to broader applications. S7 states the integration gap | Literature earns the integration claim. Citations occur at each capability. Do not infer that no prior adaptive monitoring exists |
| I4 p. 2, REFORM-I | S1 bounds this phase as development and numerical validation. S2 states architecture and reference-free objective. S3 identifies resource allocation. S4 reserves additional capabilities for future phases. S5 identifies dissemination | Distinguishes completed work from plans. Useful for separating Paper 2's measured experiments from intended generalization |

Abstract p. 1, S1–S5: two linked needs → named framework → expected platform capability → present phase's contents → benchmark verification. No citations. The lesson is to name the framework after its task is clear and to qualify the phase actually evaluated.

Body check: pp. 4–7 include model updating, run-time sensitivity indicators, a stability threshold, and emergency decoupling. p. 8 studies a specified 50% stiffness drop in virtual tests. p. 12 identifies this as numerical validation. REFORM therefore directly prevents the claim that earlier methods never updated stability information as a specimen changed. It is relevant literature, not merely an introductory safety citation. Useful terms: run-time sensitivity indicator, model updating, parameter uncertainty, decision making, emergency stop. Do not rename Paper 2's blocks with REFORM terminology.

## P04: explain the time scale and physical process behind degradation

| §1 p. 1 paragraph | Each sentence's role | Connection and citations |
| --- | --- | --- |
| I1, partitioned RTHS technique | S1 defines partitioning and interaction. S2 identifies the system-level benefit. S3 gives applications under several loads | Defines the method before selecting the new degradation problem. Citations occur at application examples |
| I2, transient versus long-term loads | S1 states the existing focus. S2 introduces the duration obstacle for aging/fatigue. S3 states the framework. S4 explains accelerated degradation of the specimen | The physical obstacle directly motivates the operation. Citation accompanies existing applications, not the authors' own framework |

Abstract p. 1, S1–S5: underexplored long-term problem → framework → combination with accelerated degradation → intended reliability/time-to-failure output → virtual isolator demonstration. No citations.

Body check: §3 p. 3 explicitly uses a virtual realization informed by open-loop physical tests. Its weather-exposed isolators become **stiffer**, and §4 p. 4 reports virtual degradation assessment. Do not use this source to establish that all degradation reduces stiffness or to claim a completed experimental implementation of the conceptual framework. Paper 2 concerns within-test anchorage softening and outer-loop robustness, a different question. Reuse the need-to-operation connection, not the aging problem. Useful terms: degradation state, nominal state, accelerated degradation, system-level performance. For Paper 2 prefer the approved term *initial state*.

## P05: compare control alternatives by a shared task

| §1 anchor and opening subject | Each sentence's role | Connection and citations |
| --- | --- | --- |
| I1 p. 2, benchmark value | S1 states the common testbed role. S2 gives a cross-domain analogy. S3 identifies structural-control benchmarks. S4–S7 give building/bridge examples. S8 introduces newer control methods. S9 records their applications. S10 adds cyberattack use. S11 derives a testing need. S12 introduces hybrid simulation | Moves from common evaluation to physical testing. Named examples have local citations. This lengthy history would delay Paper 2's question |
| I2 p. 2, multi-actuator realism | S1 states the physical need. S2 identifies a slow-testing limitation in the discussion. S3 defines pseudo-dynamic operation. S4 gives examples. S5 explains real-time absence. S6 names rate effects. S7 derives the need to account for them | The causal ending motivates RTHS. Do not repeat its broad limitation of prior multi-actuator work as a current landscape claim |
| I3 p. 2, RTHS and tracking | S1 defines the method. S2 identifies the experimental part. S3 gives specimen examples. S4 states the transfer-system tracking need. S5 assigns the controller. S6 introduces the benchmark. S7 introduces compensation. S8 specifies feedback/feedforward components. S9 distinguishes their roles. S10 identifies a review | Physical task → existing solution → components → roles. Citations support particular examples and methods |
| I4 pp. 2–3, maRTHS | S1 defines multidirectional loading. S2 links interaction to equipment/compensation. S3 bounds the virtual benchmark. S4 states the study aim. S5 names the first method. S6 names the second | Contribution follows the shared task. No new subsection is needed just to enumerate controllers |

Abstract pp. 1–2, S1–S15: testing need → shake-table constraints → RTHS → transfer interface → coupling challenge → tracking task → two proposed methods → first method → second method → virtual evaluation → hardware represented → parameter tuning → common criteria → finding scope → implication. No citations.

Body check: §3 p. 11 compares six controller configurations and says the best criterion is not achieved uniformly by one method. §4 p. 15 calls the evaluation virtual. The rhetorical lesson is a common metric and fair comparison, not an assertion that adaptive tracking supplies an online NCF robustness margin. The abstract and introduction use different wording for coupled/uncoupled MPC. Avoid importing that implementation detail into Paper 2. Useful terms: tracking error, time-delay compensation, dynamic decoupling, performance criteria.

## P06: make the information requirement explicit

| §1 anchor and opening subject | Each sentence's role | Connection and citations |
| --- | --- | --- |
| I1 pp. 1–2, RTHS value | S1 defines the method. S2 explains rate-dependent testing. S3 explains the cost benefit. S4 assigns experimental/numerical parts. S5 states the resulting scope | Opening citation establishes the technique, final citations support applications. Paper 2 needs less evaluative praise |
| I2 p. 2, real-time interface enforcement | S1 assigns actuator action. S2 assigns force feedback. S3 states compatibility/equilibrium. S4 derives synchronization need. S5 lists timing tasks. S6 introduces compensation. S7–S10 classify nonadaptive approaches. S11 identifies uncertainty as the next issue | Citations occur at physical requirements and individual approaches. The final general guarantee statement needs its own evidence before reuse |
| I3 p. 2, adaptive compensation | S1 introduces the alternative. S2 explains frequency-domain first-order adaptation. S3 explains time-series adaptation. S4 explains adaptive model-based compensation. S5 introduces a discrete model. S6 adds Kalman estimation | Taxonomy uses what is adapted and how. Keep this compact in Paper 2 |
| I4 p. 2, multidimensional experiments | S1 identifies the reason for maRTHS. S2 states the MDOF task. S3 introduces added hardware. S4 explains kinematic complexity. S5 states the control need. S6 bounds the previously discussed SISO demonstrations | Changes problem dimension after explaining adaptation. Local citations identify the pertinent frameworks |
| I5 p. 2, control architectures | S1 establishes displacement control. S2 names centralized/decentralized alternatives. S3 explains centralized scope. S4 states tuning complexity. S5 explains decentralized simplicity. S6 states coupling difficulty | A genuine axis-based comparison, not a list of papers. Citations accompany the alternatives |
| I6 p. 2, RoDeAC contribution | S1 states the method and benchmark. S2 identifies reduced specimen-identification demand. S3 links adaptation to synchronization. S4 states the remaining transfer-system information. S5 states offline calibration | Particularly useful: reduced information is specified positively and does not mean no model or calibration |
| I7 pp. 2 and 4, organization | S1 gives Section 2. S2 gives Section 3. S3 gives Section 4. S4 gives Section 5. S5 gives Section 6 | Roadmap crosses intervening figure pages. It is not an additional contribution paragraph |

Abstract p. 1, S1–S11: technique → economy → multidimensional advance → MDOF task → synchronization challenge → proposed method → offline calibration → online update → uncertain-case result → reduced specimen information → tracking implication. No citations.

Body check: §5 p. 14 uses real-time **simulations**, the nominal model and 100 perturbed plants. §6 p. 17 explicitly leaves physical-testbed validation for future work. Do not equate its real-time simulation platform with physical experimental verification. Useful terms: recursive least squares, uncertain plant, offline calibration, time-varying properties, actuator coordinates. Its lack of detailed specimen information is not a lack of all plant information.

## P07: the closest benchmark for a monitoring argument

### Introduction sentence functions

| §1 anchor and opening subject | Each sentence's role | Connection and citation placement |
| --- | --- | --- |
| I1 p. 1, laboratory testing | S1 states the testing purpose. S2 identifies the realistic seismic test. S3 identifies full-scale constraints. S4 introduces RTHS as an alternative | Four sentences reach the actual technique without an extended history. No citation is attached to an unsupported method comparison by implication |
| I2 pp. 1–2, RTHS operation | S1 identifies the technique. S2 defines experimental/numerical partitioning. S3 gives the cost consequence. S4 follows integration → imposed displacement. S5 closes the force-feedback cycle | Citations accompany partitioning and feedback operation. The physical cycle provides the basis for energy monitoring |
| I3 p. 2, synchronization | S1 states the main difficulty. S2 identifies amplitude and delay errors. S3 connects them to actuator/specimen interaction. S4 explains the negative-damping mechanism. S5 opens the stability literature. S6 credits delay-differential analysis. S7 credits pseudo-delay analysis. S8 credits predictive partitioning sensitivity. S9 credits generalized EOM. S10 synthesizes offline usefulness. S11 lists three restrictions of those reviewed methods | Each restriction follows an explained capability. Citations sit beside the contributing authors. S11 is a historical comparison by these authors, not a universal statement about subsequent work |
| I4 p. 2, compensation | S1 introduces conventional compensation. S2 introduces online parameter adaptation. S3 identifies frequency-domain approaches. S4 identifies time-domain series approaches. S5 adds extrapolation. S6 specifies the adaptive model-based approach used in this study | Shows compensation is valuable before explaining why monitoring is still needed. Citations follow the relevant methods |
| I5 p. 2, residual uncertainty despite compensation | S1 derives the quantitative monitoring need from uncertain/nonlinear specimen behavior. S2 identifies the unavailable reference-structure response | This is the strongest bridge for Paper 2. Monitoring is justified by the experiment's information, not by declaring existing controllers ineffective |
| I6 p. 2, existing online indicators | S1 opens the closest comparison. S2 states what FEI evaluates. S3 explains online windowed computation. S4 separates synchronization error from stability impact. S5 states what EEI measures. S6 identifies an uncertain instability threshold. S7 derives the remaining detection task | Citations attach to FEI, its online implementation, and EEI. Copy the comparison logic, not the third-party limitations without their originals |
| I7 p. 2, proposed indicator and evaluation | S1 states the energy-based online method. S2 states its safety purpose. S3 introduces the roadmap. S4 assigns methodology to Section 2. S5 identifies the benchmark. S6 identifies its implementation/validation role. S7 identifies the chosen compensator and unfavorable scenarios. S8 identifies results. S9 identifies conclusions | The solution is immediately linked to an observable consequence and actual test conditions. Citations identify the benchmark and compensator |

### Abstract, method and limits

Abstract p. 1, S1–S10: partitioned experiment → interface challenge → actuator/specimen delay → accuracy and instability consequence → design/compensation response → remaining uncertainty and online need → energy-based indicator → warning before excessive displacement → numerical benchmark with compensation strategies → monitoring implication. No citations. Paper 2 can use this problem-to-action economy, while replacing the repeated delay story with the degradation mechanism established by Paper 1.

The relevant original-body comparison is precise:

- §2.2–2.3 pp. 3–4 treats the numerical substructure as a system receiving earthquake forces and experimental feedback force. Its Stability Warning Indicator compares positive feedback work with dissipated energy, including a start-up regularization constant.
- §3.1 p. 5 implements those energies using experimental force, numerical displacement, and the numerical damping/velocity terms. §5 p. 13 states that no experimental-substructure or transfer-system model is required for this indicator.
- §4.1 p. 6 gives a stable case with substantial response error. §4's final discussion p. 13 shows warnings before large displacement and warns against interpreting accumulated error as stability itself.
- §5 p. 13 bounds the demonstrated evidence to linear systems in numerical simulations, with nonlinear and physical validation left to future work.

Therefore, **do not say** P07 cannot monitor online, needs a full structural reference response, needs a detailed actuator/specimen model, never gives warning before large motions, or treats every large error as instability. Its monitoring target is the energy interaction involving the numerical substructure. Paper 2's stated target is the robustness of the outer controller loop. That is a comparison of monitored quantities and loop boundaries, not proof that the energy indicator fails in Paper 2's experiment. A direct superiority claim would require an actual comparison under the same data and conditions.

Useful vocabulary: synchronization error, feedback force, feedback work, dissipated energy, stability warning, reference structure, measured response, online evaluation. Keep *reference structure response* distinct from the outer-controller reference signal `u`.

## P08: bound evidence by the supplied virtual environment

| §1 anchor and opening subject | Each sentence's role | Connection and citations |
| --- | --- | --- |
| I1 p. 2, limits of computation | S1 states the modeling problem. S2 derives testing need under laboratory scale limits. S3 introduces HS as a bridge. S4 adds validation of new concepts | Citation groups support the HS role, with a separate citation for innovation validation |
| I2 p. 2, classes of HS | S1 introduces variants. S2 defines slow testing. S3 explains when real-time testing is required and its added demands. S4 introduces distributed variants | A taxonomy bounded by rate and resources. Citations attach to each variant |
| I3 pp. 2–3, RTHS system-level behavior | S1 states its experimental use. S2 explains partitioning and realistic boundaries. S3 explains reactions/interactions. S4 specifies the two principal reasons for use | Turns general classification into a physical explanation. Citations support use cases rather than an invented limitation |
| I4 p. 3, community initiatives | S1 identifies workshops. S2 identifies the survey. S3 states survey/primer purpose. S4 identifies MECHS. S5 states its role | Provides community context for a benchmark article. Usually unnecessary in Paper 2 |
| I5 p. 3, benchmark precedent | S1 explains benchmark usefulness. S2 identifies earlier structural-control benchmarks. S3 states their community effect | Justifies the paper's artifact, not a particular controller's superiority |
| I6 p. 3, proposed benchmark | S1 states the contribution. S2 gives its two motivations. S3 specifies realistic hydraulic models/constraints. S4 identifies supplied models and code based on laboratory equipment | Scope is made concrete through resources. No claim that every simulation is a physical test |
| I7 pp. 3–4, participant action | S1 identifies design/evaluation tasks. S2 introduces the sample PI controller. S3 identifies broader possible use. S4 gives software compatibility | Ends with use rather than results because this is a problem statement |

Abstract p. 1, S1–S10: problem definition → benchmark rationale → tracking focus → structure → models/resources → identified virtual execution → participant task → assessment → expected comparative value → sample controller. No citations.

Body check: p. 21 models servo-valve, hydraulic actuator, inner loop and CSI. §5.4 p. 29 explicitly reports virtual results and their sensitivity to partitioning, with robustness explored using randomized parameters. §6 pp. 29–31 treats physical implementation as a subsequent phase. Reuse clear testbed and reference definitions, not the article's invitation or any implied experimental status. Useful terms: transfer system, control plant, interface conditions, partitioning, robustness and performance.

## P09: define review boundaries and comparison axes

| §1 anchor and opening subject | Each sentence's role | Connection and citations |
| --- | --- | --- |
| I1 p. 3 lines 67–75, experimental methods | S1 establishes the development need. S2 defines three testing options | Defines terms before comparison. The citations accompany the method taxonomy |
| I2 p. 3 lines 76–88, loading history and boundaries | S1 identifies the determinants of response. S2 motivates HS. S3 states the comparison task. S4 identifies prescribed quasi-static histories. S5 identifies shake-table constraints. S6 explains scaling. S7 explains HS specimen selection/flexibility. S8 preserves remaining HS constraints | A fair comparison ends by retaining limitations of the preferred approach. Citations support the origin and role of HS |
| I3 p. 4 lines 89–99, real-time variant | S1 defines rate/timing relevance. S2 states resource requirements. S3 introduces hydraulic history. S4 specifies enabling improvements. S5 adds computing | Connects timing to physical and computing resources. Historical detail can be omitted in Paper 2 |
| I4 p. 4 lines 100–108, whether real time is needed | S1 states the decision factors. S2 gives a rate-effect scenario. S3 identifies material studies. S4 records contrary findings. S5 states that the issue remains unsettled. S6 identifies clearly rate-dependent devices | The synthesis preserves disagreement and conditions. Citations occur on both sides |
| I5 p. 4 lines 109–112, other time scales | S1 opens another factor. S2 gives thermal loading. S3 explains its timing consequence | A worked exception prevents overgeneralizing the previous criterion |
| I6 p. 4 lines 113–119, multi-actuator extensions | S1 identifies the extension. S2 credits existing reviews. S3 states the narrower review gap found by the authors | The gap is a specific coupled-actuator review scope, not absence of HS literature |
| I7 pp. 4–5 lines 120–129, present review | S1 states scope. S2 assigns general framework. S3 assigns testing devices. S4 assigns maHS/maRTHS coverage. S5 further identifies RTHS developments. S6 assigns challenges | A review roadmap reflects comparison axes. Paper 2 should use axes to organize literature, but should not adopt this review's genre or historical priority claim |

Abstract p. 1, S1–S6: review object → restricted maHS/maRTHS focus → framework coverage → compensation focus → alternative architectures assessed → challenges/recommendations. No citations.

Body check: §6.1 p. 25 distinguishes compensation architectures and experimental demands. §6.4 p. 27 explicitly discusses validation against numerical analyses when specimen physics is uncertain. This supports careful naming of Paper 2's numerical reference, not an assertion that its calibrated model is independent physical truth. Useful terms: dynamic compensation, substructuring, task and joint spaces, dynamic synchronization, validation.

## P10: question-led experimental comparison and local/global evidence

### Introduction sentence functions

| §1 anchor and opening subject | Each sentence's role | Connection and citation placement |
| --- | --- | --- |
| I1 p. 1, hybrid simulation | S1 introduces origins and practical value. S2 explains why a component is tested. S3 defines the numerical remainder. S4 explains coupling. S5 assigns loading-device action. S6 closes measurement feedback. S7 identifies global outputs. S8 states global assessment. S9 identifies observable local behavior. S10 synthesizes the two scales | The final local/global distinction supplies the vocabulary for the whole study. Citations accompany origins, feedback operation, and physical observations |
| I2 p. 2, distributed components and experiment selection | S1 credits successful device studies. S2 explains their selection. S3 introduces distributed innovations. S4 identifies similar component roles. S5 opens the challenge. S6 explains selection difficulty. S7 identifies facility/budget limits. S8 derives numerical retention of counterparts. S9 links fidelity to their modeling. S10 explicitly states two prior questions about selection and achievable accuracy | Each constraint leads to the next, ending in answerable questions. Local citations support device examples and the two questions |
| I3 p. 2, HSMU response to the challenge | S1 introduces the branch. S2 defines online identification. S3 states what is measured and estimated. S4 states where the estimate is used. S5 credits reported improvements. S6 identifies local assessment practice. S7 introduces a prior verification step. S8 explains the loaded counterpart specimen. S9 identifies its force comparison | A method is explained through information → operation → changed model → assessment. Citations sit at the claimed improvements and verification method |
| I4 p. 2, assumptions to test | S1 identifies two assumptions. S2 makes them the present questions with two models. S3 states the physical frame and expected distributed nonlinearity. S4 defines the three comparison routes. S5 states partitioning. S6 explains updating. S7 identifies the phenomenological case. S8 identifies the fiber case. S9 states both assessment levels. S10 defines local assessment. S11 defines global comparison. S12 specifies time/frequency interpretation | This is the strongest ending model for Paper 2: question → experiment → common comparisons → what each comparison answers. Avoid copying its twelve-sentence length |

### Abstract and body-grounded lesson

Abstract p. 1, S1–S6: measured response permits identification → updated parameters improve numerical counterparts → present fidelity question → local/global comparison routes → what each assessment tests → interpretation delivered. No citations. Unlike a generic benefits abstract, it makes the **assessment design** legible.

§4 p. 6 explicitly uses a shake-table experiment as the global reference. §4.1 distinguishes parameter convergence from restoring-force agreement and records nonunique phenomenological parameters. §5 p. 13 shows why parameter updating does not automatically remove model-form error, including the bilinear model's limited representation of the Bauschinger effect. The result can improve globally without becoming exact.

For Paper 2, mirror **mechanism question → experimental identification**, **implementation question → numerical calibration**, and **test-completion question → fixed/adaptive physical runs**. Treat the calibrated whole-frame comparison as a separate response-assessment step. Paper 2 v177 fits a specimen model to measured hysteresis and fixes it before the reference-response comparison. This is not P10's independent shake-table reference. P10 also does not establish a hard-real-time HSMU execution claim. Useful terms: local performance, global performance, parameter convergence, model selection, modeling accuracy, time and frequency domain assessment. Keep these meanings distinct from online stability estimation.

## P11: group alternatives by estimator and model representation

| §1 anchor and opening subject | Each sentence's role | Connection and citations |
| --- | --- | --- |
| I1 pp. 1–2, RTHS operation and synchronization | S1 introduces the technique. S2 defines partitioning. S3 assigns the interface. S4 names the control plant. S5 identifies desynchronization. S6 states accuracy/stability consequences. S7 explains delay sources. S8 adds uncertainty and noise | Defines the object and disturbance before methods. Citations attach to origins and particular causes |
| I2 p. 2, compensation strategies | S1 opens the solution category. S2 states conventional assumptions. S3 gives strategy families. S4 explains time-varying/frequency-dependent dynamics. S5 states the resulting difficulty. S6 introduces adaptive compensation | The relationship, rather than chronology, organizes the review. Do not inherit a blanket conventional-method limitation |
| I3 p. 2, parameter estimation | S1 introduces estimation-based adaptation. S2 credits ATS/LS. S3 credits recursive estimation. S4 groups discrete-model approaches and KF | Each source is assigned an operation. Paper 2 can compress this into one representative comparison |
| I4 p. 2, nonlinear estimators | S1 motivates EKF/UKF. S2 distinguishes their operations. S3 explains suitability. S4 credits an EKF implementation. S5 credits UKF work | Mechanism precedes applications. These cited predecessors are leads, not verified originals in this report |
| I5 p. 2, MIMO extension | S1 states the narrower application gap. S2 identifies the benefit/challenge. S3 explains cross-coupling. S4 lists additional complexity. S5 states the study strategy and benchmark. S6 states the two contributions/four cases. S7 states comparison flexibility. S8 identifies what the benchmark comparison demonstrates | Scope and evaluation are explicit. Do not turn this source's historical gap into a current absence claim |
| I6 p. 2, organization | S1 introduces the map. S2 assigns methodology. S3 assigns virtual results. S4 assigns conclusions | Explicitly naming virtual evidence usefully bounds the contribution |

Abstract p. 1, S1–S10: synchronization need → causes → SISO/MIMO scope distinction → MIMO challenge → framework → estimator mechanism → model representations → benchmark evaluation → simulated conditions/four cases → selected comparison result. No citations.

Body check: §3.1 p. 6 identifies a virtual platform. §2.2 p. 3 retains desired and measured coordinates, and §4 p. 12 reports tracking in actuator and frame coordinates and distinguishes computational cost from tracking robustness. Do not assert an inability to regulate a coordinate merely because its target is zero, or infer a hardware deadline guarantee from simulation timing. Useful terms: parameter estimation, transfer function model, state-space model, cross-coupling, measurement noise, tracking performance. Nonlinear parameter estimation does not itself prove validation on a physically nonlinear specimen.

## Cross-benchmark lessons to use in Paper 2

1. **Open with the next physical or scientific need.** P07 I5 derives monitoring from residual uncertainty. P10 I2 derives model updating from distributed components and laboratory constraints. Paper 2 should open with the evolving experiment and then identify the assessed loop. A long history of testing or benchmarks is unnecessary.
2. **Let each next sentence answer the question created by the preceding one.** A useful sequence is imposed displacement → transfer-system interaction → changing specimen dynamics → possible loss of margin → online information/action. A transition word cannot supply a missing physical relation.
3. **Compare common quantities.** P07 separates synchronization error and stability. P06 compares architecture/information needs. P10 separates parameter/model fit and whole-system response. Paper 2's review should compare monitored quantity, loop boundary, required signals/models, action, and demonstrated evidence.
4. **State what prior work achieves before bounding the question.** P03 already integrates online indicators and adaptive action. P07 already provides an online force-based warning without an experimental-plant model. Those capabilities are part of the argument, not obstacles to be dismissed.
5. **Make citations local.** Published benchmarks mix narrative author citations, parenthetical groups, and bare numbers. Retain their proposition-level placement, while applying Paper 2's stricter author-name-plus-number rule. Cite a source at its specific finding. Do not attach a list to a general gap sentence.
6. **End with the actual study and evaluation.** P10 is the strongest experimental model. P01 correctly identifies virtual demonstration. P02/P08 are benchmark artifacts and P09 is a review. Their community invitations, resource inventories and review roadmaps are not suitable contribution endings for Paper 2.
7. **Use measured results without inflated adjectives.** Replace generic effectiveness claims with the actual observation and comparison. Completion of the planned loading and avoidance of growing oscillation are clearer than an unqualified safety guarantee.
8. **Treat the reviewed set as rhetorical coverage.** These eleven papers do not prove novelty across the field. Third-party claims inside their introductions remain unverified until their originals are read. A complete introduction can make a bounded experimental contribution without asserting first use or general superiority.

### Vocabulary and distinctions

| Reusable precise term | Meaning to preserve in Paper 2 |
| --- | --- |
| hybrid simulation, numerical substructure, physical substructure/specimen | The coupled structural experiment and its two parts |
| transfer system, control–structure interaction | The hardware/control pathway and its coupling with the specimen. Use the approved inventory including inner loop, servo-valve, actuator and CSI |
| outer controller, outer controller loop | A designed controller versus the loop whose robustness is assessed |
| desired displacement `d`, reference `u`, command `v`, measured displacement `y` | Distinct signals. Do not call `u` the unmodified numerical displacement if phase lead intervenes |
| initial stiffness, stiffness loss, gain amplification | A specimen property, its observed change, and the resulting loop-dynamics mechanism in the tested system |
| tracking performance, stability margin, reference-response agreement | Different outcomes. One does not certify the others |
| online monitoring, adaptive controller, adaptive factor `λ` | Estimation, intervention, and the variable used for scaling. Use the approved adaptive-controller wording |
| prior identification, calibration, reference response | Different information sources. Lack of a full-structure response does not imply lack of all prior knowledge |
| virtual demonstration, physical experiment, calibrated numerical reference | Different evidence types, named explicitly |

## Bounded claim-source matrix for the proposed literature review

| Reader question | Original-body-supported finding | Role in Paper 2 | Boundary |
| --- | --- | --- | --- |
| Why assess changing experiments online? | P03 pp. 4–8 combines updating, uncertainty, run-time indicators and protective action, with numerical sudden stiffness loss | Establish existing integrated monitoring/control capability | Do not claim no previous online updating under degradation |
| What does an energy indicator monitor? | P07 §2.2–2.3 pp. 3–4 compares feedback work and numerical dissipation, §5 p. 13 identifies its signals/model independence | Credit the closest force-based online alternative and distinguish the assessed quantity | No head-to-head failure or superiority statement is established |
| Is tracking error the same as instability? | P07 §4.1 p. 6 includes a stable response with large error, §5 p. 13 separates safety from reference accuracy | Explain why a robustness indicator is a separate task | Do not imply that every accuracy metric is a stability margin |
| What do adaptive tracking studies establish? | P05 §3–4, P06 §5–6, P11 §3.1 and §4 give virtual tracking/uncertainty evaluations | Show established adaptation and motivate a different monitoring objective | They are not verified physical tests of Paper 2's outer-loop mechanism |
| What exactly did Paper 1 introduce? | P01 §2–4 investigates degradation and outer-loop robustness, §5 switches controllers, §6 updates a parametric plant through estimated stiffness in virtual cases | Direct predecessor and technical attribution | No publication year/DOI is established. Do not call Paper 2 a new NCF indicator |
| What remains for this follow-on? | P01 §7 explicitly identifies future experimental validation. Paper 2 §2–4 supplies an experimental implementation and tests | Bound the contribution to this method and implementation | This establishes a follow-on need, not global first experimental use |
| What is the comparison reference? | P10 §4 p. 6 uses an independent shake-table experiment. P09 §6.4 p. 27 discusses numerical-reference difficulty | Name Paper 2's calibrated numerical reference accurately | Model-fit agreement is not independent whole-structure experimental validation |

Use P02/P08 selectively for structural-test/benchmark context, P09 for synthesis, and P04 if a distinction between long-term degradation assessment and within-test control is needed. **Rhetorical reading does not require citing all eleven works in the manuscript.** Do not pad the review with papers that do not advance its question.

Unresolved technical-literature leads include Ahmadizadeh and Mosqueda's EEI, original FEI studies, and the original high-order/gain-and-delay predictors cited by Paper 1. This report has not read those originals. They cannot support detailed comparative restrictions through P01/P07 alone. Existing local originals elsewhere in the archive can resolve them in the parent research task. No new access attempts are claimed here.

## Specific question-led Paper 2 introduction plan

The paper-level question is divided into three assessable questions:

1. Does Paper 1's stiffness-loss/gain-amplification mechanism appear in the physical outer controller loop?
2. How can its NCF indicator be estimated during an experiment when measurements do not identify every relevant frequency reliably?
3. Can the estimate guide continuous controller scaling so the planned hybrid loading is completed as the specimen softens and partly regains stiffness?

Reference-response agreement is an additional evaluation of the completed test, not a fourth meaning of stability. An introduction should explain this study contract without presenting the numerical calibration as a second physical experiment.

### 1 Introduction: opening paragraph

**P1. Reader question: Why does this physical experiment need monitoring?**

- Opening proposition: hybrid simulation uses a physical specimen within a numerically represented structural system.
- S1 assigns the numerical and physical roles in one concise definition.
- S2 explains that the transfer system imposes computed interface motion and measured force closes the numerical substructure loop.
- S3 explains that specimen evolution changes the coupled dynamics during loading.
- S4 states the practical consequence: tracking and stability must be maintained as the experiment evolves.
- Citation placement: named attribution to a verified framework source, preferably Silva et al. or Maghareh et al., at the operational claim. Use Gomaa et al. at the changing-dynamics claim if introducing the mechanism here.
- Forward relation: the reader now needs to know what prior control and monitoring methods measure. Avoid the detailed safety/equipment inventory already in §2.1.

### 1.1 Literature review

**P2. Reader question: What can be established before a test, and what can be updated during it?**

- Opening proposition: experiment design and run-time monitoring answer related but different questions.
- S1 explains partitioning sensitivity/critical-delay assessment within the verified benchmark context.
- S2 credits Silva et al. for the shared benchmark and its tracking/response evaluation.
- S3 credits Maghareh et al. for REFORM's model updating and run-time sensitivity/threshold information.
- S4 states how its indicator is connected to a protective decision.
- S5 identifies the comparison axis: what evolving dynamics and what loop quantity enter the monitored measure.
- Citations: P08 §3/§5 for benchmark context only as supported by its original, P03 pp. 4–8 for the actual run-time method. Do not say all delay-based work is offline or fixed-model.
- Forward relation: move to an online method using observed force, so the review does not restrict the comparison to parametric models.

**P3. Reader question: How does existing online monitoring distinguish error from instability?**

- Opening proposition: an online energy balance provides an alternative to updating an experimental-plant model.
- S1 credits Gálmez and Fermandois for the Stability Warning Indicator.
- S2 explains its comparison of experimental feedback work with numerical dissipated energy.
- S3 identifies the required force/numerical signals and absence of an experimental-substructure/transfer-system model requirement.
- S4 explains its demonstrated ability to warn before large displacement in the reported virtual linear cases.
- S5 distinguishes that energy interaction from the outer controller loop's robustness margin.
- Citations: P07 §2.3 pp. 4, §3.1 p. 5 and §5 p. 13, adjacent to each source proposition. EEI/FEI may be added only if their own originals have been checked.
- Forward relation: monitoring has been established. The next paragraph addresses how a controller responds to uncertainty, without conflating adaptation with measurement of a margin.

**P4. Reader question: What does adaptive tracking add, and what different task does the present study assess?**

- Opening proposition: adaptive compensation changes controller/compensator parameters to maintain interface tracking under uncertainty.
- S1 identifies the common tracking task.
- S2 groups Aguila et al. and Quiroz et al. by compensation mechanism and calibration/information requirements.
- S3 uses Ruiz and Song for nonlinear parameter estimation and alternative plant representations if needed.
- S4 explicitly identifies their virtual benchmark evidence.
- S5 states Paper 2's different task positively: use an estimated robustness margin to determine the adaptive factor for the outer controller.
- Citations: P05 §3–4, P06 §5–6, P11 §3.1/§4. No claim that these methods cannot handle degradation, nonlinearities, or a zero-command coordinate is justified by this comparison.
- Forward relation: explain the direct predecessor that supplies this particular margin and loop boundary.

**P5. Reader question: What did Paper 1 establish that this experiment tests?**

- Opening proposition: Gomaa et al. examined specimen degradation as a source of outer-controller-loop instability.
- S1 gives that attributed finding.
- S2 explains the physical chain: stiffness loss → greater response under unchanged control → gain amplification → reduced robustness in the studied loop.
- S3 identifies the NCF OSI as Paper 1's indicator.
- S4 states its stiffness-based parametric updating and controller-switching implementation.
- S5 identifies the virtual modified-benchmark evidence and the experimental follow-on question.
- Citations: P01 §2–4, §5, §6.3–6.4, §7. Keep the mechanism conditional on the system dynamics. Do not reproduce Paper 1's unverified claims about every other indicator.
- Forward relation: physical implementation requires a usable estimate from the measured experiment, and the present paper addresses that issue.

**P6. Reader question: What practical question remains for implementing this indicator?**

- Opening proposition: experimental implementation must obtain the indicator from the observed signals while the specimen changes.
- S1 states this bounded implementation need.
- S2 explains why the relevant frequencies need not all be reliably excited during structural loading.
- S3 identifies the response of this study: combine direct identification, output-power inference and prior identification of the initial state according to the evidence at each frequency.
- S4 links the estimate to continuous controller-output scaling.
- S5 closes on the resulting experimental question rather than claiming a new universal monitoring category.
- Evidence: current §3.1 and §3.2, verified against implementation by the parent task before finalized prose. This is present-study reasoning, not a limitation to attribute to P07 or the adaptive-tracking literature.
- Forward relation: §1.2 can now state exactly which tests answer those questions.

### 1.2 Research objectives and scope

**P7. Reader question: What is verified physically, and how?**

- Opening proposition: this study experimentally verifies and implements Paper 1's NCF OSI framework.
- S1 states that objective and attribution.
- S2 identifies initial/damaged plant identification as the check of the gain-amplification mechanism.
- S3 identifies numerical calibration with known margins as the estimator/adaptive-controller assessment.
- S4 identifies the fixed/adaptive hybrid simulations of the three-story frame with a physical column specimen as the implementation test.
- S5 states the compared practical outcome: instability and early termination versus stable completion of the planned loading, within the demonstrated cases.
- Evidence: current §2.2–2.3, §3.2, §4.1–4.4. Do not imply randomized physical trials, independent specimens matched statistically, a physical parameter sweep, or a new switching-stability proof.
- Forward relation: distinguish successful completion from the separate accuracy/reference assessment.

**P8. Reader question: What does the response comparison establish, and where is the evidence presented?**

- Opening proposition: tracking and structural response are evaluated separately from monitoring and completion.
- S1 states the tracking/whole-frame criteria without numerical details.
- S2 identifies the complete-frame reference as a numerical model using a specimen representation calibrated to measured hysteresis, with parameters fixed before computing the response errors.
- S3 gives a short map: Section 2 physical motivation and mechanism, Section 3 estimator/adaptive controller and calibration, Section 4 hybrid tests and reference comparison.
- Evidence: current §4.5 and the actual existing section headings. Preserve the existing numbering. Do not invent a conclusions section or claim an independent full-frame shake-table experiment.
- Ending: leave the reader at the physical identification question that §2 actually answers. If the paragraph becomes audit-like, retain the numerical-reference identification with the evaluation scope in P7 and reduce P8 to two sentences.

An approximately 850–1,100-word introduction is a reasonable editorial target, not a requirement from the originals. Eight paragraphs earn two subsections: five literature paragraphs compare methods, and two scope paragraphs identify the paper's tests. If compression is needed, merge P7/P8 before deleting the explicit literature-review heading. The detailed mechanism and safety material in existing §2.1 must not be repeated sentence for sentence. A short opening in Section 1 can establish the question while Section 2 supplies the physical evidence.

## Recommended abstract structure

Use a single paragraph of approximately 200–250 words unless the target journal specifies otherwise. None of the eleven benchmark abstracts contains literature citations. The recommended abstract therefore gives attribution through the study's relationship to prior work without a citation catalogue, subject to the final journal style.

| Sentence | Specific job | Evidence and drafting constraint |
| --- | --- | --- |
| A1 | Establish that specimen stiffness loss can reduce outer-controller-loop stability during hybrid simulation | P01 mechanism and Paper 2 §2. Do not start with a broad history of infrastructure testing |
| A2 | State that this paper experimentally verifies and implements the previously developed NCF OSI framework | Attribute the indicator's origin in the introduction. Do not present the margin itself as new |
| A3 | Identify the physical mechanism test and its main quantitative observation | Current §2.3 reports 25% stiffness loss and approximately 2.4-fold gain amplification, with margin 0.59 → 0.34. Use one compact result, after the parent verifies consistency with the final equations/results |
| A4 | State how the indicator is estimated during the experiment | Reference `u` and measured displacement `y`, with direct identification, output-power inference and the initial-state prior. Explain their common purpose, not all branch equations or symbols |
| A5 | Link the estimate to the adaptive factor that scales the outer controller output | Continuous adaptive scaling is the intervention. Avoid claiming a guarantee inherited from Paper 1's switching proof |
| A6 | State how the estimator/control settings are assessed | Numerical cases with known margins, distinct from the physical hybrid tests. No claim of a physical wideband/narrowband validation campaign |
| A7 | Identify the frame/column experiment and give the decisive fixed/adaptive result | Current §4.3–4.4 reports fixed-controller termination around 4.7 s and completion with the adaptive outer controller. Name the same loading condition without calling the records a statistically matched test set |
| A8 | Close with what the demonstrated outcome establishes | Physical feasibility of margin-guided adaptation and completion under the tested specimen changes. If response accuracy is included, identify the calibrated numerical reference and use the actual reported criteria. Do not claim exact recovery of the full-structure response |

If space is limited, combine A4/A5 and A6/A7. Prioritize the physical result over estimator tuning settings, every branch symbol, sampling rates or a list of comparison metrics. Do not state that the physical test proves the true margin stayed above 0.4 unless the experimental evidence actually computes that quantity. The physical adaptive result and the numerical true-margin calibration support different statements.

## Handoff checks and limits

- The report completes the requested rhetorical reading and gives a specific front-matter structure. It does not supply edited manuscript prose or claim that a complete technical landscape review has been conducted.
- The parent writer should build one bibliography in first-appearance order and use each author beside each reference number. The existing v177 numbering is not a reason to call Paper 1 permanently `[2]`.
- The actual v177 article opens with a temporary familiarity note and Section 2. A complete Section 1 should replace the need for that note, through the manuscript's version workflow.
- Keep `d`, `u`, `v`, `y`, `λ`, the two loop boundaries and the information requirements consistent with the final formulation. This rhetorical analysis does not reconcile margin equations or authorize a mathematical change. Do not transfer a Paper 1 margin guarantee or controller-switching proof by verbal analogy.
- Do not call the estimator model-free, calibration-free or free of prior identification. If *reference-free* is used at all, specify that the missing quantity is an independent full/reference-structure response during monitoring. The controller reference signal and initial-state spectral reference still exist.
- Claims of first use, general superiority, predictive lead time, universal nonlinear stability, MIMO experimental verification or independent whole-frame physical validation are not established by this report.
- The user has already authorized applying finished reviewed prose. That authorization does not expand this research role into manuscript editing. This report is ready for the parent writer and contextual reviewer, with the original-source anchors above.
