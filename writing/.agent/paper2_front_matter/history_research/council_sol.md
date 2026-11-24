| Criterion | Verdict | Score | One-line reason |
| --- | --- | --- | --- |
| Meaning | partly matches | 4 | The historical development fits, but the slow-testing limitation needs narrower wording and RTHS needs its name. |
| Citations | matches | 5 | Early original sources support the general statements and milestones, with clear local attribution. |
| Length | matches | 5 | The 13-sentence, 292-word opening fits the range of comparable benchmark openings. |
| Flow of ideas | partly matches | 4 | The broad progression works, but two developments need a clearer statement of why they matter. |
| Transitions | partly matches | 4 | Most adjacent links work, but the rate limitation and final handoff need more precise connections. |

## Benchmark notes

### Scope and counting

Read all eleven complete Introduction sections before assigning these ratings, including their literature discussions and moves to their contributions. P01 was read directly from `paper1_full_manuscript.docx` and cross-checked against `fulltext.txt`. P02–P11 were read from their local `fulltext.txt` files. The ordered `scite_fulltext.txt` transcriptions for P05–P07 additionally helped resolve the interleaved columns in their PDF text. P10 is supplementary. P04 is the saved 2024 preprint, P08 the saved 2019 preprint of the 2020 work, and P09 the saved author manuscript, as specified in `ref_papers/README.md`.

Counts below identify the passage counted rather than treating every introduction as if it had the same structure. Words are approximate whitespace-separated tokens after joining wrapped text and removing headings, line numbers, page furniture and broken line-end hyphenation. Inline citations are included. Sentence counts treat abbreviations and reference lists as parts of sentences. A citation to an old paper is not, by itself, a historical account. Historical passages may include explanations of the developments, rather than only sentences containing dates.

The draft has **H1: 7 sentences, 154 words**, and **H2: 6 sentences, 138 words**, totaling **13 sentences and 292 words**. Its central development sequence, H1 sentence 4 through H2 sentence 5, occupies **9 sentences and 202 words**. These totals exclude the fixed I2/I3 context. Sentence labels such as H2.3 below mean the third sentence of H2.

### P01 — Gomaa et al., online stability indicator

- **Opening:** Section 1, paragraphs 1–2, begins with the limits of computational models, the need for experiments, and the impracticality of a full-scale real-time experiment. Paragraph 1 is 3 sentences, about 65 words. Paragraphs 1–2 together are 9 sentences, about 297 words.
- **History and length:** Paragraphs 2–4 trace quasi-static testing, HS in the late 1960s, and the development of RTHS to capture rate dependence. That development plus its explanations occupies 15 sentences, about 451 words. The whole opening through paragraph 4 is 18 sentences, about 516 words. It names periods rather than the individual inventors of HS.
- **General/historical citations:** The opening model-validation argument ends with [1], the 2001 introductory review. Quasi-static testing is supported by Leon and Deierlein (1996), [2]. Its rate limitation uses Nakashima et al. (1992), [3]. The late-1960s statement cites Mahin et al. (1989), [4], rather than the 1969 original. Transfer-system and control statements use [5]–[7]. Thus, this benchmark does not consistently follow the council's stronger preference for the oldest originals. Its [1] author-list discrepancy is identified in the supplied ledger and should not be copied.
- **Move to the problem:** Paragraph 3 explicitly makes HS answer the preceding limitations. Paragraph 4 makes rate dependence motivate RTHS, then moves immediately to transfer-system performance, controller design and instability. The subsequent literature narrows to the outer controller loop and degradation before introducing the NCF indicator and switching strategy.

### P02 — Condori Uribe et al., multi-axial experimental benchmark

- **Opening:** Section 1, paragraph 1, begins with the need to validate new technologies and complex designs. It is 3 sentences, about 98 words.
- **History and length:** There is no account of the invention of HS. One sentence, about 31 words, summarizes RTHS development over 20 years. Later, the paragraph beginning with the role of benchmark problems summarizes their development over 30 years, before discussing the earlier single-actuator RTHS benchmark and its participants.
- **General/historical citations:** The first paragraph's knowledge-gap statement cites Tian (2020), Palacio-Betancur and Gutierrez Soto (2022), Home (2023), and Najafi (2023). The benchmark-history statement cites original benchmark works from Spencer et al. (1998) onward. Research agendas from 2018/2019 support the community's priorities. Older original and recent synthesis sources have different roles.
- **Move to the problem:** The opening gap leads to the research agenda, then multi-dimensional interface requirements, actuator coupling and multi-axial complexity. The record of the earlier benchmark motivates the new translation-and-rotation benchmark. This is a problem-driven development account, not a chronological origin narrative.

