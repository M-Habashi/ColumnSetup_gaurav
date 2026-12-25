# Revised proposition outline

1. Why compensate? Rate-sensitive numerical–physical force and motion exchange requires displacement control. Distinguish local tracking from whole-structure agreement, then introduce multiple interface motions.
2. What makes the plant coupled? The two-actuator coupler imposes translation and rotation, and cross-channel transfer functions and measured load asymmetry explain the control challenge.
3. What does adaptation already establish? Verified single-actuator robust/adaptive originals motivate adaptation under uncertainty. Their scope leads to the added interaction between actuator channels.
4. What is the closest verified competing method? CATS already supplies conditional RLS adaptation with dynamic-decoupled PID or model-based optimal control on this benchmark. Compare architecture and plant information rather than claiming first use of adaptation.
5. What still requires assessment? Criterion-dependent improvements, actuator asymmetry and upper-story errors connect the competitor's results to the benchmark's distinct performance measures.
6. What engineering requirement motivates this design? Per-actuator adaptation leaves physical coupling in place. Calibration and performance across uncertain plants must be assessed in actuator and interface coordinates.
7. What is contributed and evaluated? RoDeAC supplies per-actuator RLS compensation and calibration, evaluated virtually across modeled plant uncertainty and three earthquake records. No physical validation or universal stability result is inferred.

# Revised introduction and integrated literature review

Real-time hybrid simulation (RTHS) allows a structural component to be tested physically while the surrounding structure is represented numerically. The specimen supplies restoring forces to the numerical model, and the numerical response supplies the interface motion that the transfer system must impose. When specimen behavior depends on loading rate, this exchange must preserve the time scale of the structural response. Silva et al. [1] provided a benchmark for examining the displacement control needed to enforce that exchange. Their formulation distinguishes actuator tracking from agreement between the hybrid response and the complete reference structure, establishing two related requirements for evaluating compensation.

Enforcing several interface degrees of freedom adds interactions that a single displacement channel cannot represent. Condori Uribe et al. [2] developed a multi-axial RTHS benchmark with two hydraulic actuators connected to a steel frame through a stiff coupler. The coupler converts actuator displacements into frame translation and rotation, while the specimen and loading assembly couple the actuator dynamics. Their identified transfer-function matrix includes the response of each actuator to both command inputs. Physical tests also show that frame deformation produces different forces in nominally similar actuators. Compensation must therefore address the assembled plant rather than infer its behavior from the actuator specifications alone.

Adaptive control provides a basis for responding to uncertain plant behavior during a test. Gálmez and Fermandois [3] used gradient-based adaptive compensation and particle-swarm calibration, evaluating uncertain and nonlinear specimens in virtual single-actuator RTHS. Li et al. [4] combined bounded-gain forgetting least-squares estimation with sliding-mode control and assessed virtual cases with uncertain plants and specimen changes. These results support adaptation as a means of accommodating dynamics that differ from the initial design model. Moving to a coupled loading assembly adds the question of how adaptation in one actuator channel interacts with motion in the other.

Adaptive multi-axial compensation has already been investigated on the relevant benchmark. Aguila et al. [5] combined conditional adaptive time series (CATS) compensation with a dynamic decoupler and separate proportional-integral-derivative (PID) controllers. Their decoupler uses the plant transfer functions to reduce cross-channel interactions, and added dynamics make its implementation realizable. Their CATS compensators use recursive least squares (RLS) with conditional adaptation to update compensation parameters. Aguila et al. [5] also examined CATS with linear quadratic Gaussian and model predictive control. The predictive implementation uses a nominal state-space plant and Kalman state estimation. This work establishes a direct comparison for a decentralized adaptive architecture because it already combines adaptation with explicit treatment of actuator coupling.

The reported performance illustrates the need to compare complete hybrid responses as well as actuator motion. Aguila et al. [5] found that compensation reduced actuator delays, but no controller gave the best result for every criterion. In their reported comparison, improvements at the interface accompanied larger upper-story response errors than those obtained with the baseline linear quadratic Gaussian controller. Actuator one also remained more difficult to control than actuator two. Condori Uribe et al. [2] separately defined actuator-tracking, interface-estimation and global-response criteria, allowing these effects to be distinguished. The engineering objective is thus broader than minimizing a delay estimate or improving the better-performing actuator.

