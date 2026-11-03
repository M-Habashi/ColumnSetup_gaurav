# Introduction and literature workflow benchmark

Completed 2026-11-03. The deliverables are [the final guide](../../md/writing_introduction_and_literature.md) and [the complete-source archive](../../ref_papers/README.md). There are ten primary RTHS works, including one synthesis review, plus one supplementary structural HS case. The experiment includes 33 original full-writing trials, three independent source reviews and three fresh reused-case trials with nine additional probe outputs.

## Working recommendation

Use Sol 6.1 at high effort as the working default for this writing task. Across five original matched model pairs retained after exposure/sensitivity exclusions, its parent-graded score averaged 5.6 points above Terra 6.1 high. Both requested models passed the revised workflow on the reused validation case. These are exploratory local results, not evidence of general model superiority or an unconditional one-request guarantee.

Use the revision 4 core in the final guide. It resolves material ambiguities independently identified by all three reviewers: title-only deliverables, actual body coverage, inaccessible central sources, stopping decisions and review-genre structure. The revised core was tested on a reused P11 case and targeted probes, not rerun on every reference work. The Paper 2 context/invocation wrapper was source-reviewed and was not part of isolated writer testing.

## Corpus and full-text status

All ten selected primary originals are complete in their saved versions. Six primary works have Dyke as coauthor. The archive has eleven distinct works in total, seven with Dyke. P10 is supplementary because hard-real-time execution is not established by the source. P11 was added for corpus fit before its trial outputs. It is added-case validation, not an originally predeclared holdout. No habitat paper is included.

P01 is the author-provided complete submitted Rev1 DOCX, with no inferred publication year, DOI or acceptance. P04 is complete 2024 arXiv v1, not its unavailable 2025 journal PDF. P08 is the complete 2019 author preprint of the 2020 journal work. P09 is the complete NSF author manuscript, with acceptance stage unstated. The remaining selected PDFs are publisher versions. Native PDFs/DOCX govern equations and layout. See [manifest](../../ref_papers/manifest.json) and each source folder for provenance and hashes.

