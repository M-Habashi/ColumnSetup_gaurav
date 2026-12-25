# EEI2009: complete original read and bounded comparison with P07

Research handoff, 2026-11-03. **Actual body read complete:** Ahmadizadeh and Mosqueda (2009), all 10 PDF pages, including Sections 1-8 and references. Particular attention: Sections 4.1-4.2, numerical studies in Section 6, physical verifications in Section 7, and conclusions in Section 8. **P07 actual original read complete:** all 14 PDF pages, especially Introduction, Sections 2.2-2.3, 3.1, 4.1-4.2 and 5. This is an evidence report and synthesis recommendation, not a manuscript draft.

Sources: `writing/ref_papers/supporting/EEI2009/original.pdf` and its complete `fulltext.txt`, `metadata.json`, `source.md`. The supplied PDF is the complete publisher article, pp. 1987-1996. Recorded SHA-256: `6a11a507cce0981114b5354bba4beb0e41c409fbeeae506cb62cb22e15139652`. Comparison: `writing/ref_papers/P07/original.pdf`, publisher version of record. EEI equations (4)-(17) and physical results were visually checked on rendered PDF pages 3, 4, 8 and 9. P07 equations (9)-(10), (18)-(20) and adaptive-result plots were visually checked on pages 4, 5 and 12. Column order and mathematical signs were checked against these images rather than inferred from plain extraction.

Context read: `writing/md/paper2.md`, `paper1.md`, `writing_guide.md`, `dodo-writing-preferences.md`, current `front_matter.json`, `study_contract.md`, and `expansion/author_steering.md`. Selected actual Paper 1 body passages were also checked in `writing/ref_papers/P01_Gomaa_online_stability/fulltext.txt`, Sections 2, 4-6. No children, Scite calls, experiments, MATLAB runs, code checks, or manuscript/main/instruction edits. Existing reports remain unchanged.

## 1. Claim-source ledger: what EEI actually measures

EEI locators below give journal page, followed by PDF page in parentheses.

| Claim | Original source and exact location | Supported scope / limit |
| --- | --- | --- |
| EEI extends earlier experimental energy-error monitoring to combined numerical and experimental error assessment. | Introduction, pp. 1987-1988 (1-2). Sections 4.1-4.2, pp. 1989-1990 (3-4). Conclusions, p. 1995 (9). | Includes altered experimental hysteresis from signal/integrator corrections, kinematic inconsistency and equilibrium error. Do not reduce it to tracking error alone. |
| Earlier HSEM compares work computed with desired displacement against work computed with measured displacement, using measured force in both. | Section 4.1, p. 1989 (3), equations (4)-(7). | Actual experimental work is evaluated at experimental sampling rate, observed numerical work at integration rate. This captures interpolation/resampling as well as tracking effects. Per-actuator evaluation can avoid cancellation between actuators. |
| The first extension compares corrected/converged numerical force-displacement work with actual measured force-displacement work. | Section 4.1, pp. 1989-1990 (3-4), equation (8) and following explanation. | Force/displacement modifications can distort the specimen hysteresis even when corrected signals agree in phase. The resulting error is not exclusively experimental in origin. |
| The overall residual replaces experimental energy seen by the integrator with actual experimental work. | Section 4.2, p. 1990 (4), equations (9)-(13). | A balance computed using integrator states alone can conceal integration error because equilibrium may still be satisfied. |
| EEI additionally uses displacement-derived velocity in numerical kinetic and damping energies. | Section 4.2, p. 1990 (4), equations (14)-(16). Section 6, p. 1992 (6), Figure 7 on p. 1993 (7). | This is the essential kinematic-error extension. Do not reproduce only a generic equilibrium residual and call it the complete 2009 method. |
| Online evaluation does not require the exact whole-structure response. | Section 4.2, p. 1990 (4), opening paragraph and paragraph after equation (17). | It uses measured experimental work and calculated numerical states/energies. A baseline response is used to evaluate virtual examples, not required to compute EEI online. |
| General structural modelling error is excluded from the study. | Introduction, p. 1988 (2), first paragraph. | The paper nevertheless captures errors caused by approximate specimen models used for signal/integration corrections. Distinguish these from all errors in idealizing the real structure or its boundary conditions. |