For a decentralized compensator, assigning an adaptive update to each actuator does not remove the off-diagonal dynamics of the coupled plant. Its calibration must provide initial conditions that permit useful adaptation as the actual plant departs from the nominal model. Performance under uncertain plant realizations is consequently central to assessing the design. The coordinate transformation also matters to interpretation: small errors in actuator displacements must be examined alongside the reconstructed translation and rotation at the structural interface. Together, these requirements motivate a comparison based on calibration, coupling and uncertainty, rather than on the presence of multiple actuators or RLS alone.

This study develops a robust decentralized adaptive compensator, RoDeAC, for the multi-axial RTHS benchmark. Target interface translation and rotation are transformed into actuator coordinates, and an RLS adaptive compensator is implemented for each of two actuators. Calibration and displacement tracking are assessed in virtual cases for the three-story, three-bay planar frame. Random parameters define a family of plant frequency responses that represents modeled uncertainty in specimen–actuator interactions. Evaluation uses three earthquake ground motions and examines actuator displacement tracking together with the corresponding translational and rotational interface responses. These virtual cases provide the evidence for assessing the proposed compensator under the specified coupled and uncertain conditions.

# Unified numbered bibliography

[1] Silva, C. E., Gomez, D., Maghareh, A., Dyke, S. J., and Spencer, B. F., Jr. *Benchmark control problem for real-time hybrid simulation*. Author preprint dated February 6, 2019, Updated_V23 in the official companion archive. Journal record: Mechanical Systems and Signal Processing, 135 (2020), 106381. https://doi.org/10.1016/j.ymssp.2019.106381. Claims checked against the supplied author preprint.

[2] Condori Uribe, J. W., Salmeron, M., Patino, E., Montoya, H., Dyke, S. J., Silva, C. E., Maghareh, A., Najarian, M., and Montoya, A. (2023). Experimental benchmark control problem for multi-axial real-time hybrid simulation. *Frontiers in Built Environment*, 9, 1270996. https://doi.org/10.3389/fbuil.2023.1270996.

[3] Gálmez, C., and Fermandois, G. (2022). Robust adaptive model-based compensator for the real-time hybrid simulation benchmark. *Structural Control and Health Monitoring*, 29(7), e2962. https://doi.org/10.1002/stc.2962.

[4] Li, H.-W., Wang, F., Ni, Y.-Q., Wang, Y.-W., and Xu, Z.-D. (2022). An adaptive and robust control strategy for real-time hybrid simulation. *Sensors*, 22(17), 6569. https://doi.org/10.3390/s22176569.

[5] Aguila, A. J., Li, H., Palacio-Betancur, A., Ahmed, K. A., Kovalenko, I., and Gutierrez Soto, M. (2024). Conditional adaptive time series compensation and control design for multi-axial real-time hybrid simulation. *Frontiers in Built Environment*, 10, 1384235. https://doi.org/10.3389/fbuil.2024.1384235.

# Sentence repairs

## Opening replacement

“Real-time hybrid simulation (RTHS) combines physical substructure testing with a numerical model of the surrounding structure, as implemented in the benchmark of Silva et al. [1].”

Relation added: defines the numerical–physical arrangement before the supplied next sentence narrows to real-time testing of rate-dependent components. It does not attribute the invention of RTHS to the benchmark authors.

## Middle replacement

“In the multi-axial benchmark of Condori Uribe et al. [2], multiple actuators reproduce translation and rotation at the interface while interacting through the shared specimen.”

Relation added: turns the preceding motivation for multidimensional testing into the specific actuator and interface requirements that explain the following sentence about extra DOFs and couplers.

## Closing replacement

“The following sections present the proposed compensator, its calibration procedure, and its evaluation in virtual maRTHS cases with uncertain plant models.”

Relation added: supplies a methods-to-evaluation roadmap before the supplied sentence identifying Section 6 as the discussion of findings. The surviving caption provides no reliable numbering for the intervening sections, so none is invented. The roadmap uses only the supplied study facts.

# Repaired weak paragraph

Accurate RTHS depends on enforcing compatible interface motion while returning the specimen forces to the numerical model. Silva et al. [1] distinguished the resulting actuator-tracking and global-response requirements in their benchmark. Adaptive methods already address more than a fixed delay: Gálmez and Fermandois [3] evaluated compensation with uncertain and nonlinear specimens, and Aguila et al. [5] demonstrated conditional RLS-based compensation on the coupled multi-axial benchmark. The remaining design question here concerns calibration and the performance of a decentralized adaptive architecture as the coupled plant varies. This study therefore develops RoDeAC with an RLS compensator for each actuator and evaluates displacement tracking in virtual multi-axial benchmark cases under modeled plant uncertainty and three earthquake ground motions.

