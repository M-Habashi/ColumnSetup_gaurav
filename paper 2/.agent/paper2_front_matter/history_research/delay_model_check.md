# Transfer-system models in four predictive stability studies

## Recommended replacement

> The stability analyses in [13,14] lumped transfer-system effects into a constant delay in the restoring-force feedback.

The reference numbers follow the manuscript excerpt. The preceding sentence already records the delay and amplitude terms in [16]. The blanket statement is broader than the verified evidence. In particular, the 2014 paper distinguishes the constant-delay stability equations from its actuator transfer-function comparison.

## 1. Wallace et al. (2005)

**(a) Pure constant delay in the stability analysis.** The model sets the realized displacement to the numerical displacement delayed by a fixed τ, with unit gain. The spring force therefore enters the delay differential equation as delayed restoring-force feedback. Section 4 tests the stability and compensation predictions on a physical servo-mechanical actuator and discusses static friction at reversals.

**Body evidence, Section 2, author-manuscript p. 2 (PDF p. 3), immediately after Eq. (1).** “x(t) = z(t − τ) for some positive τ. In our modelling we take τ to be constant”. See also Eq. (2), author-manuscript p. 3 (PDF p. 4), and the test-rig description in Section 4, author-manuscript pp. 8–9. [Author manuscript](https://empslocal.ex.ac.uk/people/staff/js543/documents/MSNWK05.pdf) · [Journal record](https://doi.org/10.1002/eqe.513)

## 2. Maghareh et al. (2014)

**(a) Pure constant delay in the stability-switch equations.** The actuator–specimen interaction, computation delay and communication delay are combined into one constant delay on the feedback force in Eqs. (8a) and (10a). The article also uses an identified servo-hydraulic displacement transfer function for a frequency-response comparison in Eq. (7) and Figure 5. Section 5.1 compares the measured actuator response with a pure delay and places the physical experiment on the stability diagram using the estimated lumped delay. This is mixed modeling at the article level in the sense of a separate actuator-model comparison.

**Body evidence, Section 2.4, p. 1227, after Eqs. (8a–b).** “communication delay, computational delay, and transfer system dynamics are all lumped into a single time delay (τ)”. See also Section 3, p. 1228, and Section 5.1, pp. 1239–1240. [Author-hosted journal PDF](https://engineering.purdue.edu/~jfrhoads/Publications/SSS_2014.pdf) · [Journal record](https://doi.org/10.12989/sss.2014.14.6.1221)

## 3. Maghareh et al. (2017)

**Journal body unavailable.** Wiley returned the Summary and references. ResearchGate listed the paper as request-only, and the Purdue e-Pubs, NSF PAR and open-access searches did not locate a journal or author-manuscript copy. The journal article's classification and decisive body quotation therefore remain unverified. As a separate primary source, the first author's dissertation uses delayed force feedback in the MDOF PSI derivation (Sections 2.3.3–2.3.4, pp. 63–66, Eqs. (2.97)–(2.106)) and includes hydraulic actuator, servo-valve and control–structure interaction dynamics in its simulated verification cases (Section 2.3.5, pp. 74–75 and 79). These locations are in the dissertation. [Wiley record](https://doi.org/10.1002/eqe.2775) · [ResearchGate record](https://www.researchgate.net/publication/303939954_Predictive_stability_indicator_A_novel_approach_to_configuring_a_real-time_hybrid_simulation) · [Author's dissertation](https://mechs.designsafe-ci.org/media/filer_public/07/8a/078a55de-a545-4f1d-b2b3-6c1de36df610/amaghareh_2017_nonlinear_robust_framework_forrths.pdf)

## 4. Gao and You (2019)

**Partial body available.** The publisher preview exposes the Introduction, which expressly identifies delay and amplitude as error parameters in the proposed equation of motion. The full body could not be opened. The preview omits the §2 derivation and §3 benchmark implementation needed to verify a constant multiplicative gain and determine whether the virtual validation uses a separate dynamic actuator model. A definitive choice between (b) and (d) remains unverified.

**Body evidence, Section 1, Introduction (unpaginated publisher preview).** “The proposed EOM is parametric function of only the structural parameters (mass, stiffness, and damping) and desynchronization errors (delay and amplitude).” [ScienceDirect publisher preview](https://www.sciencedirect.com/science/article/abs/pii/S0888327019304765)

## Source check

The repository search started with `expansion/monitoring_sources.md` and `expansion/evidence/`. The two complete originals were the local Wallace author manuscript and `writing/.agent/intro_lit_benchmark/runs/P07/A/sources/Maghareh2014.pdf`. A repository-wide PDF title and first-page search found no local original for either later study. The Gao–You evidence JSON is a Crossref metadata record.
