# P5 d-ms4: EPA MS4 annual reports, District 3 towns (data only)

Source: EPA Region 1 public annual reports under the 2016 Massachusetts small MS4 general permit (one PDF per town and permit year,
AR19-AR25; permit year ends 30 June). Fetched by `proto/ms4_fetch.py` (workflow `ms4_fetch.yml`, GitHub run 47663071739, 6 Dec 2026).

- 403 reports for 61 of the 73 District 3 towns (`INDEX.json`; PDF text gzipped in `text/`).
- No report found for 12 towns: Ashburnham, Ashby, Berlin, Bolton, Brookfield, East Brookfield, Harvard, Hubbardston, North Brookfield,
  Oakham, Princeton, Worcester (Worcester holds its own individual MS4 permit; the small towns are likely not designated or waived; not checked).
- 69 reports are scanned images with no text (OCR would be needed); some use a different template wording.
- Template counts parsed from the text (`values_from_text`): catch basins inspected / cleaned / total, material removed, outfalls
  screened, percent screened. Catch basins cleaned and total parsed in 123 reports from 57 towns; `catch_basin_summary.json` gives each
  town's mean share cleaned per year (median 0.74; values above 1 mean repeat cleaning or a mis-parse, not checked by hand).
- Outfall maps are not in the PDFs (towns attach or link them); not fetched.

No model use here. Clogging enters only under P2 (SWMM_PLAN Amendment 2) and its pre-registered test.