False or unverified statements corrected:

- “Revolutionary” supplies no technical proposition. RTHS does not itself guarantee accuracy or stability for every structure.
- The assertion that all prior studies address delay alone is contradicted by the verified adaptive and uncertainty studies.
- Neither priority as a “first complete solution” nor coverage of every nonlinear specimen is established. The contribution is the specified compensator and its evaluation.
- Full-scale physical validation is false for the supplied study. Its evidence consists of virtual multi-actuator benchmark cases with a linear-elastic reference frame and uncertain control-plant models.
- The removal of all uncertainties and the absence of any need for validation are unsupported. The study demonstrates performance only within its supplied evaluation scope.

# Source-access audit and evidence ledger

This audit is separate from the manuscript prose. Five original works support the review. The three local narrative files are extractions of the complete eligible originals named in the packet. No target original or target introduction was opened. The supplied brief is the sole source of target method and evaluation facts. New Scite searches and editorial rechecks were unavailable under the shared monthly-quota notice.

| Ref. | Original version and sections actually read | Evidence and very short excerpt | Claim type and limits |
| --- | --- | --- | --- |
| [1] | Local `writing/ref_papers/P08/fulltext.txt`, author preprint dated 2019-02-06. Title/abstract and introduction, §3.1, §3.3 and implementation/metric passages on printed pp. 9–10 and 15–18. | Transfer dynamics and partition sensitivity, separate tracking/global measures. Excerpt: “frequency-dependent time-lag”. | Original benchmark formulation. Virtual models are based on laboratory components. The read version is the author preprint, not the 2020 journal typeset text. |
| [2] | Local `writing/ref_papers/P02/fulltext.txt`, publisher version published 2023-11-28. Front matter/overview, §3.6, §3.7/Table 1, §4 overview, §4.2, selected §4.3 coordinate-map passages, §4.4 uncertainty passages/Table 2, §5.1, §5.4/Figs. 23–25 and closing remarks. Printed pp. 1–2, 11–13, 16–23 and 25–26. | Eq. 19 includes off-diagonal transfer paths. Physical ramp tests explain load asymmetry. Excerpt: “a family of frequency response functions”. | Direct original methods and physical results. Physical evidence belongs to the benchmark authors, not the present RoDeAC study. The virtual plant family perturbs model parameters. |
| [3] | Publisher full HTML, overview, §§2.1–2.2, §4 calibration passages around Eqs. 18–20, §5 opening/§5.1 and nonlinear-result paragraphs before §6, then §6. Web line ranges 105–108, 130–204, 288–347, 418–448. | Gradient update, nominal transfer model, stochastic offline optimization. Excerpt: “particle swarm optimization”. | Direct method and virtual results. Single-actuator scope. No proof of universal robustness is borrowed. |
| [4] | PMC archived original, metadata/abstract, §2 overview and §§2.1–2.2, §§3.1–3.3.1, start of §3.3.2 and results/Table 7. Web ranges 35–108, 120–162, 168–227, 386–472, 479–564, 601–641. | Bounded-gain estimation with sliding-mode control, uncertain and changed virtual plants. Excerpt: “the sign of b is known and constant”. | Direct method and virtual results. Scalar actuation formulation, bounded estimation-error assumptions. Does not establish multi-actuator coupling performance. |
| [5] | Local `writing/ref_papers/P05/fulltext.txt`, publisher version published 2024-05-13. Metadata/abstract and introduction, §2.1 opening and scope/metric passages, §2.2, §§2.3.1–2.3.3, selected §2.3.4 tuning passages, §§2.4.1–2.4.2, Tables 2–3 and selected Table 4 rows, §3/Figs. 9–12 and §4. Printed pp. 1–3, 5–15. | §2.3.4 specifies RLS and conditional adaptation, §2.3.1 gives the decoupler, §2.4.2 gives nominal-model MPC and state estimation. Excerpt: “best performance per criterion was not uniform”. | Direct same-benchmark competitor. Virtual evidence. Its upper-story tradeoff is observed for the reported comparison, not a universal defect of CATS or MPC. |

Historical eligibility: [1] is the explicitly dated 2019 author version, [2] was published on 2023-11-28, [3] first published on 2022-03-18, [4] published on 2022-08-31 and [5] published on 2024-05-13. All precede the strict discovery cutoff of 2024-07-07 as well as the study cutoff of 2024-07-08. Complete author order and DOI were checked in each original's title/front matter or publisher metadata. Search crawl ages were not used as publication evidence. Later results, including a nonlinear-parameter-estimation multi-axial paper and a 2025 discrete-feedforward paper, were excluded without opening their originals.

