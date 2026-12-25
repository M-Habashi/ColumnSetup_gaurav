# Edwin’s parallel review

Use [the round workflow](../WORKFLOW.md) for review and presentation. The following file locations and parallel editing instructions apply only to this fork.

- Resume from this folder’s comments.json. Use only Edwin’s items 5.1–5.12. Other authors are snapshots for context and progress. Never advance to a different author automatically.
- Run `python -X utf8 "../paper 2/.agent/worktree/tools/coauthor_review/progress_edwin.py"` from main. Render current.html or progress.html here. Log decisions in this folder’s response.md.
- Use Paper2_Manuscript_Edwin_Tracked.docx here for approved edits. Keep revisions and archive checkpoints locally. The immutable starting copy is in archive. Paths in the tracker for master and fork.base are relative to paper 2. Reviewer sources are relative to this folder.
- Leave the parent tracker, shared master, scripts, logs, renders and other authors’ work untouched. Put any new scripts in a separate Edwin directory under the Paper 2 worktree. Use independent figure outputs.
- Before integration compare this copy and the latest shared manuscript against the archived starting copy. Transfer approved Edwin changes only, preserving the other thread’s revisions. Reconcile overlaps such as 5.5 and Julian 3.7 on Figure 3, and 5.2 and Julian 3.5 on the indicator name. Never replace the shared manuscript or tracker with this snapshot.

## Abstract 5.1

Preserve Sharma’s and Dyke’s surviving edits verbatim throughout this review. Check both source reviews against every proposal before displaying or applying it, even when the reference draft already omits their wording. Make length cuts elsewhere. Ask Mohamed before changing any of their edits. Use drafts/5.1-reference-252.txt (252 words) as the reference for abstract previews. Keep the Word master unchanged until approval. Show the full proposed paragraph in a toggleable diff and flag any loss of their edits before applying. The [MSSP author guide](https://www.sciencedirect.com/journal/mechanical-systems-and-signal-processing/publish/guide-for-authors) sets a 250-word maximum. Count the body without the heading.

- Sharma’s six edits cover cost, plural limitations, components of the structural system, continuous exchange between the experiment and numerical model, post-installed anchors and concrete breakout.
- Dyke’s first-round notes require the single-actuator scope and the explanation of when tangent stiffness decreases and recovers. Preserve her surviving tracked wording including “by effectively” (restore “effectively” from R2, missing in the 252-word reference), “ensure the margin remains”, physical specimen, maintaining good tracking performance, amplification by a factor of about 2.4 and the entire earthquake record. Her original damage-or-failure sentence was removed during her first review. Leave it out.
- Edwin asks for the practical implication. Keep the limits of the experiment clear.

- Target 248 words. Preserve “show that”, “experimentally”, “proposed framework” and “posing a safety hazard for personnel and equipment”.

- Discard 248b. It rewrote Sharma’s continuous exchange clause. Keep “while having a continuous exchange of information between the experiment and the numerical model” verbatim.

- Mohamed allows dropping the proposed 5.1 closing sentence to protect the professors’ edits. This supersedes the instruction to keep both safety and reliability in a closing sentence.

## Comments in the same paragraph

When a paragraph has more than one written comment, show all of them together with one highlighted source paragraph and one combined diff, and decide on them in one step. Keep the separate IDs and record an outcome for each. This supersedes the parent workflow’s rule to review written comments individually. (Mohamed, December 24, 2026) Keep Edwin’s selected words highlighted in the visible paragraph, not inside a collapsed section.
