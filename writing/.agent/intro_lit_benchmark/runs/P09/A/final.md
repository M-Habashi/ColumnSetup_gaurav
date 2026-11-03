# P09/A — refined reconstruction

## Paragraph outline

1. **Why combine numerical and physical substructures?** Establish the practical testing problem and explain the distinction between extended-time HS and RTHS for rate-dependent response.
2. **What do multiple actuators enable?** Use physical wall testing to establish coordinated translations, rotations and mixed force/displacement loading, while distinguishing prescribed loading from hybrid coupling.
3. **Why are kinematics and coupled control central?** Describe an existing Cartesian multi-axial RTHS framework and its physical validation, including simultaneous control of zero-prescribed coordinates.
4. **What does real-time execution add?** Connect numerical-model workload to multi-rate coordination using an original physically verified interface method, without treating that study as multi-axial validation.
5. **How should capability be assessed?** Distinguish tracking, structural-response accuracy and stability, and distinguish virtual benchmark evidence from physical testing.
6. **What integration already exists?** Recognize REFORM-I and develop the complementary need to relate such functions to devices, kinematics and interface configurations.
7. **What does this review contribute?** State the synthesis scope, comparison structure and research-agenda contribution without inventing a controller or validation campaign.

## Introduction

Structural performance assessment requires experimental evidence when the response of critical components cannot be represented confidently by numerical models alone. Testing an entire structure, however, places substantial demands on laboratory space, loading equipment and specimen construction. Hybrid simulation (HS) addresses this problem by combining a physical substructure with a numerical representation of the remaining system. Their exchange of interface motions and reactions allows a component to be studied within its surrounding structural system. Silva et al. [1] distinguish conventional HS conducted on an extended time scale from real-time hybrid simulation (RTHS), which is needed when rate dependence materially affects the experimental response. In either approach, reproducing the interface conditions is essential to representing the interaction between the tested component and the numerical substructure.

Multiple actuators expand the boundary conditions that can be reproduced beyond a single imposed translation. Their coordinated motion can generate translations and rotations, while their forces combine into interface forces and moments. Marley et al. [2] described reinforced-concrete wall experiments using two Load and Boundary Condition Boxes and software combining displacement control in selected coordinates with force control in others. These physical experiments established multi-actuator loading capability under prescribed cyclic protocols. Using such equipment in HS additionally requires the boundary conditions to evolve through online interaction with a numerical substructure. Distinguishing the loading device from the hybrid procedure makes it possible to compare experimental capabilities without equating every multi-actuator test with HS.

Hybrid coupling also requires consistency between structural coordinates and actuator coordinates. Actuator strokes and sensor readings must be transformed into motions of the specimen interface, and the loading assembly introduces dynamics that couple the controlled directions. Fermandois [3] developed a multi-axial RTHS framework combining Cartesian kinematics, system identification and model-based feedforward-feedback compensation. Physical tests used a small-scale loading assembly and a steel-column specimen. The hybrid example prescribed a nonzero displacement in one lateral direction while simultaneously controlling the other Cartesian coordinates at zero. This validation therefore addressed coordinated boundary-condition enforcement, including suppression of unintended motion. It also illustrates why the available controlled coordinates, the nonzero target motions and the boundary conditions exercised in a particular experiment should be reported separately.

Real-time execution adds a computational requirement to these geometric and control requirements. The numerical solution and the commands applied to the specimen must remain coordinated within the available execution time. Maghareh et al. [4] developed the Adaptive Multi-rate Interface to connect a numerical substructure evaluated at a coarser time interval with physical-substructure control at a finer interval. Numerical comparisons and physical experiments with an MR damper demonstrated its use with a more demanding numerical model. Although this study did not validate a multi-axial loading assembly, it established rate transitioning as an enabling function for real-time experimentation. Its role complements actuator compensation by addressing coordination between computational and control rates.

