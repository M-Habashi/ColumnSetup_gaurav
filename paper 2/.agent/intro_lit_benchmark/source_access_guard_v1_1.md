# Shared source-access guard, contract 1.1

Added after every P02 arm encountered target introduction snippets. Applies equally to all three arms from P03 onward. Rhetorical candidate versions remain separate.

- Do not use broad topic queries in a web search that prints unfiltered results. Negative search terms alone did not prevent exposure.
- For Scite discovery, call tools through functions.exec and keep the raw response inside the code. Parse hits, discard the target DOI/title and post-cutoff works, then display only DOI, title, authors, year/date, access URL and editorial-notice metadata. Do not display abstracts, excerpts, citation statements or target records in discovery output.
- Use Scite date_to strictly before the target publication/cutoff date when discovering historical prior literature. Use the supplied discovery cutoff for this trial. Filter target DOI and exact title independently of date.
- Once a prior source is selected, verify its DOI is not the target, then read its original body. Scite read_fulltext must say source=fulltext. Abstract fallback is not a complete source. A title or DOI-specific web query may seek a lawful original if Scite fails. Where possible, filter returned web-result blocks containing the target title/DOI before displaying them. Do not follow citation-graph branches or generic related-work pages that expose current target text.
- Read prior_sources.md for the already-acquired eligible non-target originals. Use an exact original or authoritative author manuscript and preserve its version and test conditions. This source library helps verification, but does not oblige you to cite irrelevant papers.
- If any target introduction text is nevertheless displayed, record when, where and how much. Do not assert zero exposure. The parent may use the trial for writing assessment while excluding it from clean reconstruction comparisons.
- Do not accept a central method/gap comparison from a search snippet. When complete original support cannot be obtained, list the lead as unresolved and avoid unsupported specifics. Keep access-status notes in the audit rather than manuscript prose.
