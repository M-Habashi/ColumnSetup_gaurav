# Submission checklist

## Manuscript

- [ ] Close Word or exclude all `~$*`, `~WR*`, and `.tmp` files from the final package.
- [ ] Accept or intentionally retain tracked changes and comments.
- [ ] Standardize figure-caption punctuation and caption styles.
- [ ] In Word, press `Ctrl+A`, then `F9`, and save to update captions and cross-references.
- [ ] Confirm there are no `Error! Reference source not found.` messages.
- [ ] Render the final DOCX and inspect every page.

## Figures

- [ ] Resolve every non-`ready` row in `figures/figure_manifest.csv`.
- [ ] Confirm the stable PNG for every figure is the intended final revision.
- [ ] Run `scripts/build_figures.bat`.
- [ ] Run `python scripts/validate_submission.py --strict` after closing Word.
- [ ] Visually inspect the generated TIFFs, especially small text, line styles, and subplot labels.
- [ ] Confirm figure numbers and captions match the manuscript.

## Final package

- [ ] Include only the journal-required manuscript, figures, tables, cover letter, and supplementary files.
- [ ] Exclude working files, source scripts, temporary files, Markdown exports, and web-preview folders unless explicitly required.
- [ ] Record the submission date and retain a frozen copy of the exact uploaded package.