### P03 — Maghareh et al., REFORM

- **Opening:** The unnumbered Introduction, paragraph 1, begins with future infrastructure, new materials and the evidence required before their adoption. It is 8 sentences, about 202 words.
- **History and length:** It gives no inventor/date account of HS. In paragraph 3, one sentence of about 24 words summarizes continuous RTHS development over two decades, followed by a selective record of control, compensation and stability advances.
- **General/historical citations:** Gardoni and LaFave (2016) support the extreme-load motivation, and Condori et al. (2020) support the platform limitation. Paragraph 2 introduces RTHS with Karavasilis et al. (2011) and Gao et al. (2013), not the oldest source. Paragraph 3 cites original studies for specific advances, including Wallace (2005), Mercan and Ricles (2008), and later control and stability works.
- **Move to the problem:** The need for new platforms leads to what RTHS does, then its uncertainty/control demands. Existing capabilities are shown to have been developed separately, making the missing integrated framework the reason for REFORM. Each level establishes the need for the next.

### P04 — Salmeron et al., degradation assessment framework

- **Opening:** Section 1, paragraph 1, directly defines the partitioned RTHS system and identifies its applications. It is 3 sentences, about 89 words. The complete two-paragraph Introduction is 7 sentences, about 184 words.
- **History and length:** No historical development or origin passage, 0 historical sentences/words.
- **General/historical citations:** The definition is uncited. Applications cite Condori Uribe and Najafi (2023), Al-Subaihawi (2020), and Montoya (2023). Palacio-Betancur and Gutierrez-Soto (2023) support the account of present applications. These are application and synthesis references rather than origin references.
- **Move to the problem:** Existing short-term applications lead directly to the underexplored long-term degradation problem, the prohibitive experimental duration, and the proposed use of accelerated degradation. The contrast identifies the specific missing capability.

### P05 — Aguila et al., conditional adaptive time-series compensation

- **Opening:** Section 1, paragraph 1, begins with the role of benchmark control problems. It is 12 sentences, about 316 words.
- **History and length:** Its historical account concerns structural-control benchmarks, not the invention of HS. The examples from Spencer through Zambrano occupy 7 sentences, about 182 words. The opening through the slow-testing/rate-dependence discussion, paragraphs 1–3, is 19 sentences, about 464 words.
- **General/historical citations:** The first general benchmark statements are uncited. Named examples cite the original Spencer (1998), Yang (2004), Narasimhan (2006), Dyke (2003), and Agrawal (2009) works, followed by newer control and cyberattack studies. Recent pseudodynamic applications support the next paragraph. The later RTHS discussion uses Silva (2020), Fermandois (2019), and the 2023 control review for distinct purposes.
- **Move to the problem:** The need to validate control innovations motivates hybrid testing. Slow pseudodynamic execution motivates attention to rate effects, then the paper introduces RTHS, tracking control and the multi-axial benchmark. This supports a developmental opening, although its own chronology and some transitions are imperfect.

### P06 — Quiroz et al., robust decentralized adaptive compensation

- **Opening:** Section 1, paragraph 1, directly introduces RTHS, its relation to pseudodynamic testing, and the economy of physical/numerical partitioning. It is 5 sentences, about 125 words.
- **History and length:** It has no dated origin narrative. A single developmental sentence, about 15 words in the transcription, identifies RTHS as a real-time variant of pseudodynamic testing for rate-dependent components.
- **General/historical citations:** Nakashima et al. (1992) support the opening definition. Asai (2013), Botelho and Christenson (2014), and Ghaffary and Mohammadi (2019) support applications. Paragraph 2 uses Dermitzakis and Mahin (1985) for the interface conditions and Horiuchi (1996) for synchronization/stability, then original compensation papers.
- **Move to the problem:** Partitioning leads to actuation and force feedback, interface synchronization, compensation, and limitations under uncertainty. The subsequent discussion narrows to multi-actuator coupling and centralized/decentralized control, then motivates RoDeAC. Original sources are placed at the particular technical relation they support.

