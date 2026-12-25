# Figure workflow for Paper Submit 02

This folder is the authoritative working copy for the revised submission. `Paper Submit 01` is a historical reference only.

## Source of truth

- `figures/figure_manifest.csv` controls the current figure number, permanent figure ID, Word bookmark, filenames, width, DPI, source route, and review status.
- `figures/png/` contains the high-resolution source images used by the conversion build.
- `figures/tiff/` is generated. Do not edit TIFF files manually.
- `figures/source/` contains the editable MATLAB and SVG sources that were identifiable and practical to copy into the submission folder.

The semantic ID is permanent. The displayed figure number is allowed to change. For example, `fig_ncf_margin_bounds.png` remains stable even if its manifest number changes from 8 to 9.

Treat the entire paper `figures/` directory as protected final output. Development plotting commands must never write or overwrite files there. Export only after the user explicitly confirms that a figure is final; then register it in the manifest and rebuild the TIFF set.

## MATLAB export routes

Use the `export_route` and `source_file` columns in the manifest to select one of these routes.

### MATLAB directly to PNG

Use this route for raster-heavy figures or scripts that already call `exportgraphics` with a high resolution.

1. Open or reuse the MATLAB instance associated with the modified benchmark project.
2. Run the generator recorded in `source_file`. Some copied scripts still depend on functions or data in the full `modified BM of V23` project.
3. Check fonts, line widths, legends, axes, and subplot labels at the intended printed size.
4. Export at no less than the manifest DPI and at a width large enough to avoid upscaling. The current full-width target is 6.27 in at 800 dpi, or 5016 pixels.
5. Copy the accepted export to the exact stable filename in `figures/png/`.

### MATLAB to SVG, then Inkscape to PNG

Use this route when MATLAB produces a vector SVG or when final sizing and cropping need visual control.

1. Export from MATLAB with `exportgraphics(fig, output_file, 'ContentType', 'vector')`.
2. Open the SVG in Inkscape.
3. Confirm that mathematical symbols, Times New Roman text, legends, line styles, and subplot labels render correctly.
4. Set the page to the drawing or intended figure boundary. Remove unintended whitespace without cropping labels.
5. Export a PNG at the manifest width and DPI. For the current full-width settings, use 5016 pixels at 800 dpi.
6. Save it to the exact `png_file` listed in the manifest.

Inkscape is an export and visual-verification step; it is not the source of figure numbering.

## Build and validate TIFF figures

Install the pinned dependency once:

```powershell
python -m pip install -r requirements.txt
```

Build all TIFFs from the manifest:

```powershell
.\scripts\build_figures.bat
```

The build:

- validates unique, contiguous figure numbers and stable IDs;
- refuses to upscale a low-resolution source unless explicitly allowed;
- flattens transparency onto white and writes RGB TIFFs;
- uses LZW compression and the manifest DPI;
- removes obsolete generated TIFF files; and
- writes `figures/figure_build_report.csv` with dimensions and SHA-256 checksums.

Validate the completed figure set:

```powershell
python .\scripts\validate_submission.py
```

Use `--strict` only when all review statuses have been resolved and temporary Word files have been closed or removed from the final-package staging area.

## Adding, deleting, or renumbering a figure

1. Create a permanent semantic ID that describes the figure and does not contain its number.
2. Add or update the manifest row.
3. Renumber only the `number`, `word_bookmark`, and generated `tiff_file` fields as needed. Keep the semantic PNG filename stable.
4. Insert or update the figure and its Word caption using the `SEQ Figure` field.
5. Keep the Word bookmark attached to the caption number and use `REF` fields for every manuscript reference.
6. In Word, press `Ctrl+A`, then `F9`, and save.
7. Rebuild the TIFFs and run validation.
8. Render the manuscript and inspect every figure, caption, and reference before packaging.

## Current source notes

- Figures 2 and 6 were visually confirmed against the revised manuscript. Differences detected by raster comparison were caused by Word layout scaling/cropping rather than different figure content.
- Figures 1–3: editable diagram files were not located; preserve or recover them if available.
- Figures 11–14: the high-resolution PNGs are self-contained here, while their full simulation-generation dependencies remain in the main `modified BM of V23` project.