Using the original notation, the complete definition is

\[
E^{\rm err}=E_I-(E_K+E_D+E_S+E_E),\qquad
\mathrm{EEI}=\frac{E^{\rm err}}{E_I+E_E^{\max}},
\]

\[
E_E=\int (r^m)^T\,du^m,\quad E_I=\int f^T\,du,\quad
E_K=\tfrac12\dot u^TM\dot u,\quad
E_D=\int\dot u^TC\,du,\quad E_S=\int u^TK\,du,
\qquad \dot u_n=(u_n-u_{n-1})/\Delta t.
\]

The denominator uses accumulated input work **plus** a nonzero initial elastic-energy scale, not numerical damping energy. Equation (7) gives \(E_E^{\max}=\tfrac12u_0^TK^eu_0\), using initial test-structure stiffness and an approximate displacement scale such as yield displacement. It prevents large initial ratios when input energy is small. The monitor therefore needs numerical mass/damping/restoring-force information, excitation work, measured force and measured displacement, and a normalization scale. It does not need an online tangent-stiffness estimate or a transfer-system dynamic model. The authors' model-independence statement must be read with these known numerical quantities and initial normalization, not expanded to “no structural information.” Uncompensated delay typically adds energy and produces **negative** EEI in this convention. P07 plots its absolute value.

## 2. Results, nonlinear scope and limits in the original

| Evidence | Conditions and observed result | Exact location |
| --- | --- | --- |
| Nonlinear virtual hybrid simulations | SDF system, 0.4 s period, numerical damping 5%, all stiffness in a simulated Bouc-Wen experimental substructure with ductile nonlinear behavior and 10 mm yield displacement. El Centro 1940 input. Explicit Newmark and operator-splitting integration. Baseline uses small-step implicit integration without imposed experimental errors. | Sections 5-6, pp. 1990-1991 (4-5), Figures 2-3. |
| Delay, tracking and force-noise effects | Delay adds energy. Random tracking errors can add extra cycles and positive error in nonlinear specimens. Force noise changes nonlinear deformations and residual drift even when peak response changes mildly. These are investigated as different error mechanisms, not one calibrated delay parameter. | Section 6, pp. 1991-1992 (5-6), Figure 4. |
| Numerical integration and approximate correction models | Steps 0.005-0.100 s are below the quoted explicit stability limit of 0.127 s. Errors grow with step size. Operator-splitting errors rise near nonlinear excursions where initial stiffness poorly represents the specimen. Explicit integration can become unstable below its linear analytical limit. | Section 6, pp. 1992-1993 (6-7), Figures 5-8. |
| Physical SDF tests | Real cantilever column with replaceable base coupons, 0.5 s period, numerical damping 5%, step 0.01 s. Low-amplitude scaled Tabas 1978 excitation. Measured actuator delay 15 ms. Compensated test stable. Uncompensated test stopped around 6 s. A 15% energy-error warning would have stopped it around 4 s before excessive displacement. | Section 7, pp. 1993-1994 (7-8), Figures 9-11. |
| Physical two-DOF tests | Two columns stacked, periods 0.5 and 0.13 s. Operator-splitting remained stable with final energy error below 0.5%. Explicit Newmark developed second-mode instability after about 13 s despite a step/shortest-period ratio of 0.08, below 1/pi. EEI exceeded HSEM because numerical error was included. A 15% warning identified the problem shortly after 13 s before displacement made it clear. | Section 7, pp. 1994-1995 (8-9), Figures 12-13. |
| Practical error/warning levels | About 20% is reported as a reliability/error level and about 15% as a warning for excessive error potentially leading to instability. Authors explicitly allow application-specific adjustment by preliminary numerical studies. | Section 6, p. 1992 (6). Section 8, p. 1995 (9). |

**Exact qualification, Section 8, p. 1995:** “Preliminary numerical simulations may be necessary to adjust these accuracy and stability limits for specific applications.”