### P07 — Gálmez and Fermandois, online stability analysis

- **Opening:** Section 1, paragraph 1, moves from laboratory testing to shake-table realism, full-scale practical constraints and RTHS. It is 4 sentences, about 98 words. With the RTHS operation paragraph, it is 9 sentences, about 204 words.
- **History and length:** No historical narrative, 0 historical sentences/words. The presence of a 1992 reference supports the method definition rather than recounting its origin.
- **General/historical citations:** Paragraph 1 is uncited. Paragraph 2 cites Nakashima et al. (1992) for physical/numerical partitioning and McCrum and Williams (2016) for the stepwise exchange. The next paragraph uses Dyke (1995) for specimen/actuator interaction and Horiuchi (1999) for negative damping. Thus, its definition/mechanism evidence mixes early originals with a recent review.
- **Move to the problem:** The numerical/experimental exchange makes synchronization the next subject. Amplitude and delay errors lead to instability analysis, compensation, the limitations of existing online indicators, and the proposed energy-based stability indicator. The transition into synchronization is particularly relevant to H2 and fixed I2.

### P08 — Silva et al., single-actuator benchmark

- **Opening:** Section 1, paragraph 1, begins with the insufficiency of simulation alone, experimental need and laboratory size constraints. It is 4 sentences, about 117 words. Paragraphs 1–3 together are 12 sentences, about 392 words.
- **History and length:** Paragraph 2 gives a functional development/classification of slow HS, RTHS and distributed testing, 4 sentences and about 144 words. It does not individually narrate Hakuno and Takanashi. Paragraphs 4–5 give a separate community-development account of workshops, the 2014 survey/primer, MECHS and structural-control benchmarks, 8 sentences and about 243 words.
- **General/historical citations:** The general bridge between computation and experiment cites [1]–[14], beginning with Hakuno (1969), Takanashi (1975), subsequent original developments, Dermitzakis and Mahin (1985), and Nakashima (1992), but also including later sources. Slow-testing statements use [16,17], Shing and Mahin (1985) and Mahin and Shing (1985). Rate-dependent RTHS uses [7,18]. Community history uses workshop, primer and original benchmark references. Its Takanashi bibliographic conflation should not override the journal/report distinction established in the supplied ledger.
- **Move to the problem:** Experimental need leads to the capabilities and requirements of different HS classes, then community barriers and the demonstrated value of benchmarks. Those points motivate a common realistic actuator-control framework. The slow/real-time distinction is expressed as a reason to select a method.

### P09 — Najafi et al., multi-actuator review

- **Opening:** Section 1, paragraphs 1–3, begins with experimental testing, compares quasi-static/shake-table/HS methods, and introduces RTHS. This opening is 15 sentences, about 414 words, manuscript lines 67–99.
- **History and length:** Paragraph 3, lines 89–99, contains 5 sentences and about 131 words combining the rate-dependent rationale, hardware/computational prerequisites, and their development. Within that paragraph, the explicit history of servo-hydraulic growth, technical improvements and computing is 3 sentences. The older HS origins are credited in references rather than narrated individually.
- **General/historical citations:** The opening method inventory cites the 2001 testing review and 2014 primer, [1,2]. The introduction of HS as an alternative cites Hakuno (1969), Takanashi (1975), Hanson and McClamroch (1984), and Mahin and Shing (1985), [3]–[6]. RTHS uses Nakashima (1992), [7]. The hardware history uses Plummer (2016) and Maskrey and Thayer (1978), [8,9], while computing uses Moravec (2000), [10]. The benchmark therefore combines original origins with later historical/synthesis sources.
- **Move to the problem:** The historical/prerequisite paragraph leads to when real-time testing is necessary, including qualifications about rate dependence. Extensions to multiple actuators then lead to the missing review of actuators coupled through a continuum body. This opening gives each development a practical reason.

### P10 — Ou et al., HSMU comparison, supplementary

