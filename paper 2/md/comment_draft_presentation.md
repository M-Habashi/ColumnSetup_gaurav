# Presenting comment-fix drafts in chat

Authoritative rule: [writing_guide.md](writing_guide.md) → **How to present a draft**. Comment interpretation: [dodo-writing-preferences.md](dodo-writing-preferences.md) → **Reading comments**.

## Do not present fixes this way in chat

Agents must **not** substitute any of the following for the required HTML track-changes page:

- **Sentence or phrase fragments** — only the words around the edit, without the rest of the paragraph.
- **Markdown Before/After blocks** — separate “Before” and “After” prose with no `<ins>` / `<del>` markup and no click-to-toggle.
- **Bold-only diffs** — e.g. `**true stability margin**` instead of tracked insert/delete styling.
- **Comment mapping tables** — rows listing comment id, quote, author note, and proposed wording. Tables are for internal use only, not for author review.
- **Bullet lists of edits** without a rendered paragraph the author can read in manuscript typography.

The author reviews **full changed paragraphs** in **serif `.paper` styling**, with **red strikethrough deletions** (`#901500`) and **blue underlined insertions** (`#007CA8`), and a **double-click toggle** between tracked and clean text. The clean view hides only the red deletions. Insertions keep their blue styling so the new words stay visible (author, 2026-11-18). Keep one marked-up text per paragraph and switch views with CSS, never a second hand-copied clean span.

## Workflow: JSON comments (`writing/.agent/comments/v{N}.json`)

Each entry has `id`, `section`, `quote`, `prefix`, `suffix`, and `text` (author instruction).

1. **Load** the comment file for the manuscript version under review.
2. **Read each comment’s intent**, not only the highlight. Highlights are approximate: use `quote`, `prefix`, `suffix`, and `text` to locate the right words in the **full paragraph**.
3. **Open the current manuscript** (`writing/manuscript2_journal.html` or `writing/.agent/manuscript2_journal_versions.js`) and find the **entire paragraph** that must change.
4. **Draft the revised paragraph in full** (connected prose, same standards as any manuscript edit).
5. **Mark up one HTML block per changed paragraph** — if several comments affect the same paragraph, merge into **one** full paragraph with all `<ins>` / `<del>` in place.
6. **Build self-contained HTML** using the skeleton below.
7. **Publish in chat** with T3 **`html_render`** so the author gets a clickable page in the thread. Render the paragraph before and the paragraph after each changed paragraph as unchanged, greyed context (`<p class="context">`), and give the active review link from `writing/.agent/share_review.ps1` in the reply (author, 2026-11-18).
8. **Do not** edit `build_manuscript2_journal.py` or save a new manuscript version until the author **explicitly confirms** the draft in the thread.
9. If the author says **“no pipeline”**, skip [connected_paragraphs.md](connected_paragraphs.md); still present fixes as full-paragraph HTML track changes, not markdown diffs.

## Minimal HTML skeleton (copy-paste)

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Comment draft — Paper 2</title>
<style>
  /* Match review-app paper.css; inherit T3 thread background (do not set body background). */
  :root {
    --ins: #007ca8;
    --del: #901500;
    --paper-ink: var(--foreground);
  }
  @media (prefers-color-scheme: dark) {
    :root { --ins: #5cc3e6; --del: #ef7b6a; }
  }
  html, body { margin: 0; color: var(--foreground); }
  body { padding: 16px 20px 32px; }
  .paper {
    font-family: "STIX Two Text", Cambria, "Times New Roman", serif;
    font-size: 10pt;
    line-height: 1.45;
    max-width: 42em;
    color: var(--paper-ink);
  }
  .paper p { margin: 0 0 6pt; text-align: justify; hyphens: auto; cursor: pointer; }
  .paper h2 { font-size: 11pt; font-weight: 700; margin: 14pt 0 6pt; color: var(--foreground); }
  .paper .meta {
    font: 9pt/1.4 var(--font-sans, system-ui, sans-serif);
    color: var(--muted-foreground);
    margin-bottom: 14px;
    text-align: left;
    cursor: default;
  }
  .paper ins { color: var(--ins); text-decoration: underline; text-decoration-thickness: 1px; }
  .paper del { color: var(--del); text-decoration: line-through; }
  .paper .clean del { display: none; }
  button {
    font: 14px var(--font-sans, system-ui, sans-serif);
    margin-bottom: 12px;
    padding: 6px 10px;
    color: var(--foreground);
    background: var(--secondary, #eee);
    border: 1px solid var(--border, #ccc);
    border-radius: var(--radius, 6px);
  }
</style>
</head>
<body>
<button type="button" onclick="document.querySelectorAll('.paper p[data-toggle]').forEach(p=>p.classList.toggle('clean'))">Toggle all: tracked / clean</button>
<div class="paper">
<p class="meta">v196 comment draft — double-click a paragraph to toggle tracked / clean.</p>
<p data-toggle>…full paragraph with <del>removed</del><ins>added</ins>…</p>
</div>
<script>
document.querySelectorAll('.paper p[data-toggle]').forEach(p => p.addEventListener('dblclick', () => {
  p.classList.toggle('clean');
  window.getSelection().removeAllRanges();
}));
</script>
</body>
</html>
```

## Worked example (single-word comment)

**Comment:** “Stability margin” on “margin” after “true ”.

One full Section 4 opening paragraph; only the first “true margin” changes:

```html
<p data-toggle>In the calibration of Section 3.2, it is shown that the proposed framework is able to keep the true <del>margin</del><ins>stability margin</ins> near or above the target. …rest of paragraph unchanged…</p>
```

Embed inside the skeleton and pass the complete document to **`html_render`**. In chat, add a short note (version, section); do not replace the HTML with a comment table.

## Dark mode and overlapping words

- **Never set `background` or fixed `color: #111` on `html`/`body`.** T3 uses a dark thread background on mobile; fixed dark text makes unchanged words invisible. Always set paragraph text to `var(--foreground)` / `--paper-ink`, with `--ins` / `--del` only on `<ins>` / `<del>`.
- **Avoid stacked delete+insert on the same word** when a shorter markup works. Example: `the test implementation` → `the implementation procedure` as `the <del>test </del>implementation<ins> procedure</ins>`, not `<del>test implementation</del><ins>implementation procedure</ins>`.
