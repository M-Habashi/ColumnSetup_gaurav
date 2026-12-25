# RTHS report data export

The website (report, SP3 video player, SP3 3D replay) lives in the `lab_sites`
repo at `C:\Users\Victus\Desktop\folder_working\d_ai\lab_sites`. Serving,
deployment to https://rths-viewer.vercel.app and the Box download links are
documented there.

This folder keeps only the MATLAB exporters that read the saved test MAT files:

- `export_hysteresis_report_data` writes `lab_sites/site/data/tests/*.json` and
  `test-manifest.json`. It also replays each test's numerical FEM from the
  logged `fm` (`recompute_numerical_sub_response`) to add the base shear `vb`
  [N], the first-floor displacement `x1` [mm], and the `corr(d_n, dm)` replay
  check used by the Base shear article.
- `export_all_hysteresis_xlsx` writes the original XLSX files to `downloads/`
  (local only; they are published through Box).

The exporters never modify the source MAT files.
