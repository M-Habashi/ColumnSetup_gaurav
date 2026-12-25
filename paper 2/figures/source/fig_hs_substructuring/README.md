# Figure 8 source: substructuring of the three-story frame

Everything needed to edit Paper 2 Figure 8 (`writing/figures/fig_hs_substructuring.svg`).

- `make_fig8.py`: draws the frame as vector SVG (SI dimensions, legend: black numerical, blue physical substructure) and embeds the render inset. Run `python make_fig8.py`. It writes `../../fig_hs_substructuring.svg` and preview files in `output/`.
- `build_setup_render.py`: parametric Blender 4.5 script for the experimental setup render (dimensions as named constants at the top). Run `"C:\Program Files\Blender Foundation\Blender 4.5\blender.exe" -b --python build_setup_render.py`. It writes the renders to `output/`.
- `output/setup_blue.blend`: the editable Blender scene.
- `output/setup_blue_transparent.png` and `output/setup_blue_white.png`: final renders at 6000 x 4000 px. `make_fig8.py` uses the transparent one.
- `README_render.md`: render settings, guessed geometry and change history from the modeling agent (Astra, 2026-11-04).

The render was modeled from Gaurav's renders and photos of the setup in "Hybrid Simulation for Column Foundation Joint.pptx" and "Update on Testing.pptx" (aaa paper2/gaurav ppt).