- **Opening:** Section 1, paragraph 1, explicitly credits Hakuno (1969) and Mahin and Shing (1985), then explains partitioning, exchange, and local/global observations. It is 10 sentences, about 223 words.
- **History and length:** The explicit origin credit is one sentence, about 30 words. The rest of the paragraph explains the method rather than extending the timeline.
- **General/historical citations:** The origin sentence uses the early originals. Phillips and Spencer (2012) and Ou et al. (2015) support exchange, and Gomez et al. (2014) supports local observations. Later original application and model-updating papers support the specific developments being discussed.
- **Move to the problem:** The ability to observe local and global behavior leads to the problem of repeated components remaining numerical, modeling error, HSMU, and the need for global experimental comparison. This is a useful example of a very short attribution followed immediately by its present technical significance. Its introduction does not establish hard-real-time validation, and it is not treated here as doing so.

### P11 — Ruiz and Song, nonlinear parameter estimation

- **Opening:** Section 1, paragraph 1, introduces RTHS, defines the substructures and control plant, and immediately raises desynchronization. It is 8 sentences, about 210 words.
- **History and length:** No separate origin narrative, 0 historical sentences/words. Later paragraphs trace compensation and parameter-estimation developments as the problem-specific literature review.
- **General/historical citations:** Nakashima et al. (1992) support the opening definition, and Gomez et al. (2014) support economy. Darby (1999), Horiuchi (1999), and Zhao (2003) support consequences of desynchronization. Hayati and Song (2017/2018), Silva (2020), and Song-related works support delay, uncertainties and noise. Specific traditional/adaptive methods are then attributed to original contributions.
- **Move to the problem:** Definition leads directly to the interface problem, its causes, compensation, the limits of fixed parameters, nonlinear estimators, and their unverified MIMO extension. That last limitation motivates the contribution. It demonstrates that historical content is optional when the technical progression already supplies the motivation.

## Detailed findings

Only H1 and H2 are rated. Fixed I2, I3 and the abstract are used to assess repetition, terminology and handoff, not as targets for revision. The five scores are independent. No combined score is assigned. A repeated sentence below has a different identified issue under each relevant criterion.

### 1. Meaning — partly matches, 4/5

**Benchmark passages compared:** P01, Section 1, paragraphs 2–4, quasi-static limitations through RTHS and control. P06, Section 1, paragraphs 1–2, pseudodynamic variant through interface timing. P08, Section 1, paragraph 2, slow versus real-time testing. P09, Section 1, lines 89–108, real-time motivation and qualifications. P10, Section 1, paragraph 1, origin attribution and physical/numerical partitioning.

The draft conveys the same kinds of information: experimental need, facility limits, coupled computation/testing, analog and digital developments, substructuring, rate-dependent motivation and actuator delay. Its historical attribution is more explicit than most benchmarks. Neither the benchmarks nor the ledger requires an absolute claim of worldwide priority, and the draft correctly avoids one. The electrohydraulic description agrees with the ledger's correction to the 1969 apparatus.

**Departure M1 — H2.3:**

> Shing and Mahin (1983) observed, however, that on-line tests load the specimen much more slowly than an earthquake does, so strain-rate effects may be significant.

P08 distinguishes slow HS from RTHS by whether rate dependence needs to be represented, and P09 explains that choice through the specimen and loading. Here, the unqualified term “on-line tests” can encompass the earlier analog experiment too. The ledger explicitly warns that the 1969 calculation and experiment ran concurrently. Also, the final clause leaves unclear whether slow loading produces significant strain-rate effects or fails to reproduce relevant effects at earthquake loading rates. This is an ambiguity in scope and causal meaning, not a finding that the Shing–Mahin concern is false.

**Smallest fix:** Replace “on-line tests” with “slow pseudodynamic tests” and replace “so strain-rate effects may be significant” with “and may therefore miss strain-rate effects relevant during an earthquake.” Keep the historical attribution.

**Departure M2 — H2.4:**

> To load the specimen at the actual rate, Nakashima et al. (1992) developed a real-time form of these tests with a dynamic actuator and digital servo-mechanism.

P01, P06, P08 and P09 explicitly name RTHS when introducing the real-time development. The draft has introduced HS but never supplies that established name, leaving the reader to infer the relationship between the historical method and the modern literature. This is a small explanatory omission, not a missing historical milestone.

**Smallest fix:** Replace “a real-time form of these tests” with “real-time hybrid simulation (RTHS).” Retain the modest development claim and avoid adding priority, accuracy or damper-result claims.

### 2. Citations — matches, 5/5

