# Paper instructions

- Do not use Computer Use unless the user explicitly requests it.
- The simulation and plotting source is `../../../modified BM of V23/scripted`; use MATLAB's CLI (`matlab -batch`) by default, and run `habashi` for available commands.
- Treat the root DOCX as the manuscript and `figures/figure_manifest.csv` as the figure-numbering and provenance source of truth.
- Treat `figures/` as protected final output. Never export or overwrite it from development commands without an explicit user request after the figure is final.
- Keep semantic PNG names stable; change numbers only in the manifest/generated TIFF names, then run `scripts/build_figures.bat` and `scripts/validate_submission.py`.
- Keep every paper figure on the established manuscript style: 6.27-inch width, Times New Roman at 9 pt, the shared paper color palette and line weights, and tight content bounds. Export from MATLAB with `exportgraphics`, an explicit physical width, and `Padding=0` (800 dpi for raster PNG); never crop or trim exported image pixels manually.
- Use Word `SEQ` captions and `REF` cross-references; update fields with `Ctrl+A`, `F9` after figure changes.
- Never include `~$*`, `~WR*`, `.tmp`, preview, or other working files in the final submission package.
