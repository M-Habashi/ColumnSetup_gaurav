# Paper 2 co-author review

Work with Mohamed in chat, one author at a time. The agent manages files, Word edits, review previews and the log. Resume from disk even after a provider change. Do not restart the round or infer approval from a prior summary.

## Resume and show progress on every review prompt

1. Follow the project instructions and read [Paper 2 context](../../md/paper2.md). Use [comments.json](comments.json) for the current ID, source, related items, decisions and master filename. [response.md](response.md) holds the narrative record. If the files disagree with the manuscript, reconcile them before advancing.
2. From the repository's main directory run the following command. Add `--list` for the active queue. It uses only Python's standard library and prints the active item and absolute HTML path.

```powershell
python -X utf8 '..\paper 2\.agent\worktree\tools\coauthor_review\progress.py'
```

3. After any updates, show the two compact bars **once on every prompt in this review**, including discussion, status, skip and undo. In T3 pass the printed absolute path to `html_preview`, then `html_render` with the same path and preview contentHeight (minimum 80). Use the title “Paper 2 review”. For a proposal use [current.html](current.html) instead when it contains the correct draft, as it already includes both bars. No server is needed. If rendering is unavailable, show the two counts in chat and link the generated file. Never paste the script or HTML into the conversation.
4. Review up to five decisions for the current author, starting at the focus. Show each recommendation and continue while it is to apply directly. Include the first item needing discussion, then stop. Stop at five or the end of this author, whichever comes first. Showing an item leaves it open until approved. Set each reviewed item’s `suggestion` and `direct` (true for direct application, false for discussion) before running progress.py. Show the reviewer’s exact comment or source markup first (original.py ID). Always show a diff for every proposed change before the brief orange suggestion. Use the current master’s accepted text and show the full affected paragraph. Set proposals to a list of objects with location, paragraph and edits (ordered [old, new] pairs with unique anchors, including surrounding text for insertions). For equations, figures or complex markup use proposed_html pointing to a relative HTML fragment with before and after markup. If the original tracked edit exactly matches the recommendation, set as_shown to true and show that diff once. Use no_change only when recommending no edit. Preserve reviewer wording unless there is a substantive issue. Wait for approval before editing Word.

Use soft gray 13 px review text, matching the orange suggestion in size. Show separate manuscript locations with numbered headings and a divider, even when they belong to one decision. Regenerate the source fragment with original.py if an older preview lacks these labels.

For every written comment show the full paragraph from the reviewer’s version. The renderer highlights the exact Word selection in gold and its sentence in pale gold. Set comment_location to the section or caption. For PDF or email comments and missing Word ranges, add passages as a list of objects with paragraph and focus (a unique verbatim substring). Verify the source and distinguish inferred context from the actual selection. For a figure or equation show the marked original as well. Keep any proposed diff separate.

Group each reviewer’s tracked edits in the same paragraph into one decision. Include a linked bibliography entry with its citation. Preserve the earliest open ID, list merged IDs in `aliases`, pool their `changes` and related IDs, and use `display` for the combined label. Regenerate the group with `original.py ID`. Previously approved edits stay closed and appear as ordinary context. Approval applies to the entire visible group. Review written comments individually unless Mohamed directs otherwise.

The first bar counts authors whose items are all closed. The second counts closed items for the active author. Closed means `applied`, `addressed` (already covered or resolved without an edit), or `declined`. Open means `pending`, `discussing` or `deferred`. Percentages reflect decisions, so opening the first item leaves the second bar at zero. One decision may cover several Word marks.

## Order and sources

The original is the frozen [December 14 Word file](sent/Gomaa_StabilityDrivenHS_Manuscript.docx). Keep every file in sent and received unchanged. Consult the source named for each author. Grouped revision IDs refer to that file only. Keep IDs stable as strings, including 4.10.

1. Akanshu Sharma, already resolved in REV2. Keep his markup and Mohamed's grammar corrections.
2. Gaurav Chobe, compare AS_GC with AS. Extract only Chobe's revisions and comment.
3. Julian Calonge, numbered comments in the December 18 email.
4. Juan Nicolas Villamizar, compare AS_GC_NV with AS_GC. Use only his new material.
5. Edwin Patino, independent Word comments on his copy.
6. Motahareh Mirfarah **last**. Use the December 17 corrected PDF. The December 15 PDF lacks ink. The 70 topic labels are a provisional visual index across 33 marked pages. Read the actual handwritten text and surrounding manuscript on each page, including symbols, arrows and underlines. Split or add items if needed without renumbering existing IDs. Confirm coverage before closing each page.

Johnny Condori Uribe is outside the counts until a review arrives. If it arrives, assign a fresh prefix and place it before Motahareh in the authors array. The list order controls the queue. Preserve earlier IDs. The final consistency check is separate.

Match older edits by author, wording, section, and surrounding text against the current master. Word IDs can change across files. Never replace the master with a returned copy. For tracked pictures inspect both deletion and insertion and their actual media. Resolve overlapping requests once, link both IDs and check each request before crediting it. Bring conflicting recommendations to Mohamed.

## Decisions and tracked changes

- **Continue** resumes the focused item. **Next** advances to the next open item, keeping any unapproved item open. **Skip** defers it. **Rewrite** only revises the proposal. **Status** shows progress. **Reject** records a decline. **Apply** saves the approved change. **Apply and next** also opens the next decision. **Undo ID** reverses that change alone, reopens it, and rechecks linked decisions. “Apply this one” approves the focused decision. “Apply all shown” approves the displayed batch. Revisit deferred items before closing an author.
- Follow the writing guides, the [connected-paragraph pipeline](../../md/connected_paragraphs.md) only when Mohamed asks for it, and [draft presentation rules](../../md/comment_draft_presentation.md). Keep the full paragraph and double-click toggle for the reviewer’s diff. Keep the orange recommendation separate from the diff. Legacy draft files are historical only. Never expose a private review archive publicly.
- Use the single cumulative Word master. Start a new revision on the first approved edit for each author, archive the previous revision unchanged under paper 2/archive after verifying the successor, then update that same working revision through the author's remaining items. Preserve the native revisions, attribution where possible, equation objects, figures, styles, fields, footnote links and numbering. Give original wording to its actual contributor and record who proposed any adapted text. Do not accept all changes in the master.
- Check the approved change in the saved file before marking it applied. Record the ID, reason, location, version and related IDs in the response log. If the edit is already present, document the evidence. Check individual decisions within each batch. Only close a group when all its parts have outcomes.
- The script can update the tracker and rebuild both views in one call. Append options to the command above. `--focus 2.2` opens a decision. `--record 2.1 deferred "Verify title" --focus 2.2` records a deferral and advances. `--master Paper2_Manuscript_REV3.docx` selects an existing new master and can be combined with `--record ID STATUS "Decision and location"`. These options update the tracker only. Log decisions in response.md too. Scripts belong in the Paper 2 worktree. Never regenerate the index from scratch over saved decisions.

## Finish

Resolve outstanding decisions. Check terminology, citations, numbering, layout, figures, equations and author affiliations. Produce Paper2_Manuscript_FINAL_Tracked.docx, Paper2_Manuscript_FINAL_Clean.docx and Coauthor_Response.pdf. On disposable copies verify that accepting changes matches the clean document and rejecting them recovers the sent baseline, including images and notes. Report any discrepancy. Sending or submission requires an explicit request.