Assessment must likewise distinguish several aspects of performance. Silva et al. [1] provided a virtual RTHS benchmark with one interface degree of freedom, implementation constraints and separate criteria for actuator tracking and global structural response. Because its experimental substructure and transfer system are represented by models, this benchmark supplies controlled comparisons rather than physical multi-actuator validation. Gálmez and Fermandois [5] developed an energy-based stability warning indicator and evaluated it in numerical benchmark studies. Their results distinguish large response errors in a stable simulation from an unstable response. Together, these studies motivate comparison of the quantities controlled, the performance measures used and the physical or virtual evidence supporting each reported capability.

These functions have also been considered within integrated architectures. Maghareh et al. [6] presented REFORM-I, linking multi-rate coordination, transfer-system control, estimation and model updating, run-time indicators and decision making. Its demonstration used virtual RTHS studies, including imposed changes in specimen-model stiffness. Integration is therefore already an established research direction. A complementary review can relate such architectures to the mechanical configurations, coordinate transformations and interface conditions encountered across multi-actuator structural testing, extended-time HS and RTHS. This perspective connects a method's role within the hybrid loop to the experimental conditions under which its capabilities have been demonstrated.

This review synthesizes the conceptual and technical development of multi-actuator structural testing, multi-axial HS and multi-axial RTHS. It establishes their shared substructuring framework and the differences introduced by real-time execution, then examines loading devices, experimental facilities, kinematic transformations and control approaches. The literature is organized to relate mechanical configuration and prescribed interface conditions to the methods used to enforce and assess them. Comparison of these developments provides the basis for identifying remaining challenges and research directions in multi-actuator hybrid experimentation, and for guiding the selection and development of future testing configurations.

## Bibliography