**Benchmark passages compared:** P08, Section 1, paragraph 1 and references [1]–[7], early original sources supporting the general HS statement. P09, Section 1, lines 76–99 and references [3]–[9], origins, RTHS and hardware history. P10, Section 1, paragraph 1, direct origin attribution. P06, Section 1, paragraphs 1–2, original sources at the definition/interface claims. P01, Section 1, paragraphs 1–4, as a contrasting case that uses reviews for some general/historical claims.

The draft meets the council's preference for early originals more consistently than several benchmarks. Shing–Mahin (1984) support the model/facility rationale. Hakuno (1969), Takanashi (1975), Dermitzakis–Mahin (1985), Shing–Mahin (1983), Nakashima (1992) and Horiuchi (1995) are placed at their respective developments or limitations. The first attribution carries naturally into “They pointed out,” and the single-source explanatory continuations do not require a repeated citation in every sentence. H1.3 is explained and historically anchored by H1.4–H1.7. H2.2 continues the immediately preceding substructuring attribution.

The 1992 original body was unavailable to the ledger researcher, but the ledger quotes the original abstract's hardware inventory and records the publication. H2.4 claims a real-time development and names hardware. It does not certify an algorithm, numerical accuracy, experimental outcome or first-success priority. **The unavailable body alone does not make this sentence's present citation unsupported.** Likewise, citing the 1984 report for the explicit facility-limit wording is justified even though earlier sources discuss narrower forms of that motivation. “Oldest relevant original” is not a requirement to assign every later formulation to the earliest date.

**Departing draft sentences:** None under this criterion. The scope clarification in M1 improves what the cited claim means, rather than requiring a different reference.

**Smallest fix:** None required. Preserve the ledger's distinction between the verified 1975 journal article and the separately cited Bulletin no. 8. Do not copy the benchmark bibliographies' conflations or P01's incorrect Chapman attribution. No new literature search is needed merely to replace these early originals with other references.

### 3. Length — matches, 5/5

**Benchmark passages compared:** P01, Section 1, paragraphs 1–4, 18 sentences/about 516 words. P05, Section 1, paragraph 1, 12/about 316, and its historical examples, 7/about 182. P08, Section 1, paragraphs 1–3, 12/about 392, and paragraph 2, 4/about 144. P09, Section 1, paragraphs 1–3, 15/about 414, and paragraph 3, 5/about 131. P07, Section 1, paragraphs 1–2, 9/about 204. P10, Section 1, paragraph 1, 10/about 223, supplementary.

The draft's 13 sentences/about 292 words are comparable to openings that combine motivation, development and method explanation. Its 9-sentence/about 202-word historical-development block is longer than the compact P09 development paragraph and P10's origin attribution, but shorter than P01's developmental explanation. P05's historical examples and P08's community history demonstrate that a development passage near this size is not exceptional. P04, P06 and P11 use shorter or absent origin histories, which establishes variation rather than a universal short target.

**Departing draft sentences:** None on length alone. There is no defensible single benchmark length against which these two paragraphs are plainly excessive or deficient. The presence of apparatus details does not, by itself, prove a length mismatch, especially when P07 and P10 also explain the experimental exchange in their openings.

**Smallest fix:** None required for length. The local meaning and transition fixes should not trigger an expansion into a longer historical review. Removing detail can be an editorial preference, but is not necessary to meet this criterion.

### 4. Flow of ideas — partly matches, 4/5

**Benchmark passages compared:** P01, Section 1, paragraphs 2–4, constraints → testing alternatives → rate dependence → control. P03, Introduction, paragraphs 1–3, evidence needs → platform requirements → integration gap. P08, Section 1, paragraphs 1–2, experimental need → method choice and its requirements. P09, Section 1, lines 76–108, method limitations → HS capabilities → real-time prerequisites and need. P07, Section 1, paragraphs 2–3, experimental exchange → synchronization problem.

The draft has a coherent overall progression: need for experiments → shake-table limits → coupled testing → digital implementation → substructuring → real time → actuator dynamics. Opening with the 1984 rationale before returning to 1969 is acceptable. P05 and P08 also organize their accounts around relevance rather than a strictly increasing sequence of dates. Dates alone are not the problem.

**Departure F1 — H2.1:**

