# P03 completed comparison and first instruction revision

| Trial | Model | Prompt | O | S | E | G | F | R | Writing score | Clean reconstruction |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| A | Sol high | v1 | 15 | 18 | 23 | 14 | 11 | 8 | 89 | No, encoded-title snippet exposure |
| B | Terra high | v1 | 14 | 18 | 24 | 13 | 10 | 8 | 87 | Yes, reported |
| C | Sol high | v0 | 14 | 18 | 24 | 14 | 12 | 9 | 91 | Yes, reported |

The shared contract 1.1/local-source index improves original-body coverage in every arm. B and C display no target introduction. A's exact filter fails on a generic NASA result heading with a URL-encoded target title. Its substantive writing is assessable, but its reconstruction is confounded.

C's short baseline gives a direct integration argument and recovers an original published AMRI paper from an authoritative thesis carrier. A and B retain useful distinctions, but repeat defensive absence/priority language and sometimes lose named attribution in repaired passages. A's encoded-filter failure yields a practical retrieval fix.

## What is learned from P01–P03
The long rhetorical prompt does not show a clear advantage over the baseline. Source access and a concrete scope comparison matter more than prompt length. Model preference is not settled: P01 is the only clean matched v1 Sol/Terra pair, all P02 trials are exposed, and P03/A is exposed. Do not average those cases into a claim of model superiority.

Freeze v2 after this record. It keeps the baseline's direct structure and operational rules tied to observed failures: source-library-first verification, an explicit comparison, named citation at every occurrence, a single contribution/evaluation sequence, and a separate evidence audit. Contract 1.2 adds URL decoding, normalized target-family matching, and fail-closed display handling. P04–P06 test v2 against the same v0 baseline. P07–P10 remain unseen-output holdouts.

The root's grades are engineering judgments, not blinded independent ratings. Critical contamination flags affect eligibility separately from writing scores. The original authors' exact hidden sentences are not the lexical target.