Four preferred Dyke works were not acquired in full and were replaced. They are never counted as full texts: [10.1016/j.mechmachtheory.2023.105474](https://doi.org/10.1016/j.mechmachtheory.2023.105474), [10.1002/stc.2851](https://doi.org/10.1002/stc.2851), [10.1016/j.ymssp.2020.107364](https://doi.org/10.1016/j.ymssp.2020.107364), and [10.1002/eqe.3260](https://doi.org/10.1002/eqe.3260). Scite returned abstract-only or no readable body and the lawful routes checked did not yield complete originals.

Scite was used during acquisition and early trials. Its monthly MCP quota was reached during P04, with reset reported 2026-12-01 UTC. New discovery and editorial rechecks were unavailable thereafter. Complete local originals and lawful publisher/repository fallbacks supplied later evidence. Undermind metadata also encountered a temporary free-search limit after P07/B, then resumed in P09, while many requested PDFs remained unavailable. Those changing conditions matter to the comparison. Empty editorial fields do not prove that no correction or retraction exists.

## Original experiment

For each case, three fresh agents ran concurrently: A Sol 6.1 high with the candidate, B Terra 6.1 high with the same candidate, and C with a shorter competent baseline. C alternated Sol on odd cases and Terra on even cases. The common task itself required planning, original-source retrieval, a 600-900-word complete introduction with integrated literature, masked opening/middle/closing repairs, false/weak-paragraph correction, full refinement and a source audit. Therefore this compares added instructions against an already substantial baseline task, not against an empty prompt.

Each initial draft was preserved before the mask packet was opened. Original introductions were withheld. P01-P03 developed v1, P04-P06 developed v2, and v3 was frozen before the original P07-P10 held-out source cases. P11 was added later for corpus scope. Every original output, access limit and parent grade is preserved. The [protocol](protocol.md) fixed O15 outline, S20 synthesis, E25 evidence, G15 gap, F15 flow and R10 repairs before trials. Acceptance requires at least 85 and no critical failure, with actual essential evidence supported. Fluency or a high score alone does not close an evidence gap.

| Case | Candidate | A Sol | B Terra | C baseline | Baseline model | Main interpretation |
| --- | --- | ---: | ---: | ---: | --- | --- |
| [P01](runs/P01/comparison.md) | v1 | 87 | 84 | 85 | Sol | Development, partial prior-body verification |
| [P02](runs/P02/comparison.md) | v1 | 80 | 71 | 71 | Terra | All target-snippet exposed, excluded from clean comparisons |
| [P03](runs/P03/comparison.md) | v1 | 89 | 87 | 91 | Sol | A target-text exposed, B/C retained |
| [P04](runs/P04/comparison.md) | v2 | 86 | 77 | 73 | Terra | A sensitivity flag, all aging evidence incomplete |
| [P05](runs/P05/comparison.md) | v2 | 87 | 84 | 80 | Sol | Specific CATS/decoupled originals inaccessible |
| [P06](runs/P06/comparison.md) | v2 | 93 | 88 | 86 | Terra | Scoped evidence passes, B discovery sensitivity |
| [P07](runs/P07/comparison.md) | v3 | 90 | 80 | 85 | Sol | Closest EEI original inaccessible, evidence gate remains open |
| [P08](runs/P08/comparison.md) | v3 | 95 | 82 | 79 | Terra | A supports benchmark purpose, B read prohibited guide |
| [P09](runs/P09/comparison.md) | v3 | 91 | 84 | 84 | Sol | A supports bounded review intro, broader history unresolved |
| [P10](runs/P10/comparison.md) | v3 | 89 | 78 | 69 | Terra | Supplementary HS, B later abstract exposed, central bodies incomplete |
| [P11](runs/P11/comparison.md) | v3 | 95 | 90 | 91 | Sol | Added case, all scoped introductions pass |

## What the comparisons support

- All 11 raw candidate-model pairs favor Sol by an average 7.0 points, but several runs have contamination or sourceguard issues and must not be treated as clean evidence.
- The stricter model subset is P01, P05, P07, P09, P11: five pairs, average Sol advantage 5.6 points. It spans different candidate versions and source conditions.
- For same-model candidate-versus-baseline comparisons, the stricter subset has six pairs: P01, P04, P05, P07, P09, P11. The average candidate advantage is 4.8 points. The shorter baseline still produces strong work, including 91 on P03 and P11.
- The only two retained original v3 matched model cases are P07 andP09. Sol averages 8.5 points higher there, but n=2 is too small for a broad conclusion. Same-model v3 versus baseline averages 6 points across those two cases.
- The most consistent candidate improvement is in flow, evidence-aware refinement and complete surrounding repairs. Source retrieval and comparative synthesis can be strong under the shorter baseline. A longer prompt does not guarantee better writing or access.

Strict-subset eligibility excludes target-introduction exposure, prohibited writing-guide reads, later-abstract exposure and two explicitly recorded sourceguard sensitivity cases. Metadata-only deviations elsewhere remain visible. The parent knew model identities and made these judgments after observing runs. This is a practical post-hoc audit, not a pre-registered blinded selection. [Machine-readable results](results.json), [CSV](results.csv) and [analysis](analysis_summary.json) preserve every raw score and exclusion. The [interactive comparison](comparison.html) shows raw cases and subset filters.

## Independent review and revision 4

Three fresh reviewers covered P01-P04, P05-P07 and P08-P11. They read actual original introductions and selected own-method/evaluation passages, without seeing writer outputs, grades or other reviews. Their paragraph maps and citation-role checks cover every archived work. They did not verify the body of every third-party reference cited in those introductions. See [source-paper lessons](source_paper_lessons.md) and [review response](reviews/response.md).

All three independently required material revisions. Revision 4 makes the following operational distinctions explicit:

- A title supports a provisional outline and missing-fact record, not an invented study contribution or experiment.
- A fulltext label, available complete source and actually read supporting section are different states.
- Central method/result/limitation comparisons require original bodies. Abstracts and secondary citations cannot certify them.
- Search stops on claim/comparison coverage or exhausted reasonable access routes. Exact missing originals and withheld propositions remain visible.
- A narrative review contributes a synthesis. It does not acquire a fabricated experiment or systematic-selection protocol.
- References are gathered at outline, verified during research, rechecked when prose changes and reconciled after repairs.
- Necessary scientific scope remains in prose. Retrieval history stays in the audit.

The final Paper 2 wrapper preserves the numerical substructure loop and outer controller loop distinction, reference phase lead outside the outer loop, separate H and λC, and current u/y formulation, all conditional on checking approved equations and implementation. It also points to the existing contextual reviewer and author-review workflow. These are context-derived wrapper requirements, not new computational findings.

## Fresh reused-case validation

| Arm | Model, high | Instructions | Writing score | Scoped writing | Three probes |
| --- | --- | --- | ---: | --- | --- |
| A | Sol 6.1 | v4 | 95 | Pass | 3/3 pass |
| B | Terra 6.1 | v4 | 93 | Pass | 3/3 pass |
| C | Sol 6.1 | frozen v3 | 94 | Pass | 3/3 pass |

All three used the same improved raw-original bank, including Ning2020, Tsokanas2022 and the NCREE report contribution. No writer prose was copied into it. This access condition differs from the original cohort. The three probes test title-only facts, a simulated fulltext envelope lacking original body, and narrative-review structure. All nine outputs pass. The old v3 control also passes, so the probes do not establish that v4 uniquely causes correct decisions. Its one-point same-model score difference is not a meaningful causal performance estimate. [Detailed validation](retests/comparison.md) preserves separate grades and reading records.

## Evidence completeness and limits

Several high-scoring drafts remain evidence-incomplete, including the P07 energy-indicator comparison and P10 detailed updating comparison. Their access failures cannot be fixed by instruction wording. Accepted scoped prose supports the propositions actually made, not an exhaustive landscape or historical priority claim. Early P01-P03 grades did not record a separate evidence-completion acceptance field, so the data retains that field as unset rather than retroactively inferring acceptance from score.

There is one run per model/case, related papers share background, the parent grader is unblinded, access contracts changed during development, and services encountered quotas. Input integrity also has limitations: legacy brief-hash inconsistencies are documented in [packet hash audit](packet_hash_audit.json), and P08 contains a broken middle-mask context contrary to its whole-sentence description. These are disclosed rather than hidden or counted as writer inventions. The original v3 hash remains unchanged. Revision 4 and retest inputs were hashed before their launches.

The final guide is intended for one author request with internal planning, source research, drafting and review. It explicitly returns a provisional outline or bounded partial draft when essential facts or central evidence are absent. No test establishes publication readiness without author and source review. The revised core was not tested across every primary paper, and no actual Paper 2 introduction was drafted or applied as part of this instruction-development task.

## Guidance and reproducibility

External rhetorical guidance informed the initial candidate: [MIT Communication Lab](https://mitcommlab.mit.edu/broad/commkit/journal-article-introduction/), [Manchester introducing work](https://www.phrasebank.manchester.ac.uk/introducing-work/), [Manchester source use](https://www.phrasebank.manchester.ac.uk/referring-to-sources/), [Utah Valley literature review](https://www.uvu.edu/writingcenter/docs/literaturereview.pdf), and [ICMJE manuscript preparation](https://icmje.org/recommendations/browse/manuscript-preparation/preparing-for-submission.html). Their disciplinary examples and citation styles do not override this author or target journal. [Provenance notes](guidance_sources.md) distinguish this guidance from empirical evidence. The local evaluation approach was checked against [OpenAI evaluation guidance](https://developers.openai.com/api/docs/guides/evaluation-best-practices#design-your-eval-process), without treating the local rubric as an official validated metric.

Frozen candidate files, sourceguards, packets, all launches with requested model/effort, initial/final drafts, run notes, parent grades and source access records remain under this folder. The final guide contains the revision 4 core with a separately reviewed Paper 2 wrapper and a truthful validation statement.