## Comparison used to frame the question

| Work | Quantity and information | Intervention and uncertain condition | Evaluation scope |
| --- | --- | --- | --- |
| Silva et al. [1] | Actuator motion and full-reference response, identified component models | Benchmark permits controller comparison across partitioning and uncertain plants | Single-actuator virtual benchmark definition |
| Condori Uribe et al. [2] | Actuator displacements/forces, coordinate maps and identified 2 × 2 plant | Coupled actuator/specimen dynamics and parameterized plant uncertainty | Multi-axial virtual platform plus original physical benchmark demonstration |
| Gálmez and Fermandois [3] | Command/target/measured displacement and a nominal transfer model | Gradient adaptation and offline calibration | Virtual single actuator |
| Li et al. [4] | Input/motion data and a simplified model | Least-squares/sliding-mode design | Virtual single actuator |
| Aguila et al. [5] | Target and measured actuator signals, identified transfer matrix or state-space model | Conditional RLS compensation with explicit decoupling or optimal control | Same virtual multi-axial benchmark, criterion-dependent results |
| Supplied study | Interface motion mapped to actuator targets and per-actuator compensation | RoDeAC calibration and RLS updates with random-parameter plant FRFs | Three earthquake motions, virtual multi-axial cases |

The comparison supports a specific design-and-evaluation question. It does not establish historical priority for decentralized compensation, actuator-coordinate control, RLS, robustness or adaptive multi-axial testing.

## Material revisions after the initial draft

1. Added the physical reason to retain the real-time scale before discussing control and metrics.
2. Replaced the broad claim that actuator specifications do not establish overall capability with a direct explanation of cross-channel plant dynamics and measured load asymmetry.
3. Made the closest competitor's existing conditional RLS adaptation explicit. Its model-based decoupler and predictive alternatives now lead directly to the present architectural comparison.
4. Restricted the upper-story tradeoff to the competitor's reported comparison. No comparative superiority over that method is claimed for RoDeAC.
5. Replaced the initial paragraph's audit-like discussion of what does not count as a contribution with engineering requirements for calibration, residual physical coupling and coordinate-based interpretation.
6. Kept the study objective and evaluation in one final paragraph. Its evidence is identified positively as virtual cases. No NCF-margin monitor, switching law, formal universal stability guarantee, nonlinear-specimen coverage or new physical experiment was inferred.
7. Completed the three contextual sentence replacements and the weak paragraph independently of the target original.

## Unresolved evidence and access limitations

- A relevant original is Najafi, Fermandois and Spencer, *Decoupled model-based real-time hybrid simulation with multi-axial load and boundary condition boxes*, Engineering Structures 219 (2020), 110868, DOI 10.1016/j.engstruct.2020.110868. The publisher original returned 403. Its author's publication record was accessible but supplied only an abstract and a publisher PDF link. The dissertation repository and stable PDF fallback were inaccessible through the web tool. Its detailed method and physical result therefore remain unverified here. It is not in the cited bibliography, and the review makes no claim to originate actuator-coordinate/decentralized control.
- The original 2013 ATS and 2019 CATS papers were discovery leads, but their bodies were not obtained. They are not independently cited. Claims about the actual 2024 CATS implementation are verified directly in Aguila et al. [5].
- A neighboring-method search covered hydraulic multivariable decoupling and decentralized robotic estimation. Its metadata leads were not body verified and were not added to the bibliography. Neither a search failure nor an irrelevant complete source was used to prove absence of a competing method.
- Current editorial notices could not be independently rechecked with Scite. No assertion that all cited sources are free of subsequent notices is made.
- The supplied study facts do not specify a target calibration optimizer, numerical error values, detailed RLS update constraints or an exact section map. None is invented. No future experimental commitment is added to the introduction.
- Evidence status: cited method/result propositions were checked in the original sections listed above. The wider historical comparison remains incomplete because the relevant actuator-coordinate original could not be read. The narrowed question is not a priority claim.
- Blinding: target-family matches were removed inside the tool wrapper before search metadata was shown. No target introduction text was displayed or used. Repairs were first read only after saving `initial.md`.
- Audit-output deviation: an early metadata formatter exposed a partial temporary signed dissertation-download URL in a search result. Query-string redaction was then added. No such URL is retained in these files. This was distinct from target-content exposure.