1. Silva, C. E., Gomez, D., Maghareh, A., Dyke, S. J., and Spencer, B. F., Jr. *Benchmark control problem for real-time hybrid simulation*. Author preprint, 6 February 2019, Updated_V23 from the official companion-code archive. Journal identifier: [10.1016/j.ymssp.2019.106381](https://doi.org/10.1016/j.ymssp.2019.106381). The preprint, rather than the journal version, is the version read.
2. Marley, K. P., Hart, C. R., and Kuchma, D. A. (2010). *Testing of RC walls using advanced load-control and instrumentation methods*. Proceedings of the 9th U.S. National and 10th Canadian Conference on Earthquake Engineering, Toronto, 25–29 July, Paper 977. [Official conference original](https://www.caee.ca/10CCEEpdf/2010EQConf-000977.pdf). No DOI was verified.
3. Fermandois Cornejo, G. A. (2018). *Development and implementation of a multi-axial real-time hybrid simulation framework*. PhD dissertation, University of Illinois at Urbana-Champaign. [Public MECHS copy](https://mechs.designsafe-ci.org/media/filer_public/74/26/74260133-ea7a-4d6d-8823-b677965e9cde/fermandoiscornejo-dissertation-2018.pdf). The indexed local dissertation was read. No dissertation DOI was verified.
4. Maghareh, A., Waldbjørn, J. P., Dyke, S. J., Prakash, A., and Ozdagli, A. I. (2016). Adaptive multi-rate interface: development and experimental verification for real-time hybrid simulation. *Earthquake Engineering & Structural Dynamics*, 45, 1411–1425. First online 11 February 2016. [10.1002/eqe.2713](https://doi.org/10.1002/eqe.2713). The original article at PDF pp. 142–156 of Waldbjørn's 2016 dissertation carrier was read, not the carrier's secondary account.
5. Gálmez, C., and Fermandois, G. (2020). Online stability analysis for real-time hybrid simulation testing. *Frontiers in Built Environment*, 6, 134. Published 25 August 2020. [10.3389/fbuil.2020.00134](https://doi.org/10.3389/fbuil.2020.00134). Publisher version of record.
6. Maghareh, A., Fu, Y., Montoya, H., Condori, J., Wang, Z., Dyke, S. J., and Montoya, A. (2020). A reflective framework for performance management (REFORM) of real-time hybrid simulation. *Frontiers in Built Environment*, 6, 568742. Published 25 September 2020. [10.3389/fbuil.2020.568742](https://doi.org/10.3389/fbuil.2020.568742). Publisher version of record.

---

## Source and revision audit

The prose above reconstructs a synthesis review from the supplied scope facts. It does not describe a new control algorithm or a new experimental campaign. All six cited versions predate the strict discovery cutoff of 30 December 2022. Publication/version dates come from the originals' own title pages or front matter, rather than DOI digits or indexing dates. The dissertation establishes a 2018 version but does not supply an exact publication day in the inspected front matter.

### Compact actual-original-section ledger

PDF pages below are one-based. Printed dissertation/article pages are supplied where useful. Excerpts are deliberately short and are evidence locators, not manuscript quotations.

| Ref. | Original sections actually inspected and principal support | Very short original excerpt |
|---|---|---|
| 1 | Preprint title/abstract and Introduction, PDF pp. 1–4. Sections 2.4 and 3.1–3.5, PDF pp. 8–17, establish partitioning, the one-DOF interface, virtual implementation, constraints and separate tracking/global-response criteria. Supports the HS/RTHS distinction and bounded benchmark comparison. | “1-DOF at the interface between substructures” (p. 12) |
| 2 | Conference original title/abstract and Introduction, PDF pp. 1–2. “Loading and Boundary Condition Boxes” and “LBCB Control Software,” PDF pp. 2–4, establish coordinated motion and mixed force/displacement control. “NEESR-SG Planar Wall Testing” opening and “Future Work”/“Conclusions” portions were inspected. Cite the completed planar tests, not the planned coupled-wall experiment. | “displacement control in some DOFs and load control” (p. 3) |
| 3 | Title/abstract and opening motivation. Chapter 3, printed pp. 69–78, and Chapter 4 opening, p. 79. Chapter 6, pp. 143–147, establishes Cartesian feedforward-feedback architecture. Chapter 7, pp. 167–174 and 180–182, establishes physical test design and coordinate/response distinctions. Chapter 7 summary, p. 204, and Chapter 8, pp. 205–210, delimit validation and author-identified extensions. | “all Cartesian degrees-of-freedom are controlled simultaneously” (p. 168) |
| 4 | Embedded original article front matter/Introduction, printed pp. 1411–1413. Section 2.2, pp. 1415–1416, establishes compensation and rate transitioning. Section 3.2, pp. 1420–1423, establishes physical MR-damper experiments and numerical-model comparison. | “physical substructure is a scaled MR-damper” (p. 1422) |
| 5 | Original title/abstract/Introduction, PDF pp. 1–2. Sections 2.1–2.3 and 3.1–3.2, pp. 3–6, establish energy formulation and virtual implementation. Section 4.1, p. 6, and later adaptive-gain result text, p. 12, support the distinction between large errors and instability. | “the error is considerable ... but the system is still stable” (p. 6, ellipsis inserted) |
| 6 | Original front matter/Introduction and “Framework Description,” PDF pp. 1–2. Building-block descriptions, pp. 3–6, and “Virtual RTHS Studies and Results,” pp. 8–10, establish existing integration and numerical demonstration. Do not transfer physical validation of cited component studies to the complete architecture. | “numerical validation of the building blocks” (p. 8) |

### Three masked-sentence repairs

**Opening replacement:** “Structural experiments require loading methods that reproduce the boundary conditions and time scales relevant to the response being investigated.”

**Relation added:** Establishes the common purpose behind the following list of test methods. It prepares the distinction between an imposed loading history, base excitation and numerical–physical interaction.

The supplied neighboring sentence bundles several terms as aliases and carries reference numbers belonging to an unavailable bibliography. A corrected surrounding passage using the unified references is:

> Structural experiments require loading methods that reproduce the boundary conditions and time scales relevant to the response being investigated. Quasi-static tests impose slowly varying loading histories, shake-table tests apply base motion, and hybrid simulation couples experimental response to a numerical structural model. Marley et al. [2] illustrate prescribed cyclic component testing with coordinated loading devices, while Silva et al. [1] describe numerical–physical coupling and distinguish extended-time HS from RTHS.

**Middle replacement:** “The relevance of rate dependence therefore determines whether extending the experimental loading time preserves the response of interest.”

**Relation added:** Connects the preceding possible rate effect to the choice of time scale before the following qualification. It does not turn one possible material effect into a universal need for RTHS.

The supplied claims about strain-rate-induced capacity and “many studies” reporting negligible effects are not verified by the six originals read. The inherited references 14–16 cannot be identified from the allowed material. A supported replacement for the surrounding passage is:

> Silva et al. [1] distinguish extended-time hybrid simulation for cases in which rate dependence is not significant from RTHS when it materially affects the experimental response. The relevance of rate dependence therefore determines whether extending the experimental loading time preserves the response of interest. That choice must be established for the component and loading conditions under investigation.

**Closing replacement:** “Within these two categories, the developments are considered in relation to their loading arrangements, coordinate transformations and control requirements.”

**Relation added:** Explains the organizing relationship between the two preceding review sections and prepares the transition to the challenges and research directions that follow. Sections 4–6 are mentioned only as supplied in the repair packet. No additional section map is invented.

### Repaired weak paragraph

Existing research already demonstrates coordinated multi-actuator loading and multi-axial hybrid control. Marley et al. [2] described physical wall testing with mixed force/displacement loading, and Fermandois [3] developed and physically evaluated a Cartesian multi-axial RTHS framework. These contributions address different parts of the relationship between loading equipment, interface conditions and hybrid coupling. The present review brings those relationships together across multi-actuator structural testing, multi-axial HS and multi-axial RTHS, organizing loading devices, kinematics and control developments to identify remaining challenges and research directions.

**Corrections:** The assertion that all prior studies used one actuator is contradicted by the inspected originals. The claim that no framework treated multiple DOFs is contradicted by the dissertation. No supplied study fact supports a first universally stable controller or full-scale physical validation by this review. The stated elimination of all challenges contradicts the supplied review scope and concluding-body excerpt. The corrected paragraph presents a synthesis contribution and cites prior achievements without claiming field-wide priority.

### Material revisions from the immutable initial draft

- Made the distinction between loading equipment and online hybrid coupling the transition into the kinematics/control discussion.
- Replaced the abstract characterization of the dissertation's results with the concrete distinction among controlled coordinates, nonzero targets and exercised boundary conditions. Preserved zero-prescribed coordinate regulation.
- Tightened the AMRI comparison around execution-rate coordination and preserved its physical MR-damper scope.
- Kept the virtual benchmark, numerical warning-indicator evaluation and virtual REFORM-I demonstration separate from physical multi-actuator tests.
- Removed a repeated contribution formulation from the ending and made comparison the basis of the review's research agenda.

### Unresolved evidence and facts

- **Historical comparison remains evidence-incomplete.** Exact discovery identified Nakata, Spencer and Elnashai's 2007 *Multi-dimensional Mixed-mode Hybrid Simulation Control and Applications* and Phillips and Spencer's 2013 *Model-Based Multiactuator Control for Real-Time Hybrid Simulation*, DOI 10.1061/(ASCE)EM.1943-7889.0000493. Their original bodies were not obtained. Undermind metadata and download-link checks did not provide PDFs, and publisher/repository access did not yield usable originals. No detailed capabilities or limitations are attributed to them in the introduction. Their bodies are needed before claiming comprehensive historical coverage or a closest-method comparison involving those works.
- The inspected dissertation supplies a central original multi-axial framework comparison. The review rationale is consequently bounded to synthesis and organization. No claim that this is the first review, the first framework or an exhaustive account is made. Earlier review literature was not independently assessed.
- Scite discovery and editorial rechecks remained unavailable under the supplied monthly quota notice. No editorial-status clearance is claimed for any source. Undermind metadata access succeeded after the reported reset, but the unavailable PDFs were not treated as verified evidence.
- The target's acceptance stage, systematic search protocol, inclusion rules and exhaustive facility inventory were not supplied. None was invented. The review's contribution is supported by the allowed brief and post-introduction body excerpts, rather than by reading the target original.
- The material-specific claims surrounding the middle mask need original material/strain-rate evidence and identification of the inherited references before reuse. The corrected surrounding passage omits those unsupported particulars.