Nonlinear behavior is explicitly demonstrated in the **virtual** Bouc-Wen studies. The paper also supplies genuine **physical** hybrid verifications, unlike P07. Those physical cases are explicitly low-amplitude tests chosen to limit damage if instability occurs. They do not establish large-damage, stiffness-degrading nonlinear physical validation. Avoid both “EEI was studied only numerically/only for linear systems” and “EEI2009 experimentally validated monitoring through substantial specimen degradation.” The results establish error assessment and useful advance warnings in the reported cases, not a universal instability threshold, guaranteed warning time or controller-loop robustness margin.

## 3. Comparison with the actual P07 formulation and results

| Distinction | EEI2009 original | Gálmez and Fermandois (2020), P07 original |
| --- | --- | --- |
| Monitored quantity | Accumulated global energy-balance residual, including experimental work mismatch and numerical integration errors. | Feedback work delivered to the numerical substructure relative to its viscous dissipation. |
| Definition and information | Equations (13)-(17), above. Uses measured experimental force and displacement and numerical energies. | Sections 2.2-2.3, pp. 3-4, equations (7)-(10): \(W_F=\int-F_e^Tdx_n\), \(E_d=\int\dot x_n^TC_n dx_n\), \(SW=100\%\,H(W_F)W_F/(E_d+C_{SW})\). Uses measured force, numerical motion/damping and a small regularizer. Measured specimen displacement is not required for SW itself. |
| Normalization | Input work plus initial elastic-energy scale. | Numerical dissipated energy plus \(C_{SW}\). Section 2.3 recommends estimating an input-work order of magnitude offline to select the small constant. Section 3.1, p. 5, equation (20), sets both SW and comparison-EEI constants to 1 J, about 1% of maximum input work in its benchmark. |
| Numerical-error treatment | Deliberately includes kinematic and equilibrium errors. | Section 2.2, p. 3, assumes an appropriate numerically stable integrator so the analysis can focus on interaction errors. This is a material difference in purpose. |
| Basis of warning | Empirical, test-specific excessive-error levels, with early warnings demonstrated physically. | Section 2.3, p. 4, derives the comparison \(W_I-E_{mec}=E_d-W_F\). Authors use 100% SW as the warning threshold when positive feedback work overcomes numerical dissipation, with the small regularizing offset. |
| Structural and plant models | No exact-response model or transfer-system model needed by the monitor, but known numerical energy terms and initial elastic scale are required. | No model of experimental substructure or transfer system required by SW, but numerical response, damping and regularization are required. This is not absence of all model information. |
| Demonstrations | Nonlinear virtual SDF studies and physical SDF/two-DOF low-amplitude tests. | Linear virtual three-story benchmark, SDF experimental-substructure model. Constant delays and an LTI actuator/specimen plant with adaptive compensation and sensor noise. Section 5, p. 13, explicitly leaves nonlinear systems and experimental validation to future work. Adaptive parameters make compensation time varying without making the structural demonstration nonlinear. |

P07 itself implements the full EEI derivative modification. Its Section 3.1, p. 5, equations (18)-(19), gives \([W_I-(E_k^*+E_d^*+E_s-W_{exp})]/(W_I+E_E^{\max})\), with starred energies based on displacement derivatives. Its signed \(W_{exp}=\int-f_e^Tdx_m\) is the negative of EEI2009's positive restoring-force work \(E_E\). Thus the apparent minus sign inside P07's energy sum agrees with the original convention. It is not a different physical energy residual.

**What P07's criticism actually demonstrates:** Introduction p. 2 makes a categorical criticism of EEI as an instability detector. The supporting examples are narrower. In Section 4.1, pp. 6-8, Figures 5-8, a stable 7.1 ms-delay case has substantial response error (reported NRMSE 144%) and an EEI history similar to the unstable 9 ms case early in the record. A 100% absolute-EEI cutoff would stop both. In Section 4.2, pp. 12-13, Figures 10-14, stable adaptive case Gamma_c has large early EEI while SW stays below 100%. SW identifies problematic energy injection before large displacement in the tested cases, including transient warning during slower adaptation. These comparisons establish that **large energy error does not uniquely identify instability**. They do not erase EEI2009's online capability or its physical early-warning results. A conservative stop for excessive error also serves a different objective from classifying asymptotic instability alone.

