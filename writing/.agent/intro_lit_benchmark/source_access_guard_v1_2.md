# Shared source-access guard, contract 1.2

Use with trial_task.md. This replaces contract 1.1 from P04 onward and applies identically to all arms. The scientific writing prompt is separate.

Read packet_metadata.json for target DOI/title, aliases, normalized identifier patterns and discovery cutoff. Use prior_sources.md for complete eligible non-target originals. Preserve historical and version boundaries.

## Filter before displaying
Call discovery tools inside functions.exec. Keep raw responses inside code. Never print a raw Scite discovery or web-search response. For Scite, parse hits and exclude the target family and post-cutoff works before returning metadata only: DOI, title, authors, date, access URL and editorial notices. Do not return discovery abstracts, excerpts or citation snippets.

Match target family against all relevant metadata and result text. URL-decode text repeatedly where valid, decode common HTML entities, normalize Unicode, lowercase, and remove punctuation/spacing for a second normalized match. Check the target DOI, full title, aliases and distinctive identifier patterns. Exact plain-title matching is insufficient: P03/A leaked a NASA copy whose title was URL-encoded under a generic heading.

For a web response, split identifiable results into blocks and inspect each block, including its decoded URL, before display. Withhold the entire block if it matches the target family. If the response is an unidentifiable generic blob, fail closed: display only safe source metadata or a note that it was withheld. A filter-status note must not quote the withheld text.

## Select prior sources before retrieving bodies
Use strict discovery date_to from packet_metadata.json. Do not run broad unfiltered topical web searches or citation-graph traversal. Select a prior DOI/title from filtered Scite metadata or the local index. Then retrieve its actual original. A DOI/title-specific web search can seek a lawful publisher full HTML/PDF, author repository, or authoritative archival original. Filter web results before displaying them. Prefer local originals and clean original PDFs over generic related-article pages.

Check an original body's DOI/title before display. If a current related-article sidebar or result introduces target text, withhold it. Do not open this target's PDF, fulltext or answer key. Authorized brief/body and later repair context are the permitted target material.

Scite read_fulltext must return source=fulltext to count as full body. Abstract fallback, citation proxies and snippets do not complete method/result verification. Verify central claims in the actual original section and record access failures. If an original article is embedded in an authoritative thesis, distinguish the article/version from the carrier and its summaries.

If target introduction text nevertheless appears, record the event and stage honestly. Do not claim clean reconstruction. Filtering is a practical precaution, not a technical guarantee of complete isolation.
