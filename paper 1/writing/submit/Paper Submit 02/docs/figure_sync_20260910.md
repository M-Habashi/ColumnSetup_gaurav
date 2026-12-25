# Figure synchronization audit 2026-09-10

Compared the current (non-deleted) figures in SCHM_Main_Manuscript_Rev1.docx with the semantic PNG set, figure manifest, and generated TIFFs. Tracked deletions were excluded; tracked insertions were treated as the revised manuscript content. The manuscript contains 16 current figures.

Updated Figures 2, 7, and 11:

- Figure 2: restored the Outer Controller Loop label and manuscript feedback layout. Recovered the original editable mxfile from the old PNG metadata, preserved it in source/drawio, and reconstructed an editable SVG using the manuscript layout, Times New Roman at 9 pt, and the paper blue. Exported the SVG page at 6.27 inches and 800 dpi. The reconstructed diagram has small typography and geometry differences from Word's compressed image.
- Figure 7: recovered the edited MATLAB/Inkscape SVG from writing/media/bode_nyquist_ink.svg and restored the three Nyquist direction arrows shown in the manuscript. Preserved the plotted curves and GM/PM annotations. The vector export retains minor panel-spacing and line-weight differences from Word; it does not reproduce the black rendering artifact alongside the manuscript magnitude-axis label.
- Figure 11: replaced the outdated controller-margin image with the matching accepted high-resolution fig_habashi_ncf_margin.png. Preserved that original in figures/source/png and kept the stable final filename fig_controller_margin_vs_degradation.png. Independently ran the current scripted ncf analysis: switching boundary alpha = 0.45, theoretical instability alpha = 0.27485657453, with curves consistent with the manuscript. Preserved the current ncf.m source snapshot in figures/source/matlab.

The other 13 semantic PNGs were visually reviewed against the manuscript and left byte-for-byte unchanged. The final PNG folder now contains exactly the 16 manifest figures; the previously unregistered Figure 11 source is retained under source/png.

Rebuilt all 16 TIFFs with scripts/build_figures.bat. Verified the manifest filenames, exactly 16 PNGs and 16 TIFFs, source and output SHA-256 checksums, and every TIFF's decoded pixels against the manifest conversion of its PNG. The TIFFs are RGB, 5016 pixels wide, and 800 dpi (6.27 inches). No manuscript bitmap was enlarged to create a publication image; no exported pixels were cropped or trimmed.

scripts/validate_submission.py passed its figure checks. Its only warnings concern seven pre-existing temporary Word files in the submission root; those files were not changed or included in the figure folders.

Previous changed figures, the previous manifest, and the previous build report are preserved in old/figure_sync_20260910. Editable final SVGs are in figures/source/svg and can be re-exported with scripts/export_final_svg_figures.ps1 -OutputDirectory <target>, followed by the normal TIFF build.

Manuscript SHA-256 before and after synchronization:
9f0cf87107083894df6e50835e1937d602cc1717a596813a379cc807d85d63af

The DOCX was not edited.
