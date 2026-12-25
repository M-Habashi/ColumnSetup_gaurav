# Project instructions

- Do not use Computer Use unless the user explicitly requests it.
- Run MATLAB scripts through the CLI (`matlab -batch`) by default; opening a new MATLAB instance is allowed. Set MATLAB's current folder to `scripted` before running commands.
- Treat `scripted/` as the current simulation and plotting source. Run `habashi` to list supported commands.
- The paper workspace is `../writing/submit/Paper Submit 02`; follow its `AGENTS.md` and figure manifest for paper-facing outputs.
- Never let development commands export or overwrite files in the paper's `figures/` folder. Paper export requires an explicit user request after the figure is final.
- Do not edit generated files in `Results/` or paper TIFFs by hand; regenerate them from their scripts and manifest.
- Keep every paper figure on the established manuscript style: 6.27-inch width, Times New Roman at 9 pt, the shared paper color palette and line weights, and tight content bounds. Export from MATLAB with `exportgraphics`, an explicit physical width, and `Padding=0` (800 dpi for raster PNG); never crop or trim exported image pixels manually.
- Use `pnpm`, not `npm`, for JavaScript packages.
