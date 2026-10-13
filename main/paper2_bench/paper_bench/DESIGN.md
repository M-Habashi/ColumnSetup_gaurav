# paper_bench design rationale

Subject: the Paper 2 eight-case OSI benchmark. Audience: the author, checking
whether each estimator variant tracks the true margin and where the loop goes
below 0.38. The page has one job: make every case, seed and method visually
checkable without averaging anything away.

## Pass 1 plan

- Color: background `#11110f`, foreground `#f3f0e8`, rule `#34332e`,
  UI accent brass `#C2A56A`, unsafe `#E07969`. Signal colors are semantic and
  fixed by the brief: estimate `#39BF5E`, lambda `#901500`, command `#AC6420`,
  measured `#007CA8`, true margin = theme foreground.
- Type: IBM Plex Sans for prose, IBM Plex Mono for values, IBM Plex Sans
  Condensed for dense case labels (falls back to system faces offline).
- Layout: compact heading, sticky scenario/method bar, a strip of eight case
  buttons above one 4x2 `scattergl` matrix, then a case workbench (four shared-x
  subplots plus controls), a metric table and a lazy displacement trace.
- Signature: the unsafe tape. Under every margin panel a band marks each
  interval where the true margin is below 0.38 after t = 5 s. The same mark
  carries the unsafe percentage in every case button.

## Critique and revision

- The first accent choice was green. That collides with the estimate trace, so
  the UI accent became brass and green is reserved for the estimate.
- A KPI tile row was considered for err/unsafe. It reads as a dashboard and
  averages across cases. Replaced by per-case values inside the case buttons
  and a per-case metric table.
- Numbered section markers are kept only in the article rail, where they
  encode reading order. Case numbers are real benchmark identifiers.
- A 60% reading column made the 2-column matrix too narrow. The viewer article
  lets `main` span the empty right column. Prose stays capped at 72ch.
- Comparison methods use the same hue with a dotted dash and lower alpha, so a
  colour never changes meaning between views.

## Second critique, after build

- Matrix panels shrank from 140 to 124 px and the column gutter widened, so
  four rows fit closer to one screen and right-column ticks cannot collide.
- Detail legend names were shortened to `method b̂`, `method b true`,
  `method λ`. The error trace toggles with its estimate.
- Fixed-λ cases keep their unsafe tape at half strength. Their true margin is
  the same for every method, so a full-strength tape would read as a method
  failure.
- The trace plot follows the detail zoom through `plotly_relayout` and reuses
  decoded signal files instead of refetching them.

## Build notes

- One WebGL context for the matrix, one for the case detail, one optional for
  the 256 Hz traces.
- `uirevision` keys on scenario, case and window. Changing the comparison
  method keeps the zoom. Window buttons and Reset zoom bump the key, so axes
  visibly reset. Legend state keys separately and survives updates.
- The matrix has fixed axes so a click always selects a case. Zoom lives in
  the case detail.
- No theme toggle: the scaffold does not provide one.
