# Group C paper acquisition

Acquisition completed 2026-11-03 for reserved IDs P08, P09 and P10. Three complete PDFs and corresponding complete PDF text extractions acquired. All three have Shirley Dyke as coauthor. No files under main, manuscripts or existing writing guides were edited. No subagents were started.

| ID | Acquired paper | Published year | Saved version | Pages | Full text |
| --- | --- | --- | --- | --- | --- |
| P08 | Benchmark control problem for real-time hybrid simulation | 2020 | Author preprint dated February 6, 2019, from official MECHS companion-code archive | 40 | Complete |
| P09 | Hybrid simulation with multiple actuators: A state-of-the-art review | 2023 | Line-numbered author manuscript from NSF Public Access Repository | 48 | Complete |
| P10 | Investigation of Hybrid Simulation With Model Updating Compared to an Experimental Shake Table Test | 2020 | Frontiers publisher version of record | 14 | Complete |

Each ID folder contains original.pdf, fulltext.txt, source.md and metadata.json, plus Scite evidence and rendered verification pages. Metadata lists complete author order, DOI, acquired version, exact download source, acquisition date, page count, SHA-256, text character count and verified section coverage.

## P08

Scite search_literature verified metadata, and read_fulltext returned zero characters with contentDenied=true (source omitted). Publisher/LibKey access did not provide a downloadable full text. The official DesignSafe MECHS benchmark page links the [MECHS-RCN/BENCHMARKS repository](https://github.com/MECHS-RCN/BENCHMARKS). Its [companion ZIP](https://raw.githubusercontent.com/MECHS-RCN/BENCHMARKS/master/RTHS%20code%20RT%20V23.zip) contains Benchmark_Control_Problem_for_Real_time_Hybrid_Simulation_Updated_V23.pdf.

Saved the original PDF bytes from that ZIP member. Verified opening/authors/abstract, Introduction, reference model, benchmark definition, virtual RTHS, example implementation, Closure and references [1]-[78]. All 40 pages were extracted. This preprint differs from the final journal version, whose publisher page lists 79 references, so its status is explicit in metadata.

## P09

Review explicitly permitted by the assignment. Scite returned no readable text with contentDenied=true (source omitted). Elsevier's PDF request returned HTTP 403. USM, Illinois and Purdue records confirmed metadata but did not supply a usable PDF link. Undermind reported PDF unavailable.

The canonical NSF PDF request initially failed with connection errors/502. The public repository URL [ending /pdf](https://par.nsf.gov/servlets/purl/10402747/pdf) succeeded. Trailing-slash and query variants also returned the same 3,677,286-byte PDF. The 48-page manuscript contains title/authors/abstract, contents, Introduction, framework, structural devices, maHS, maRTHS, challenges, concluding remarks and references [1]-[153]. All pages were extracted. Acceptance stage is not stated in the file and is not invented.

## P10 and unavailable original candidate

The original priority paper, Maghareh, Dyke and Silva (2020), DOI 10.1002/eqe.3260, could not be acquired as complete full text. Scite read_fulltext explicitly returned source=abstract, contentDenied=true, 1,039 characters. This abstract was not saved as fulltext.txt. Wiley PDF returned HTTP 403, LibKey returned an HTML speedbump/access page, and author/Purdue searches found no complete journal manuscript. OpenAlex reported closed access with no repository full text. Undermind also reported PDF unavailable. The 2017 conference abstract and thesis were excluded. Details are retained in P10/unavailable_original.md and unavailable_original_scite.json.

P10 therefore uses the exclusively assigned fallback, DOI 10.3389/fbuil.2020.00103, downloaded from the [official Frontiers PDF URL](https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2020.00103/pdf). Scite source=fulltext and contentDenied=false. All five character pages were read (0, 8000, 16000, 24000, 32000), total 34,120 characters, final hasMore=false. Scite's indexed body omits some equations/references, so fulltext.txt was extracted from all 14 PDF pages instead. Verified opening, Introduction, formulation, experimental setup/models, performance assessment, Conclusion and References. Publisher names are Ge Ou, Ge Yang, Shirley Dyke and Bin Wu.

This is a structural hybrid-simulation/model-updating benchmark, not evidence that the particular experiments meet hard real-time timing requirements.

## Editorial notices and validation

Scite search_literature was checked for all acquired articles and the unavailable original. No editorialNotices field or notices were returned for these records. Empty metadata arrays record that response, not an independently established absence of corrections.

PDF signatures and page counts passed. Every page produced extracted text. Opening, conclusion and final-reference pages were rendered and visually inspected. original.pdf remains the authority for equations, figures, tables and formatting.

## References

Silva, C. E., Gomez, D., Maghareh, A., Dyke, S. J., & Spencer, B. F., Jr. (2020). Benchmark control problem for real-time hybrid simulation. Mechanical Systems and Signal Processing, 135, 106381. https://doi.org/10.1016/j.ymssp.2019.106381

Najafi, A., Fermandois, G. A., Dyke, S. J., & Spencer, B. F., Jr. (2023). Hybrid simulation with multiple actuators: A state-of-the-art review. Engineering Structures, 276, 115284. https://doi.org/10.1016/j.engstruct.2022.115284

Ou, G., Yang, G., Dyke, S., & Wu, B. (2020). Investigation of Hybrid Simulation With Model Updating Compared to an Experimental Shake Table Test. Frontiers in Built Environment, 6, 103. https://doi.org/10.3389/fbuil.2020.00103

Maghareh, A., Dyke, S. J., & Silva, C. E. (2020). A Self-tuning Robust Control System for nonlinear real-time hybrid simulation. Earthquake Engineering & Structural Dynamics, 49(7), 695-715. https://doi.org/10.1002/eqe.3260 (Not acquired. Replaced within P10.)