P07's “no way” / general unreliability language should therefore not be inherited as a universal fact. Likewise, its safety language should not become a formal guarantee for arbitrary nonlinear, adaptive physical experiments in Paper 2.

## 4. Corrections and integration recommendation

1. **Access status is superseded.** The unread-body/inaccessible-formulation statements in `literature_evidence.md` Section 12, `draft_ledger.md` EEI access note, `context_review.md` omission note, `integration_notes.md`, `research/README.md`, and `expansion/monitoring_sources.md` Section 7 are historical. The emailed original resolves that limitation. This report leaves those files unchanged for root to reconcile.
2. **Promote the attribution to original-body verified.** The positive claim in `monitoring_sources.md` remains correct. Equations, normalization, physical demonstrations and nonlinear virtual scope can now be supported directly rather than through P07 or the abstract.
3. **Correct overbroad exclusions if encountered.** EEI is not confined to experimental tracking errors, linear systems, virtual testing or post-processing. It does not require a complete-frame reference response. It can warn online of excessive error associated with instability. Its warning levels remain application dependent.
4. **Keep Paper 1's distinct contribution precise.** Actual P01 Section 2 and Figures 4-5 connect specimen degradation to gain amplification and reduced outer-controller robustness in the studied systems. Sections 4-6 introduce the NCF assessment, stiffness-based online model updating and controller switching, evaluated through virtual degrading-specimen cases. EEI/SW papers do not estimate that separate controller/plant robustness quantity. This is a distinction in monitored quantity and assessed loop, not evidence that energy monitoring cannot register consequences of an outer-controller instability.

**Scientific synthesis recommendation, paragraph scale rather than manuscript wording:** Place Ahmadizadeh and Mosqueda before the existing SW account to establish that online numerical and experimental energy-error assessment already exists. Explain its two key extensions, measured-versus-converged specimen work and displacement-derived numerical energies, and acknowledge both nonlinear virtual evaluation and physical early warnings. Then credit Gálmez and Fermandois for comparing positive feedback work with numerical damping, tested in linear virtual cases, where their comparison separates large accumulated error from instability warning. Connect these energy quantities to Paper 1's distinct assessment of degradation-related outer-controller robustness, with its virtual demonstration and stiffness-based updating. This progression motivates Paper 2's physical verification and displacement-based implementation without claiming absent prior monitoring, universal failure of EEI, or universal superiority of the present indicator. Paper 2 retains initial loop identification and a power reference, removes online stiffness estimation, and scales the outer controller continuously. The formulation issue recorded in `study_contract.md` remains outside this refinement, and neither Paper 1's switching guarantee nor P07's safety language transfers to the current adaptive controller.

This source adds **one** distinct work to the Introduction/Literature review count. Preserve the author's 20-24-work target centered on 22 and connected argument near 1,100 words. The technical ledger is evidence for compact selection, not a request to insert all these details.

## 5. Citation tuple

Existing proposed builder key is correct, with no metadata correction needed:

```json
"ahmadizadeh2009eei": [
  "Ahmadizadeh and Mosqueda",
  "2009",
  "Ahmadizadeh, M., and Mosqueda, G. (2009), \u201cOnline energy-based error indicator for the assessment of numerical and experimental errors in a hybrid simulation,\u201d <i>Engineering Structures</i>, 31(9), 1987\u20131996. DOI: 10.1016/j.engstruct.2009.03.002"
]
```

[EEI2009 DOI](https://doi.org/10.1016/j.engstruct.2009.03.002). Comparison citation: Gálmez, C., and Fermandois, G. (2020), “Online Stability Analysis for Real-Time Hybrid Simulation Testing,” *Frontiers in Built Environment*, 6, 134. [DOI](https://doi.org/10.3389/fbuil.2020.00134). Publication date: 25 August 2020.
