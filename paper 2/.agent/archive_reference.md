# Reference evidence archive

Evidence records for manuscript citations. Writing instructions are maintained in [writing_guide.md](../md/writing_guide.md).

## Maghareh2020 — manuscript reference [2]

**Source:** A. Maghareh, Y. Fu, H. Montoya, J. Condori, Z. Wang, S. J. Dyke, and A. Montoya (2020), “A reflective framework for performance management (REFORM) of real-time hybrid simulation.” Frontiers in Built Environment 6, 568742. [DOI](https://doi.org/10.3389/fbuil.2020.568742) · [Full PDF](https://par.nsf.gov/servlets/purl/10217004)

**Verified:** 2026-10-01. Read the abstract, introduction (p. 2) and the section “State Estimation, Model Updating, and Uncertainty Quantification” (p. 4) from the PDF text.

**Exact quotation — p. 4, “State Estimation, Model Updating, and Uncertainty Quantification”:**

> a part of the physical substructure may experience a failure, drastically changing its dynamics. Such a change will impact the safety and integrity of the experiment.

**Supporting excerpt — p. 2, introduction:**

> the need for aggressive control to maintain stability and safety

**Citation role:** Section 2.1. Supports that a failure in the physical substructure drastically changes its dynamics and affects the safety and integrity of the experiment. This motivates monitoring stability as the specimen degrades.

**Use and limits:** The paper is a framework paper. It does not quantify equipment damage or test termination, so the manuscript sentences on equipment damage and early termination are not attributed to it. It does not analyze the outer controller loop or the NCF margin.

**Origin check:** Not needed. The claim is cited as the authors' statement, not as a first finding.

## Welch1967 — manuscript reference [7]

**Source:** P. D. Welch (1967), “The use of fast Fourier transform for the estimation of power spectra: A method based on time averaging over short, modified periodograms.” IEEE Transactions on Audio and Electroacoustics 15(2), 70–73. [DOI](https://doi.org/10.1109/TAU.1967.1161901) · [Full PDF](https://ocean.phys.msu.ru/courses/geoseries/1967%20Welch%2C%20The%20Use%20of%20Fast%20Fourier%20Transform%20for%20the%20Estimation%20of%20Power%20Spectra_%20A%20Method%20Based%20on%20Time%20Averaging%20Over%20Short%2C%20Modified%20Periodograms.pdf)

**Verified:** 2026-09-24. Read the abstract, introduction, method, variance discussion, FFT application, and cross-spectrum extension. Abstract quotation checked against the rendered PDF.

**Exact quotation — p. 70, abstract:**

> The method involves sectioning the record and averaging modified periodograms of the sections.

**Citation role:** Supports the windowed segment construction for power and cross spectra. Welch forms a modified periodogram from each windowed segment on p. 70 and extends the construction to cross spectra on p. 73. His equal averaging differs from our recursive update, which uses Roberts's recurrence. Welch's variance factors do not establish the performance of that update.

**Result verification — 2026-09-24:** Rechecked the variance derivation and rendered pages 71–72. For his stationary Gaussian model with a locally flat spectrum and the stated spectral-window assumptions, Welch relates estimator variance to segment count and correlation between periodograms. His nonoverlapping limit gives 1/K of the variance of a single segment's periodogram. For fixed record and segment lengths, 50% overlap with his specified window W1 gives 11/18 of the variance obtained without overlap.

**Exact excerpt — p. 72, “The Variances of the Estimates”:**

> an overall reduction in variance for fixed record length

**Use and limits:** The variance analysis supplies a reason for averaging. These quantitative results concern Welch's assumptions, windows, and equal averaging. They do not establish the performance of our Hann-windowed, exponentially weighted estimator during specimen degradation.

**Origin check:** This is a primary method paper. It cites earlier work by Welch (1961) and related complex-demodulation work. Those earlier papers have not been examined here, so no claim of earliest invention is supported.

## Roberts1959 — manuscript reference [4]

**Source:** S. W. Roberts (1959), “Control chart tests based on geometric moving averages.” Technometrics 1(3), 239–250. [DOI](https://doi.org/10.1080/00401706.1959.10489860) · [Full PDF](https://www.stat.cmu.edu/technometrics/59-69/VOL-01-03/v0103239.pdf)

**Verified:** 2026-09-24. Read the abstract, introduction, recurrence in Section 2, test comparisons, conclusion, and reference list. Quotation and recurrence checked against rendered pages 239–240.

**Exact quotation — p. 239, abstract:**

> A graphical procedure for generating geometric moving averages is described in which the most recent observation is assigned a weight r.

**Citation role:** Section 2, p. 240, Eq. (1) gives the geometric moving-average recurrence. Applying that recurrence to spectra is our adaptation. Roberts initializes at a nominal process mean, not our first complete window. His control-chart comparisons do not validate our spectral estimator's efficiency.

**Application check — 2026-09-25:** Rechecked the original recurrence and its expansion on p. 240, and compared them with `main/control_and_HS/OSI/sol_osi.m`, lines 188–196. At each update, the previous spectral average is multiplied by (1 - eta_s) and eta_s times the new spectrum is added. Thus, the contribution of earlier data decays at each subsequent update. With first-window initialization, that initial spectrum can still outweigh the newest spectrum during startup. For example, eta_s = 0.39 gives weights 0.61 and 0.39 at the second complete window. Decaying past contributions is the property used here. Roberts's control-chart detection results do not establish tracking or variance performance for this spectral adaptation.

**Origin check:** The introduction credits a graphical suggestion to J. W. Tukey and cites Roberts's 1958 zone-test paper. This supports citing Roberts's published recurrence, not claiming sole or earliest invention.

## WuWang2020 — power-based discrimination of operating regime (manuscript key `wu`)

**Source:** H. Wu, X. Wang (2020), “A mode-adaptive power-angle control method for transient stability enhancement of virtual synchronous generators.” IEEE Journal of Emerging and Selected Topics in Power Electronics 8(2), 1034–1049. [DOI](https://doi.org/10.1109/JESTPE.2020.2976791). The metadata was checked against Crossref.

**Verified:** Abstract only (2026-09-26). The open accepted manuscript at vbn.aau.dk sits behind a browser challenge.

**Exact quotation — abstract:**

> In this approach, the positive-feedback mode of the power-angle control of the VSG is detected and adaptively switched to the negative-feedback mode after large disturbances.

**Citation role:** Section 3.3 says the output-power branch “is inspired by” this work. The author supplied the specific claim, that they “used active-power deviation and its rate of change to discriminate changes in the transient operating regime”, and asked for it to be used without further checking (2026-09-26). That detail has not been verified against the body of the paper.

## BlackmanTukey1958 — Hann window (manuscript key `blackman`)

**Source:** R. B. Blackman, J. W. Tukey (1958), “The measurement of power spectra from the point of view of communications engineering — Part I.” The Bell System Technical Journal 37(1), 185–282. [DOI](https://doi.org/10.1002/j.1538-7305.1958.tb03874.x) · [Internet Archive](https://archive.org/details/bstj37-1-185)

**Verified:** 2026-09-26. Searched the full OCR text. Rendered p. 200 and checked the quotation against the page image. Also read the glossary entry and the discrete-smoothing form in Section B.

**Exact quotation — p. 200, Section 5 “Two particular window pairs”:**

> A simple and convenient compromise is represented by the lag window (whose use is called “hanning”)

The preceding sentences explain the compromise between concentrating the main lobe near f = 0 and keeping the side lobes low. The window is D₂(τ) = ½(1 + cos πτ/T_m) for |τ| < T_m.

**Glossary (OCR, not image-checked):** “Hanning — The operation of smoothing with weights 0.25, 0.50 and 0.25. (After Julius von Hann.)”

**Citation role:** Supports the raised-cosine shape and the name. Blackman and Tukey apply it as a *lag* window on the autocorrelation, or equivalently as 0.25/0.5/0.25 smoothing of the raw spectrum. Applying it as a data window to the samples before the DFT is our adaptation. Suitable verb: “presented … as a simple and convenient compromise”. Do not write “introduced”, because the text does not claim priority. Hamming appears as the alternative. The manuscript uses “presented by” (author decision, 2026-09-26).

**Origin check:** Not the origin. The phrase “whose use is called ‘hanning’” implies prior use. The weights are named after Julius von Hann (meteorology). The paper builds on Tukey (1949), “The Sampling Theory of Power Spectrum Estimates” (Woods Hole symposium, ONR NAVEXOS-P-735), Press and Tukey (1956), and an unpublished Hamming–Tukey memorandum, “Measuring Noise Color” (refs. 4 and 26, p. 193 and the reference list). None of these were read.

## DiMatteo2021 — running median over neighbouring frequencies (manuscript key `dimatteo`)

**Source:** S. Di Matteo, N. M. Viall, L. Kepko (2021), “Power spectral density background estimate and signal detection via the multitaper method.” Journal of Geophysical Research: Space Physics 126(2), e2020JA028748. [DOI](https://doi.org/10.1029/2020JA028748). Open access (CC BY), but Wiley, ESSOAr and NTRS refused scripted downloads on 2026-09-26.

**Verified:** NOT against the PDF. The author supplied the following summary of §4.1 on 2026-09-26:

> Strong signal peaks can bias a fitted PSD background upward; smoothing is proposed to reduce that influence. The next paragraphs define the Mann–Lees running median over 2w+1 frequency points, describe shorter windows at the frequency limits, and warn that the median can distort a steep spectrum. They say window width must be chosen carefully so smoothing does not erase the shape being estimated.

**Citation role:** Supports the running median over neighbouring frequencies used in Equation (17), with w = 1 (three points). The manuscript says “as proposed by” (chosen by the author 2026-10-19). The summary supports proposing smoothing, not a specific window width. §4.1 credits the running median itself to Mann and Lees (1996).

**Origin check:** §4.1 credits the running median to Mann and Lees (1996), “Robust estimation of background noise and signal detection in climatic time series,” Climatic Change 33, 409–445. Not read. The author chose not to cite it (2026-09-26).

**Closed:** the author decided on 2026-10-19 that no PDF check is needed. The summary above is the accepted record.

## Tukey1971 — running medians (manuscript key `tukey`, removed from the manuscript 2026-09-26)

**Source:** J. W. Tukey (1971), *Exploratory Data Analysis*, Limited Preliminary Edition, Vol. III, Chapter 29y “Less simple examples.” Reading, MA: Addison-Wesley. [Internet Archive item](https://archive.org/details/tukey-eda-preliminary) · [Chapter PDF](https://archive.org/download/tukey-eda-preliminary/Limited_Preliminary_Edition/Volume_III/29y_Less_Simple_Examples.pdf). The published 1977 edition (Chapter 7, “Smoothing sequences”) is access-restricted on the Internet Archive and has NOT been read.

**Verified:** 2026-09-26. Searched the OCR text of all 54 preliminary-edition chapters and handouts for running medians. Rendered PDF page 29y-47 and checked the quotation against the page image.

**Exact quotation — p. 29y-47, Section 29yH “How far have we come?”:**

> The process of fitting smooth curves alternates between smoothing by running medians and eye fitting smooth curves to points. The particular running median smoothing recommended is to first take medians of 5 and then to take medians of 3 of these (medians of 5) where this makes a difference.

**Supporting excerpt, OCR only and not checked against the image — Exhibit 9 discussion (about p. 29y-20):** “medians are found for each batch of three consecutive results of the 1st step”.

**Citation role:** Supports smoothing an ordered sequence by running medians, including medians of three consecutive values. Tukey recommends medians of 5 followed by medians of 3. He does not recommend medians of 3 alone. He applies them to curve fitting, not to spectral margin curves. Our use of medians of 3 over neighbouring frequency bins (`sol_osi.m` line 211, `movmedian(..., 3)` along frequency) is an adaptation.

**Origin check:** This text neither claims nor disproves that Tukey originated running medians. Do not write “proposed by Tukey” without a further origin check (for example Tukey 1974, “Nonlinear (nonsuperposable) methods for smoothing data”).

## Published examples of citation use

The following records support the five examples in writing_guide.md. Each relevant PDF page was rendered and visually checked on 2026-09-25. The claims verified here concern what the citing article says and how it uses the citation. The cited predecessors have not been independently verified for these examples. Their scientific claims are not evidence for Paper 2. Short complementary quotations below and the excerpts in write.md together stay within 25 quoted words per source.

### Shrestha2013

**Source:** B. Shrestha, H. Hao, and K. Bi (2013), “Pounding and Unseating Damage Mitigation on Bridge Structures subjected to Spatially Varying Ground Motions using Restrainers and Rubber Bumpers.” Australian Earthquake Engineering Society 2013 Conference, Tasmania, November 15–17. [Original PDF](https://www.aees.org.au/wp-content/uploads/2015/06/3-Shrestha-Bipin-Pounding.pdf). No DOI verified.

**Sections checked:** Abstract, introduction, Section 3, conclusion, and relevant references. Excerpt: PDF p. 6, unnumbered.

**Exact supporting excerpt — Section 3, PDF p. 6:**

> the latter method is thus computationally more efficient

**Connection:** The paragraph compares iteration requirements, attributes the favorable result to Bi and Hao (2012), and adopts their method for New Zealand design-spectrum-compatible inputs. This illustrates a result supporting a choice.

### Galmez2020

**Source:** Cristóbal Gálmez and Gastón Fermandois (2020), “Online Stability Analysis for Real-Time Hybrid Simulation Testing.” Frontiers in Built Environment 6:134. [DOI](https://doi.org/10.3389/fbuil.2020.00134) · [Original PDF](https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2020.00134/pdf).

**Sections checked:** Abstract, introduction, Section 3.2 Critical Delay Estimation, and adjacent Section 4.1. Excerpt location: printed p. 6.

**Exact supporting excerpt — Section 3.2, p. 6:**

> This critical delay serves as a reference

**Connection:** Gao and You's method supplies equivalent system properties and an eigenvalue-based critical delay. The paper obtains 8.5 ms for its model and uses it to interpret constant-delay simulations. The value belongs to that model, not to Paper 2.

### Ou2020

**Source:** Ge Ou, Ge Yang, Shirley Dyke, and Bin Wu (2020), “Investigation of Hybrid Simulation With Model Updating Compared to an Experimental Shake Table Test.” Frontiers in Built Environment 6:103. [DOI](https://doi.org/10.3389/fbuil.2020.00103) · [Original PDF](https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2020.00103/pdf).

**Sections checked:** Section 3.1 and the preceding case description, printed p. 4, including model equations.

**Exact supporting excerpt — Section 3.1, p. 4:**

> pinching and degradation

**Connection:** The case description attributes the nonlinear model to Baber and Wen (1981) and Baber and Noori (1985). The next paragraph identifies the physical effects it represents and connects them to Equations (7)–(16). This demonstrates model attribution linked to a modeling need, without transferring those capabilities to a different specimen model.

### Nugroho2021

**Source:** B. Nugroho, J. P. Monty, I. K. A. P. Utama, B. Ganapathisubramani, and N. Hutchins (2021), “Non-k-type behaviour of roughness when in-plane wavelength approaches the boundary layer thickness.” Journal of Fluid Mechanics 911, A1. [DOI](https://doi.org/10.1017/jfm.2020.875) · [Accepted manuscript PDF](https://eprints.soton.ac.uk/444123/1/nugroho_et_al_2020.pdf).

**Sections checked:** Section 2.6 Estimating skin friction, accepted-manuscript p. 8, checked in the downloaded PDF.

**Exact supporting excerpt — Section 2.6, p. 8:**

> outer layer similarity

**Connection:** Rough-wall measurements make the modified Clauser estimate uncertain, so the authors choose Monty et al.'s friction-velocity method with its outer-layer assumption. Their main conclusions remain unchanged with the alternative estimate. The preference is specific to this experiment.

### Rees2011

**Source:** D. Andrew S. Rees (2011), “The Effect of Local Thermal Nonequilibrium on the Stability of Convection in a Vertical Porous Channel.” Transport in Porous Media 87(2), 459–464. [DOI](https://doi.org/10.1007/s11242-010-9694-5) · [Author-hosted publisher PDF](https://people.bath.ac.uk/ensdasr/PAPERS/TOAPPEAR/ReesChannel-personal.pdf).

**Sections checked:** Abstract and Introduction, printed pp. 459–461. Main excerpt: p. 460, PDF page 4 because the file includes two cover pages.

**Exact supporting excerpt — Introduction, p. 460:**

> energy analysis of the linearised disturbance equations

**Connection:** Rees attributes an energy analysis and a linear-stability result to Gill (1969), then uses it to investigate separate solid and fluid temperatures. This connects a borrowed analysis to a new question.

### Dyke1995

**Source:** S. J. Dyke, B. F. Spencer, P. Quast, and M. K. Sain (1995), “Role of Control-Structure Interaction in Protective System Design.” Journal of Engineering Mechanics 121(2), 322–338. [DOI](https://doi.org/10.1061/(ASCE)0733-9399(1995)121:2(322)) · [Illinois Experts abstract](https://experts.illinois.edu/en/publications/role-of-control-structure-interaction-in-protective-system-design/).

**Verified 2026-10-18. Sections checked:** Abstract only; the full text is paywalled.

**Exact supporting excerpt — Abstract:**

> a natural velocity feedback link is shown to exist which tightly couples the dynamics of the hydraulic actuator

**Connection:** Paper 2, Section 3.1: “The control–structure interaction discussed by Dyke et al. [n] is also accounted for in the transfer-system dynamics.” The source establishes that actuator and structure dynamics are coupled, so the identified plant includes this interaction. Paper 1 cites it for the same finding.

### Vinnicombe1993

**Source:** G. Vinnicombe (1993), “Frequency Domain Uncertainty and the Graph Topology.” IEEE Transactions on Automatic Control 38(9), 1371–1383. [DOI](https://doi.org/10.1109/9.237648).

**Verified 2026-10-18, secondary only:** two research agents read a transcription. Section I, p. 1371, Eq. (1) defines the generalized stability margin b_{P,C}; p. 1372 gives its chordal (Riemann sphere) interpretation. Codrons (2005), Section 2.2.2, p. 10, Eq. (2.12) states b = min κ(G, −1/K) and attributes it to this paper. The original PDF was not opened.

**Connection:** Paper 2, Section 2.3: the chordal distance χ(ω) is Vinnicombe's margin with P = L and C = 1, and its minimum is the NCF margin. No claim that Vinnicombe was first is made.

### Neumann1941

**Source:** F. Neumann (1941), “The analysis of the El Centro record of the Imperial Valley earthquake of May 18, 1940.” Transactions, American Geophysical Union 22(2), 400. [DOI](https://doi.org/10.1029/TR022i002p00400-1) · [Publisher abstract](https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/TR022i002p00400-1).

**Verified 2026-11-02, abstract only:** a GPT-6.1 Sol research agent read the publisher's abstract, author information, publication details and recommended citation. The full article PDF was not accessed.

**Quotation (Abstract, p. 400):** “strong-motion accelerograph record obtained by the United States Coast and Geodetic Survey at El Centro, California”

**Connection:** Paper 2, Section 4.2: identifies the 1940 El Centro record that excites the numerical substructure, with the attribution “record analyzed by Neumann”. The project copy (`main/input_signals/earthquakes.mat`, `el_centro`, 0.02 s, 41.2 s with 5 s of leading zeros, peak 3.135 m/s²) matches the widely distributed north–south series ([Vibrationdata](https://vibrationdata.com/elcentro.htm), “Time History Data File for North-South Component”) in 1,559 of 1,560 samples after a fitted cubic baseline correction. The sample at 20.94 s has the opposite sign.

**Limits:** does not document the provenance or processing of the project's digital series. Do not attribute this exact series to Neumann or claim a confirmed database download. No claim that Neumann was first is made.


## Paper 2 front matter, version 178, verified 2026-11-03

This index records the sources used for the new Abstract and Section 1. Earlier reference numbers in this archive are historical. Current numbers follow the unified manuscript bibliography. Actual original passages were checked by the researcher, writer and contextual reviewer at the locations stated. Quotes normalize line breaks. Full claim mapping is in [draft_ledger.md](paper2_front_matter/draft_ledger.md), with [literature access and notice checks](paper2_front_matter/literature_evidence.md). No source is certified notice-free.

### Front-matter source 1: `silva`

**Source:** Silva, C. E., Gomez, D., Maghareh, A., Dyke, S. J., and Spencer, B. F., Jr. (2020), “Benchmark control problem for real-time hybrid simulation,” *Mechanical Systems and Signal Processing*, 135, 106381. DOI: 10.1016/j.ymssp.2019.106381

**Original:** [original.pdf](../ref_papers/P08/original.pdf). Author preprint dated 2019-02-06, Updated_V23. Introduction and Section 3.5, PDF p. 17. Bibliography identifies related 2020 journal work.

**Evidence anchor:** “the responses of the reference model would typically not be available for an RTHS”.

**Supported use and limit:** Displacement-controlled interface, separate tracking/global criteria and the unavailable complete-structure response.

### Front-matter source 2: `condori`

**Source:** Condori Uribe, J. W., Salmeron, M., Patino, E., Montoya, H., Dyke, S. J., Silva, C. E., Maghareh, A., Najarian, M., and Montoya, A. (2023), “Experimental benchmark control problem for multi-axial real-time hybrid simulation,” *Frontiers in Built Environment*, 9, 1270996. DOI: 10.3389/fbuil.2023.1270996

**Original:** [original.pdf](../ref_papers/P02/original.pdf). Publisher version. Abstract p. 1, criteria pp. 14–16 and physical example Section 5, pp. 20–25.

**Evidence anchor:** “techniques for tracking both translation and rotation degrees of freedom”.

**Supported use and limit:** Physical multi-axial benchmark, identified uncertainty and separated evaluation criteria.

### Front-matter source 3: `galmez`

**Source:** Gálmez, C., and Fermandois, G. (2020), “Online stability analysis for real-time hybrid simulation testing,” *Frontiers in Built Environment*, 6, 134. DOI: 10.3389/fbuil.2020.00134

**Original:** [original.pdf](../ref_papers/P07/original.pdf). Publisher version. Sections 2.2–2.3, pp. 3–4 and conclusion p. 13.

**Evidence anchor:** “does not require a model of the experimental substructure or the transfer system”.

**Supported use and limit:** Feedback-work versus numerical-dissipation warning. Linear virtual evidence, not a head-to-head comparison with this study.

### Front-matter source 4: `maghareh`

**Source:** Maghareh, A., Fu, Y., Montoya, H., Condori, J., Wang, Z., Dyke, S. J., and Montoya, A. (2020), “A reflective framework for performance management (REFORM) of real-time hybrid simulation,” *Frontiers in Built Environment*, 6, 568742. DOI: 10.3389/fbuil.2020.568742

**Original:** [original.pdf](../ref_papers/P03/original.pdf). Publisher version. Framework pp. 4–7 and virtual Studies 2–3, pp. 8–12.

**Evidence anchor:** “updated parameters and associated uncertainties of the physical substructure”.

**Supported use and limit:** Particle filtering, run-time indicators, threshold-based protective decoupling and virtual stiffness-loss cases. Extends the existing archive entry.

### Front-matter source 5: `aguila`

**Source:** Aguila, A. J., Li, H., Palacio-Betancur, A., Ahmed, K. A., Kovalenko, I., and Gutierrez Soto, M. (2024), “Conditional adaptive time series compensation and control design for multi-axial real-time hybrid simulation,” *Frontiers in Built Environment*, 10, 1384235. DOI: 10.3389/fbuil.2024.1384235

**Original:** [original.pdf](../ref_papers/P05/original.pdf). Publisher version. Sections 2.3–2.4, pp. 6–9, especially p. 8.

**Evidence anchor:** “Conditional adaptation to improve tracking for high noise-to-signal ratio”.

**Supported use and limit:** Conditional compensation of delay/amplitude errors under small response relative to noise, not a stability-margin claim.

### Front-matter source 6: `calayir`

**Source:** Calayir, M., Tao, J., and Mercan, O. (2025), “Application of adaptive discrete feedforward controller in multi-axial real-time hybrid simulation,” *Actuators*, 14(11), 525. DOI: 10.3390/act14110525

**Original:** [publisher_scope_and_version_checks.txt](paper2_front_matter/research/new_sources/publisher_scope_and_version_checks.txt). Original publisher body, Sections 2.4.2 and 3, saved lines 163–199. Complete PDF not acquired.

**Evidence anchor:** “This update is performed through the least squares estimation”.

**Supported use and limit:** Online feedforward updating and virtual uncertain-plant evaluation. Whole-paper reading and a formal stability proof are not claimed.

### Front-matter source 7: `peiris`

**Source:** Peiris, L. D. H., Bartl, A., du Bois, J. L., and Plummer, A. R. (2020), “Passivity control with adaptive feed-forward filtering for real-time hybrid tests,” *IFAC Journal of Systems and Control*, 12, 100081. DOI: 10.1016/j.ifacsc.2020.100081

**Original:** [Peiris2020.pdf](intro_lit_benchmark/runs/P07/A/sources/Peiris2020.pdf). Peer-reviewed author manuscript. Sections 2.2–2.3, printed pp. 7–8, experiments pp. 16–17.

**Evidence anchor:** “It acts on the numerical substructure”.

**Supported use and limit:** Variable numerical damping with adaptive feedforward, tested with physical stiffening and a numerical-stiffness step.

### Front-matter source 8: `chen`

**Source:** Chen, Y., Meng, X., Gan, T., Xu, W., Peng, C., Guo, T., and Chen, C. (2026), “Particle swarm-optimized robust H∞ control with frequency domain evaluation for real-time hybrid simulation,” *Structural Control and Health Monitoring*, 2026, 8053214. DOI: 10.1155/stc/8053214

**Original:** [complete_publisher_pdf_text.txt](paper2_front_matter/research/new_sources/Chen2026/complete_publisher_pdf_text.txt). Complete paginated publisher-PDF text. Printed p. 5, lines 385–391 and physical Sections 4–5, pp. 7–15. Binary PDF unavailable.

**Evidence anchor:** “the PSO procedure in this study is performed offline”.

**Supported use and limit:** Offline optimized fixed robust controller, physical single/dual-actuator nonlinear damper tests. No claim of online NCF adaptation.

### Front-matter source 9: `gomaa`

**Source:** Gomaa, M., Patino, E. D., Villamizar, J. N., Condori Uribe, J. W., and Dyke, S. J., “An online stability indicator for real-time hybrid simulation emphasizing physical substructure degradation,” submitted author manuscript, Rev1.

**Original:** [paper1_full_manuscript.docx](../ref_papers/P01_Gomaa_online_stability/paper1_full_manuscript.docx). Submitted author manuscript Rev1. Sections 2, 4–7, native Equation 37, Section 6.3 and conclusion. Publication year/status unestablished.

**Evidence anchor:** “the effective specimen stiffness is estimated using a moving least-squares fit”.

**Supported use and limit:** Degradation-related outer-loop gain amplification, separate-factor NCF, stiffness-updated plant and virtually evaluated switching. No transfer of its proof to present adaptation.


## Expanded introduction, version 179, verified 2026-11-03

The author authorized abstracts and trusted citing-paper accounts where full originals are unavailable. This record distinguishes those bases. All 22 introduction sources are covered by this supplement and the earlier version 178 records. Current numbering follows first appearance. The supplied EEI2009 original resolves its former access gap. See [monitoring audit](paper2_front_matter/expansion/monitoring_sources.md), [adaptive audit](paper2_front_matter/expansion/adaptive_sources.md), [EEI original reading](paper2_front_matter/expansion/EEI2009_original_read.md) and [context review](paper2_front_matter/expansion/context_review.md). The existing Dyke identity is reused without duplication.

### Expanded source wallace2005stability

**Source:** Wallace, M. I., Sieber, J., Neild, S. A., Wagg, D. J., and Krauskopf, B. (2005), “Stability analysis of real-time dynamic substructuring using delay differential equation models,” *Earthquake Engineering & Structural Dynamics*, 34(15), 1817–1832. DOI: 10.1002/eqe.513

**Evidence and location:** Primary author-manuscript body, Sections 2–3 and4–5, PDF pp. 3–4 and14–15. Correct DDE article. See monitoring_sources.md Section 2 and evidence/Wallace2005_DDE_author_repository.pdf.

**Short evidence anchor:** “techniques to determine the critical delay beyond which the substructured system is unstable.”.

### Expanded source maghareh2014switch

**Source:** Maghareh, A., Dyke, S. J., Prakash, A., and Rhoads, J. F. (2014), “Establishing a stability switch criterion for effective implementation of real-time hybrid simulation,” *Smart Structures and Systems*, 14(6), 1221–1245. DOI: 10.12989/sss.2014.14.6.1221

**Evidence and location:** Primary body, Sections 2–3,5.1 and conclusions, printed pp. 1224–1230,1238–1242. Delay stability boundary, not controller switching. See monitoring_sources.md Section 3 and local Maghareh2014.pdf.

**Short evidence anchor:** “serves as an experimental design guideline associated”.

### Expanded source maghareh2017psi

**Source:** Maghareh, A., Dyke, S., Rabieniaharatbar, S., and Prakash, A. (2017), “Predictive stability indicator: a novel approach to configuring a real-time hybrid simulation,” *Earthquake Engineering & Structural Dynamics*, 46(1), 95–116. DOI: 10.1002/eqe.2775

**Evidence and location:** Primary publisher Summary, linear MDOF extension. Body not read.2017 issue,2016 online. See monitoring_sources.md Section 4.

**Short evidence anchor:** “In this study, PSI is extended to any linear multi-degree-of-freedom (MDOF) system.”.

### Expanded source gao2019stability

**Source:** Gao, X. S., and You, S. (2019), “Dynamical stability analysis of MDOF real-time hybrid system,” *Mechanical Systems and Signal Processing*, 133, 106261. DOI: 10.1016/j.ymssp.2019.106261

**Evidence and location:** Primary publisher abstract/highlights. Negative damping and partition dependence, virtual evaluation. Body not read. See monitoring_sources.md Section 5.

**Short evidence anchor:** “The negative damping due to delay is quantified for any substructure partition.”.

### Expanded source guo2014fei

**Source:** Guo, T., Chen, C., Xu, W., and Sanchez, F. (2014), “A frequency response analysis approach for quantitative assessment of actuator tracking for real-time hybrid simulation,” *Smart Materials and Structures*, 23(4), 045042. DOI: 10.1088/0964-1726/23/4/045042

**Evidence and location:** Trusted citing original Gálmez/Fermandois2020 Introduction p.2, plus reproduced author abstract. Frequency-domain tracking assessment. Guo body not read. See monitoring_sources.md Section 6.

**Short evidence anchor:** “evaluate the tracking performance of an actuator in the frequency domain”.

### Expanded source ahmadizadeh2009eei

**Source:** Ahmadizadeh, M., and Mosqueda, G. (2009), “Online energy-based error indicator for the assessment of numerical and experimental errors in a hybrid simulation,” *Engineering Structures*, 31(9), 1987–1996. DOI: 10.1016/j.engstruct.2009.03.002

**Evidence and location:** Author-supplied complete publisher original, Sections 4.1–4.2 and6–8, pp. 1989–1995. Combined numerical/experimental error, nonlinear virtual cases and warnings in physical test records. Test-specific limits. Previous inaccessible-body reports are superseded. See EEI2009_original_read.md and writing/ref_papers/supporting/EEI2009/original.pdf.

**Short evidence anchor:** “Preliminary numerical simulations may be necessary to adjust these accuracy and stability limits for specific applications.”.

### Expanded source chae2013

**Source:** Chae, Y., Kazemibidokhti, K., and Ricles, J. M. (2013), “Adaptive time series compensator for delay compensation of servo-hydraulic actuator systems for real-time hybrid simulation,” *Earthquake Engineering & Structural Dynamics*, 42(11), 1697–1715. DOI: 10.1002/eqe.2294

**Evidence and location:** Primary Summary and trusted citing body, Ruiz/Song2024 Introduction p.2. Online regression-based transfer-function updating. Original body not read. See adaptive_sources.md Section 1.

**Short evidence anchor:** “The ATS compensator continuously updates the coefficients of the system transfer function during a real-time hybrid simulation”.

### Expanded source chen2015

**Source:** Chen, P.-C., Chang, C.-M., Spencer, B. F., Jr., and Tsai, K.-C. (2015), “Adaptive model-based tracking control for real-time hybrid simulation,” *Bulletin of Earthquake Engineering*, 13(6), 1633–1653. DOI: 10.1007/s10518-014-9681-2

**Evidence and location:** Primary author/publisher abstract. Online parameter estimation and physical MR-damper/numerical-building hybrid tests. Original body not read. No proof transferred. See adaptive_sources.md Section 2.

**Short evidence anchor:** “This adaptive strategy is used to estimate the system parameters for the feedforward controller online during a test.”.

### Expanded source palacio2019

**Source:** Palacio-Betancur, A., and Gutierrez Soto, M. (2019), “Adaptive tracking control for real-time hybrid simulation of structures subjected to seismic loading,” *Mechanical Systems and Signal Processing*, 134, 106345. DOI: 10.1016/j.ymssp.2019.106345

**Evidence and location:** Primary abstract for RLS/CATS, later coauthored Aguila2024 body Section 2.3.3 pp. 7–8 for conditional-noise rationale. Original2019 body not read. See adaptive_sources.md Section 3.

**Short evidence anchor:** “A recursive least square (RLS) algorithm is adopted for the parameter estimation of the controller”.

### Expanded source ning2020

**Source:** Ning, X., Wang, Z., and Wu, B. (2020), “Kalman filter-based adaptive delay compensation for benchmark problem in real-time hybrid simulation,” *Applied Sciences*, 10(20), 7101. DOI: 10.3390/app10207101

**Evidence and location:** Primary complete publisher original, Sections 3.1–3.3 pp. 7–9, Section 5 and conclusion. Virtual evaluation with prior model orders/slow variation. See adaptive_sources.md Section 5 and source_library/retest_bank/Ning2020.pdf.

**Short evidence anchor:** “the RTHS system is assumed to be a slow time-varying system”.

### Expanded source tsokanas2022

**Source:** Tsokanas, N., Pastorino, R., and Stojadinović, B. (2022), “Adaptive model predictive control for actuation dynamics compensation in real-time hybrid simulation,” *Mechanism and Machine Theory*, 172, 104817. DOI: 10.1016/j.mechmachtheory.2022.104817

**Evidence and location:** Primary complete repository original, Sections 2.1–2.3 printed pp. 2–7 and case study/conclusion. Identification updates constrained MPC prediction, virtual electric-actuation example. See adaptive_sources.md Section 6 and source_library/retest_bank/Tsokanas2022.pdf.

**Short evidence anchor:** “an ARX polynomial model of the plant is identified and used to adapt the prediction model of MPC”.

### Expanded source ruiz2024

**Source:** Ruiz, S., and Song, W. (2024), “Adaptive compensation for multi-axial real-time hybrid simulation via nonlinear parameter estimation,” *Frontiers in Built Environment*, 10, 1477804. DOI: 10.3389/fbuil.2024.1477804

**Evidence and location:** Primary publisher body, Sections 2.1–2.3 PDF pp. 2–6 and virtual results pp. 6–12. Coupled EKF/UKF parameter updates, not physical nonlinear validation. See adaptive_sources.md Section 8 and writing/ref_papers/P11/original.pdf.

**Short evidence anchor:** “only the transfer function model is used during the command generation (control law).”.

## Opening motivation, version 180 draft, verified 2026-11-03

### Opening source najafi2023

**Source:** Amirali Najafi, Gaston A. Fermandois, Shirley J. Dyke, and Billie F. Spencer Jr. (2023), “Hybrid simulation with multiple actuators: A state-of-the-art review.” Engineering Structures 276, 115284. [DOI](https://doi.org/10.1016/j.engstruct.2022.115284) · [NSF PAR author manuscript](https://par.nsf.gov/servlets/purl/10402747/pdf) · local `writing/ref_papers/P09/original.pdf`.

**Sections checked:** Section 1 Introduction, author manuscript p. 3, lines 67–88. Author manuscript, not the publisher typeset version.

**Exact supporting excerpts — Section 1, p. 3:**

> Experimental testing is a fundamental step in the development of innovative, sustainable, and reliable materials and structural systems.

> Shake tables have size and payload limitations, and often the consequence is testing of scaled structures.

> With HS, only the structural elements of interest are experimentally tested […] a wider range of experiments are possible in a wider range of labs.

**Claim supported:** introduction paragraph 1 and abstract opening. Experimental testing is fundamental, shake-table size and payload limits lead to scaled tests, and hybrid simulation widens the range of possible experiments by testing only part of the structure.

**Limits:** the review also states that size and capacity limits continue to exist with HS. The draft therefore says hybrid simulation "addresses" the limitation, not that it removes it.

### Opening source ou2020 (motivation use)

**Sections checked:** Section 1 Introduction, printed p. 1–2.

**Exact supporting excerpt — Section 1, p. 1:**

> structural components are (1) expected to experience significant nonlinearity or (2) difficult to model accurately and are thus tested physically and are known as the experimental substructure.

**Claim supported:** the components tested physically form the experimental substructure, chosen because they are significantly nonlinear or difficult to model. The same paragraph calls them the "physical specimen".


## Section 4.5 specimen model and criteria, version 181, verified 2026-11-03

Checked by a Sol research agent. Originals of Bouc (1967) and Wen (1976) could not be opened. Their attribution follows the conventional credit in subsequent literature and Paper 1, Section 6.3.

### Section 4.5 source `bouc`

**Source:** Bouc, R. (1967), “Forced vibrations of mechanical systems with hysteresis,” *Proceedings of the Fourth Conference on Nonlinear Oscillations*, Prague. No DOI. Pagination unresolved (later references give p. 315, pp. 315–318 or pp. 315–321).

**Original:** not opened. Bibliographic records only.

**Evidence anchor (secondary):** Clarke (2004), 13th WCEE paper 1810, Introduction, p. 1: “Bouc [1] model which was subsequently modified by Wen [2] and others”. Paper 1, Section 6.3: “The Bouc–Wen formulation originates from the hysteresis model introduced by Bouc [48].”

**Supported use and limit:** “the Bouc–Wen model introduced by Bouc”. Unverified against the original. Do not claim Bouc used the present notation.

### Section 4.5 source `wen`

**Source:** Wen, Y.-K. (1976), “Method for random vibration of hysteretic systems,” *Journal of the Engineering Mechanics Division*, 102(EM2), 249–263. DOI: 10.1061/JMCEA3.0002106

**Original:** not opened. Publisher abstract only: “a new method of modeling and solution of a large class of hysteretic systems” (Abstract).

**Supported use and limit:** “extended by Wen”. The β, γ, n evolution equation in Equation (48) is not verified in this original. It is verified exactly in Song, W. (2011), *Dynamic Model Updating with Applications in Structural and Damping Systems*, Ph.D. dissertation, Purdue University, Section 5.1, Equation (5.2), printed p. 127, which is not cited.

### Section 4.5 use of `silva`

**Evidence anchor:** P08 Section 3.5, text lines 732–734: “nine evaluation criteria are to be computed. The first three evaluation criteria consider the performance of the tracking controller.” Lines 781–784: “For the first floor in this benchmark problem this is computed based on the measurement at the interface between the numerical and experimental substructures [72]. However, for the upper floors the response of the numerical substructure must be used”.

**Supported use and limit:** names of J1–J9 and the first-floor interface rule. Here the numerical-substructure response is used for all three floors because the interface lies within the first-story column.

### Sources considered and not cited

Baber and Noori (1985, 1986) add degradation and pinching, which the nondegrading model omits. Song and Dyke (2014, DOI 10.1061/(ASCE)ST.1943-541X.0000857) could not be opened beyond the abstract (“A recently proposed modified Bouc-Wen model is used”).


## Introduction I3, version 212, verified 2026-11-18

### Source `carrion2007`

**Source:** Carrion, J. E., and Spencer, B. F., Jr. (2007), “Model-based strategies for real-time hybrid testing,” NSEL Report Series No. NSEL-006, University of Illinois at Urbana-Champaign. [IDEALS](https://hdl.handle.net/2142/3629)

**Sections read (Sol 6.2, report body):** Chapters 6–7. Section 6.2.2, p. 85: “The servovalve dynamics in this model have been represented using the first order model”. Section 7.3, p. 122: the feedback term “works to reduce the error between desired and measured signals.”

**Supported use and limit:** parametric model of the inner servo-controller, servo-valve, actuator and specimen with natural velocity feedback (Ch. 6). A fitted plant transfer function is used to design inverse feedforward and to bound proportional tracking-error feedback (Ch. 7). No “first” claim. Its earthquake RTHS runs used feedforward alone. Full evidence: [spencer_ledger.md](paper2_front_matter/history_research/spencer_ledger.md).

### Dyke1995 body reading (update)

Author full text read: “Notice the presence of the ‘natural’ velocity feedback in the open-loop system.” Equations (5)–(12) give the linearized valve-flow and actuator transfer functions. Supports “modeling a factored feedback of the structural velocity can represent the interaction between the actuator and the specimen”.


## Literature review paragraph 4, version 216, verified 2026-11-19

### Source `li2022asmc`

**Source:** Li, H., Maghareh, A., Condori Uribe, J. W., Montoya, H., Dyke, S. J., and Xu, Z. (2022), “An adaptive sliding mode control system and its application to real-time hybrid simulation,” *Structural Control and Health Monitoring*, 29(1), e2851. [DOI](https://doi.org/10.1002/stc.2851)

**Sections read (Sol 6.2, full Wiley PDF):** Sections 2–4, damage case on p. 22, conclusion on p. 25. Exact excerpt, p. 25, Section 4: “Experimental validation will be pursued in the future”.

**Supported use and limit:** Combines a bounded-gain forgetting least-squares plant estimator with an adaptive sliding-mode controller (ASMC) that updates its correction gain and boundary-layer thickness online. Evaluated in virtual RTHS on the single-actuator three-story steel-frame benchmark, including a simulated 90% loss of specimen stiffness and damping at 14 s. Updates act on plant parameters and tracking error rather than an online estimate of the outer controller loop stability margin, and no physical hardware was tested.

### Source `maghareh2020srcsys` (abstract update)

**Source:** Maghareh, A., Dyke, S. J., and Silva, C. E. (2020), “A self-tuning robust control system for nonlinear real-time hybrid simulation,” *Earthquake Engineering & Structural Dynamics*, 49(7), 695–715. [DOI](https://doi.org/10.1002/eqe.3260)

**Access:** Wiley publisher abstract and Crossref metadata (full body paywalled); supported by Maghareh (2017) Ph.D. dissertation full PDF (Purdue University, Ch. 4).

**Supported use and limit:** Confirms a self-tuning robust control system combining a nonlinear sliding-mode robustness layer with an online adaptation layer. Do not cite unverified journal-body experiment details directly to this paper without opening its full text.
