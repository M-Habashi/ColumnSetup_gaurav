# Video review criteria

Each criterion is scored 1–5. The video is accepted when A is 5 and every other criterion is at least 4.

| # | Criterion | What 5 looks like |
|---|---|---|
| A | **Scientific accuracy (gate)** | Block diagram matches Paper 1 Figs. 1–2: two closed loops (numerical substructure loop; outer controller loop inside H_cl, which contains outer controller, actuator and specimen). Every curve, bar and number comes from the study data. Labels are right: Lead (C1), Lead + notch (C2), initial, damaged. Claims match the results (same initial delay about 31 ms, C1 diverges, C2 stays stable, NCF values). Project terms: hybrid simulation, numerical substructure, outer controller loop, initial (not healthy). No "first" or "never" claims. |
| B | **Story** | One message per scene, in order: setup → problem → consequence → idea → compensated loop → result. No why-a-notch or next-steps scenes for now. The advisor understands it with the sound off. |
| C | **Readability** | Captions of 12 words or fewer, at least 40 px tall at 1080p, on screen for at least 1.5 s plus 0.3 s per word. Axis labels and values readable. Nothing overlaps. |
| D | **Motion** | Calm pacing, smooth eased transitions (0.6–1.2 s), no jitter or flicker. Motion reveals meaning (lines draw on, curves morph, bars grow). Only one thing moves for attention at a time. |
| E | **Visual design** | Dark theme throughout. C1 red, C2 blue, desired displacement light dashed, initial solid, damaged dashed. Consistent fonts, aligned layout, safe margins, subtle grids. |
| F | **Audio** | Quiet music bed with fade in and out. Sound effects synced to events (crack, divergence, notch, bars). Peaks below −1 dBFS, music under the effects, no clicks. |
| G | **Data visuals** | Bar charts for J1, J2, J3 and numerical substructure loop NCF, with values, a "diverged" mark and the 0.4 line. Transfer functions with peaks marked from data; no "damage band" anywhere (not a defined term). Bars start at initial values, then after a damage effect morph to damaged values with the initial bars kept as transparent ghosts. Time histories with a readable zoom. Side-by-side C1 | C2 scene: H_cl, then G, then G·H_cl, then damage morph, with delay and NCF readouts matching results_table.md. |
| H | **Technical** | 1920×1080, 30 or 60 fps, H.264 with AAC, about 60–100 s, under 100 MB, plays in a standard player. Rebuilt from a script in `writing_paper3/video/`. |