> Dermitzakis and Mahin (1985) later developed substructuring for on-line tests, in which only the part with less reliable models, such as a shear wall, is tested.

This explains what was changed, but does not explicitly reconnect the change to the size/capacity problem that motivated H1. H1.7 has just explained a complete stepwise procedure, so “later” supplies chronology without quite supplying the reason for this next development. P01 and P09 make the new capability answer an already identified limitation. The ledger supplies the missing relation: substructuring reduces the required physical specimen when the remainder can be modeled reliably.

**Smallest fix:** Add “To reduce the required physical specimen size,” before the existing attribution. Keep the physical/numerical definitions in H2.2. No additional historical example is needed.

**Departure F2 — H2.3:**

> Shing and Mahin (1983) observed, however, that on-line tests load the specimen much more slowly than an earthquake does, so strain-rate effects may be significant.

The sequence moves from spatial partitioning to loading rate without explicitly identifying rate as a separate remaining limitation. P08 makes that distinction the basis for choosing slow or real-time testing, and P09 identifies hardware requirements and rate sensitivity before advancing. The reader can reconstruct the draft's logic, but must supply this distinction.

**Smallest fix:** In addition to M1's scope correction, introduce the sentence with “The loading rate remained a limitation:” and retain the Shing–Mahin attribution after it. This establishes why the next sentence turns to real-time execution. It does not require moving the 1983 source ahead of the 1985 source merely to sort the dates.

### 5. Transitions — partly matches, 4/5

**Benchmark passages compared:** P01, Section 1, the paragraph 2→3 and 3→4 boundaries, explicit limitations leading to new methods. P06, Section 1, paragraph 1→2, partitioning leading to interface execution and synchronization. P07, Section 1, paragraph 2→3, exchange leading to the synchronization problem. P09, Section 1, lines 89–108, real-time capability leading to conditions requiring it. P11, Section 1, paragraph 1→2, desynchronization leading to compensation.

Most local links are good. H1.1→H1.2 keeps the same source and moves from experimental need to facility constraints. H1.2→H1.3 names the limitation being addressed. H1.4→H1.5 carries the calculation forward. H1.6→H1.7 explains the digital procedure. H1→H2 retains on-line testing while introducing partitioning. H2.1→H2.2 defines the parts just introduced. H2.3→H2.4 gives the purpose of real-time execution. H2.4→H2.5 correctly introduces an actuator limitation that remains despite real-time operation. These do not need replacement transition words.

**Departure T1 — H2.2→H2.3, affected sentence H2.3:**

> Shing and Mahin (1983) observed, however, that on-line tests load the specimen much more slowly than an earthquake does, so strain-rate effects may be significant.

“However” invites a direct contrast with the preceding physical/numerical definition, although slow loading does not contradict that definition. The actual relation is that partitioning leaves another limitation unresolved. The benchmarks make the remaining limitation or changed requirement explicit.

**Smallest fix:** Use the same local repair as F2, “The loading rate remained a limitation:”, and remove “however.” Apply M1's narrower wording as well. This one repair addresses the information-order issue and the adjacent-sentence relation without adding a paragraph.

**Departure T2 — H2.5→H2.6→fixed I2, affected sentence H2.6:**

> The dynamics of the actuator that imposes the computed displacement therefore affect the response of the test.

The inference is valid, and the repeated displacement/actuator subject provides a real connection to I2. The weakness is that the sentence retreats from the specific negative-damping consequence to the broad statement that dynamics affect response. It then hands over to another explanation of how displacement is imposed. P01, P07 and P11 instead turn the dynamic consequence into a control or synchronization requirement, which is the subject fixed I2 will develop.

**Smallest fix:** Replace “therefore affect the response of the test” with “must therefore be accounted for in displacement control.” This keeps the sentence's subject and gives I2 a task to develop. Do not add a claim that delay and degradation are the same instability mechanism. I2 can still introduce the specimen coupling and outer controller, followed by I3's degradation problem.

## Review boundaries

The benchmark manuscripts were read as writing evidence. Historical-source support was assessed against the supplied ledger, including its explicit original-body and abstract-only limits. This review did not reopen the external historical sources and does not claim independent verification of their bodies. No other council member's rating, drafter notes or checker notes were read. No manuscript, builder, guide or evidence-ledger file was edited. This file is the only output.
