# Agent Instructions

## Package Management

- For JavaScript/Node package installs, use `pnpm` instead of `npm`.

## Working Scope

- Work inside `C:\Users\Victus\Desktop\folder_working\a purdue\aa reasearch\Gaurav Setup\ColumnSetup_gaurav\main` unless the task explicitly requires the repository root.
- Ask the user before running commands outside `main`. Git operations and reading/updating repository-level instruction files are allowed from the repository root without asking.
- Treat `master` as the main branch for this repository.
- When running repository-level Git checks such as `git diff --check`, run them from the `ColumnSetup_gaurav` repository root.
- When a PowerShell command runs from the repository root, address project files as `main\...`.

## Always-On Project Rules

- When the user asks to commit and push, do not run unit tests or other validation checks. Review the diff only to choose a proper commit message, then commit the full requested worktree and push it.
- For plots, use this color guidance: desired displacement uses black with a thick dashed line, command displacement uses Copperwood `#AC6420`, measured displacement uses blue `#007CA8`, and force uses purple `#74058A`. Other available palette colors are green `#39BF5E` and red `#901500`.
- Always try to keep each signal's plot color and line style consistent across the repository. Before plotting a signal, search for existing plots of that signal and reuse their established styling; for example, reuse the existing `fm` force color and solid/dashed style when adding another `fm` plot.
- Do not run physical Speedgoat/actuator workflows for discussion-only prompts unless the user explicitly requests it.
- Minimize code changes and prefer compact, direct code.
- Do not add unnecessary verification, error handling, or edge-case studies. Assume the user is an engineer who can handle default MATLAB errors.
- Use built-in functions when available unless a custom implementation is clearly faster, cleaner, or easier to understand.
- Simpler solutions are better solutions.
- Saved test MAT files should store one top-level `result` struct. To convert old top-level-variable test result files, run `convert_saved_result_to_struct` from `main`; it scans `saved_results/tests/**/*.mat` and rewrites old files in the new struct format.
- Public web pages (the RTHS report, SP3 video player, and SP3 3D replay at https://rths-viewer.vercel.app) live in the separate `lab_sites` repo (https://github.com/M-Habashi/lab_sites, local `C:\Users\Victus\Desktop\folder_working\d_ai\lab_sites`); edit them there, and pushing to its `main` deploys them. This repo keeps only the MATLAB exporters in `main\saved_results\tests\reports`, which write into `lab_sites\site\data`.
- MATLAB utilities under `main\helpers\utils` need three `fileparts` calls from `mfilename('fullpath')` to resolve the `main` project folder.

## RTHS Plot Notation

- `dm`: measured actuator displacement response from the experiment at the interface/control point, approximately the zero-moment point around mid-column.
- `dc`: controller command displacement saved from `logsout`.
- `fm`: measured force.
- `num FEM`: numerical substructure FEM without the experimental column; measured feedback force `fm` is used to step this model forward.
- `full FEM` or `reference FEM`: complete FEM model driven by the same ground excitation `a_g`.
- `x1_r`: full/reference FEM floor 1 response.
- `x1_n`: numerical-substructure FEM floor 1 response.
- `x2_r`: full/reference FEM floor 2 response.
- `x2_n`: numerical-substructure FEM floor 2 response.
- `x3_r`: full/reference FEM floor 3 response.
- `x3_n`: numerical-substructure FEM floor 3 response.
- `d_r`: full/reference FEM response at the interface/control point.
- `d_n` or `dd`: numerical-substructure interface/control-point displacement command.

## Paper 2 writing context

- For Paper 2 co-author review prompts, including terse replies like “apply”
  or “next”, follow `paper 2/submittals/03_Coauthors_R1_2026-12-14/WORKFLOW.md`.
  Resume from comments.json, keep the cumulative Word revisions, and render
  both scripted progress bars once per review reply. Keep Mirfarah last.

- The writing guides are in `paper 2/md/`: `paper2.md` (Paper 2 context,
  system, notation, wording), `paper1.md` (Paper 1 findings and vocabulary),
  `writing_guide.md` (prose, citation, and review rules),
  `comment_draft_presentation.md` (HTML track-changes drafts in chat for
  comment fixes), and `dodo-writing-preferences.md` (preferences learned from
  the author's comments).
- When a prompt concerns Paper 2, its research question, literature,
  manuscript, equations, figures, tables, results interpretation, citations,
  reviews, or submission, read `paper 2/md/paper2.md` before acting. Before
  drafting or reviewing manuscript prose, also read `paper1.md`,
  `writing_guide.md`, and `dodo-writing-preferences.md`. Follow the purpose
  section of `dodo-writing-preferences.md` and record new preferences there.
- For Paper 2 manuscript edits, draft small fixes directly. For anything
  larger, discuss it with the author before drafting. Run the pipeline in
  `paper 2/md/connected_paragraphs.md` only when the author asks for it.
- Do not read them for unrelated MATLAB, Simulink, coding, or general project
  prompts unless the user connects the task to Paper 2.
- While working on Paper 2, do not change any code under `main/`. Do all
  Paper 2 coding (reruns, new scenarios, figure scripts) in a Git worktree
  located inside the paper folder at `paper 2/.agent/worktree/`.
- Treat `paper2.md` as paper-specific context. Keep computational truth
  in the relevant files under `main/` and verify paper claims against those
  sources.
- For generic requests about the OSI HTML, SOL-OSI HTML, "the HTML," or the
  main OSI page, use the primary/main simplified page at
  `C:\Users\Victus\Desktop\folder_working\a purdue\aa reasearch\Gaurav Setup\ColumnSetup_gaurav\main\docs\Sol_osi\index.html`
  and provide its full path.
- Use the production/live implementation page at
  `C:\Users\Victus\Desktop\folder_working\a purdue\aa reasearch\Gaurav Setup\ColumnSetup_gaurav\main\docs\fable\Sol_osi\index.html`
  only when the user explicitly asks for the production, live, or
  implementation version.

## Deferred Detailed Instructions

- Load `docs/MATLAB_MCP_TOOLING.md` only immediately before doing work that involves MATLAB, Simulink, Speedgoat/SLRT, SAP/FEM workflows, MCP tool execution, browser recovery, GitHub CLI work, or recovery from a recurring command/tool failure.
- Do not load `docs/MATLAB_MCP_TOOLING.md` for planning-only, discussion-only, or general code-reading prompts.
- If a MATLAB/Simulink task reaches implementation or verification, read `docs/MATLAB_MCP_TOOLING.md` before running MATLAB, Simulink, Speedgoat, SLRT, or related MCP tools.
- If a tool/command fails in a way that might match a known workspace issue, read `docs/MATLAB_MCP_TOOLING.md` before retrying.
