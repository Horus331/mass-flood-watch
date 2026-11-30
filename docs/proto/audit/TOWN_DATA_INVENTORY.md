# Town public data inventory, District 3 (v1–v3, 30 Nov 2026)

Brief: `claude/model_colab/2026-11-30_Prompt_Marlborough_Drainage_and_Storm_Tracking.md`, Part C.
- **Scope of v1:** storm-drain networks for the 13 priority towns, which is the gap the Marlborough reply exposed and the input the SWMM
  work needs.
- **Still to do:** flood reports and closures, hazard-plan hotspot lists, culvert condition, and the rest of the District. These come in
  v2 and v3.
- **Rules:**
  - Public sources only: no login, nothing behind forms. Viewer-only sources are marked as such.
  - Nothing goes into the model; each use needs its own pre-registered test.
  - Nobody is contacted. Draft requests are for Mo.
  - Towns that already replied are logged in `claude/research/2026-11-30_Data_Request_Replies.md`.

## Summary: drainage networks, priority towns

| Town | Public pipe network? | Source | Download or viewer | What it holds | Coverage, date | Use | Effort |
|---|---|---|---|---|---|---|---|
| **Marlborough** | **yes** | City GIS `Drainage_Data_Public_View` FeatureServer (services3.arcgis.com/bpeS3swje8g57sok) | **download** (downloaded 30 Nov, `data/drainage/marlborough/`) | 16,011 pipes (diameter 86 %, both inverts 26 %, manhole ids); 10,952 catch basins; manholes, outfalls, culverts, detention, "hydraulic vulnerability points" | whole city; edited 19 Nov 2026 | input (SWMM); vulnerability points = label candidate (meaning to confirm) | done |
| **Fitchburg** | **yes** | City DPW (owner `jguy_fitchburg`), ArcGIS Online: `FitchburgMA_DrainPipes_7_22_2026_ARCADIS` (layer 120), plus `_DrainManholes`, `_CatchBasins`, `_Outfalls`, `_Culverts`, `_Drain_Catchments` (services7.arcgis.com/tx9Uvjgzus1Kx8xQ) | **download** (public FeatureServer) | 7,763 pipes: diameter (H, W), up/down elevations, slope, up/down structure ids, material, install year, catchment, spatial confidence | city; edited 11 Aug 2026 (ARCADIS update) | **input (SWMM) and the best second town for a test** (Sept 2023 storm area; DPW request sent 30 Nov) | low |
| Worcester | **no (partial)** | City server gis.worcesterma.gov (ViewPoint): catch-basin buffers only; DPW catch basins behind it | viewer / derived layer only; pipes not public | catch-basin positions (indirect) | city | input after a request (city map data request form https://www.worcesterma.gov/online-maps/data-request.pdf) | request |
| Leominster | unknown (viewer) | City viewer (Tighe & Bond hosted) https://hosting.tighebond.com/leominsterma_public/Default.html | viewer only; layer list not readable without a browser | to check | city | to check in a browser | low |
| Lunenburg | viewer (CMRSWC member) | AxisGIS https://next.axisgis.com/LunenburgMA/ (tagged "stormwater outfall", "drainage basin") | viewer only | outfalls, drainage basins (per tags) | town | input after request | request |
| Westminster | viewer | MRPC mapper https://mrmapper.mrpc.org/webapps/v2.27/westminster-public/ | viewer only (MRPC server did not answer) | to check | town | to check | low |
| Framingham | not found public | MS4 reports only (https://framinghamma.gov/1133/Stormwater) | — | — | — | request (CMRSWC member) | request |
| Hudson | not found public | Stormwater Division pages, SWMP update 2021 | — | — | — | request (Hudson DPW request sent 30 Nov; Town Engineer is a WPI alum, Prof. Albano) | request |
| Northbridge | not found public | EPA MS4 annual reports; a public-input BMP map by a third party | — | — | — | request (CMRSWC member) | request |
| Bellingham | not found public | EPA MS4 annual reports; a Tighe & Bond "JunctionManholes_all" layer whose extent covers the town (owner SCSwartwout; coverage to confirm) | download (that layer) | junction manholes only | to confirm | weak input | low |
| Sterling | CMRSWC (PeopleGIS, password) | — | not public | — | — | request via CMRSWC | request |
| Lancaster | not found yet | — | — | — | — | v2 | — |
| Princeton | not found yet | — | — | — | — | v2 | — |

### Regional and state sources
- **Central Massachusetts Regional Stormwater Coalition (30 towns, incl. Fitchburg, Framingham, Lunenburg, Marlborough, Northbridge,
  Sterling):** town dashboards on PeopleGIS, password-protected (https://www.centralmastormwater.org/208/Mapping-GIS). **Not public.**
  One request to the coalition could cover about 30 towns.
- **MassDOT Stormwater Asset Database** (public domain):
  - District 3: 28,936 inlets and 20,331 manholes.
  - Only 331 conveyance lines in the District 3 solver box.
  - Use: state-road inlets and manholes. MassDOT has almost no mapped pipes.
- **EPA Region 1 MS4 annual reports** (every town, PDFs, e.g. https://www3.epa.gov/region1/npdes/stormwater/ma/reports/2025/Framingham_MA_AR25.pdf).
  They state each town's storm-sewer mapping progress, which tells us which towns have a map worth requesting.

## Top sources so far, by value to the model
1. **Fitchburg drain network** (public, inverts, connectivity, catchments; Sept 2023 storm area): the drainage *test* town.
2. **Marlborough drain network** (public, downloaded): the drainage *development* town.
3. **CMRSWC member maps** (30 towns, one request).
4. **MassDOT inlets and manholes** (public domain; state roads).
5. **Worcester DPW drainage** (largest city, most held-out sites; request).
6. EPA MS4 annual reports: mapping status per town.

The label, hotspot and condition sources come in v2.

## Draft requests for Mo (not sent; Mo decides)

**A. CMRSWC (one request for the member towns' storm-sewer maps).**
- Mo may first ask Prof. Mathisen, since Mo is his TA and WROC works with the coalition.

> Subject: Request: storm sewer GIS data for research on road flooding (WPI)
>
> Dear Coalition staff,
> I am a PhD student at WPI (Civil, Environmental and Architectural Engineering; advisors Profs. Tao, Albano and Graff) working on a
> model that predicts which road segments flood during flash floods in central Massachusetts. Storm-drain capacity is the main missing
> piece of the model, and the coalition's member communities have mapped their systems. Would the coalition, or the member towns, be
> willing to share the storm-sewer layers (pipes with size and inverts where available, catch basins, manholes, outfalls) for research
> use? We would use them only for modelling, credit each town, and not republish the raw data. I would be glad to share results with
> any town that is interested.
> Thank you, Mohab Eldokla, WPI

**B. Worcester DPW (map data request form, https://www.worcesterma.gov/online-maps/data-request.pdf).**
- Request the storm drain pipes, catch basins, manholes and outfalls layers, citywide, any GIS format, for research use, with the same
  terms as above.
- Use alongside the 311 public-records request already drafted.

## v2 (30 Nov): flood-prone road lists, hazard plans and MVP reports (priority towns)
- **Format:** PDFs (text). Extraction is by hand and goes in its own step.
- **Use:**
  - a static prior or weak label (the "locally identified flood areas" tables)
  - dated stories as storm labels, where a date is given
- **Not opened yet;** listed with exact links so the labels step can start from them.

| Town | Source | Link | Notes |
|---|---|---|---|
| Worcester | Hazard Mitigation Plan update (CMRPC) | https://www.worcesterma.gov/communications/document-center/worcester-hazard-mitigation-plan-update.pdf | also Drainage & Green Infrastructure Master Plan, exec. summary 28 Feb 2025: https://www.worcesterma.gov/sustainability-resilience/document-center/drainage-green-infrastructure-master-plan-executive-summary-2025-02-28.pdf ; MVP report https://www.mass.gov/doc/worcester-report/download |
| Leominster | City Hazard Mitigation Plan | https://www.mass.gov/doc/city-of-leominster-hazard-mitigation-plan/download | Woodwell Climate Risk Assessment 2025 (flood model, not labels): https://www.woodwellclimate.org/wp-content/uploads/2026/01/Woodwell-Climate-Risk-Assessment-Leominster-MA-2025.pdf |
| Fitchburg | combined HMP + MVP (draft final) | https://www.fitchburgma.gov/DocumentCenter/View/13697/Fitchburg-HMP-MVP_Draft-Final_Combined | also https://www.fitchburgma.gov/DocumentCenter/View/7566 ; Blue/Green Fitchburg downtown plan |
| Marlborough | Hazard Mitigation Plan (MAPC) | https://www.mapc.org/resource-library/marlborough-hmp/ | MVP report https://www.mass.gov/doc/marlborough-report/download |
| Lunenburg | Local HMP 2025 (NVDA host) | https://nvda.net/hmp-plans/LunenburgLHMP2025.pdf | MVP https://www.mass.gov/doc/lunenburg-report/download |
| Westminster | HMP June 2021 | https://www.westminster-ma.gov/sites/g/files/vyhlif1431/f/news/westminster_hazard_mitigation_plan_-_june_2021.pdf | |
| Princeton | HMP narrative (CMRPC) | https://cmrpc.org/wp-content/uploads/2024/02/Princeton-MA-Hazard-Mitigation-Plan-Narrative.pdf | |
| Northbridge | MVP 2017–18 (with Grafton, Millbury) | https://www.mass.gov/doc/2017-2018-mvp-planning-grant-report-northbridge-grafton-millbury/download | |
| Framingham | HMP (town document center) | https://www.framinghamma.gov/DocumentCenter/View/49175 | |
| Montachusett region (Lancaster, Sterling and others) | Montachusett Region HMP May 2016 | https://www.townsendma.gov/sites/g/files/vyhlif1331/f/news/montachusett_region_hazard_mitigation_plan_may_2016.pdf | older; per-town tables |
| Statewide index | FEMA-approved local and regional HMPs (list) | https://www.mass.gov/doc/massachusetts-fema-approved-local-and-regional-multi-hazard-mitigation-plans-1/download | used to find each District town's current plan |

Hudson, Bellingham, Sterling and Lancaster plans are not located yet (v3, with the rest of the District).

## v3 (30 Nov, in progress): rest of District 3, drainage networks found so far
| Town | Source | Link | Download or viewer | Holds | Use |
|---|---|---|---|---|---|
| **Westborough** | Town "Stormwater layers" (owner pkavaleski_wb), public FeatureServer | https://services3.arcgis.com/9eghs4bJoZAGYedu/arcgis/rest/services/Stormwater_layers/FeatureServer | **download** | gravity drains (pipes), open drains, crossings, catch basins, drain manholes, outfalls | input (SWMM); 3rd network town |
| (state) | DCR Drainage Infrastructure (VHB), public | ArcGIS Online item (URL to confirm) | download | DCR parkways' drainage | input on DCR roads |
| **Gardner** | Tighe & Bond for the city (owner SCSwartwout), "Gardner Additional Stormwater Features", public FeatureServer | https://services.arcgis.com/3RiQsDoOeneF0Q0P/arcgis/rest/services/Gardner_Additional_Stormwater_Features/FeatureServer | **download** (downloaded 30 Nov, `data/drainage/gardner/`) | 4,917 drain lines, 5,454 structures, 3,285 catch basins (edited 2021). Pipe-to-structure ids and diameters are mostly empty: connectivity by snapping only | weak input (no sizes); structures and catch basins usable as inlets |
| **Wachusett Reservoir watershed** (Holden, West Boylston, Boylston, Sterling, Princeton, Clinton, parts of Rutland and Paxton) | DCR Division of Water Supply Protection, "Wachusett Reservoir Watershed Drainage and Stormwater Infrastructure", public FeatureServer | https://services1.arcgis.com/7iJyYTjCtKsZS1LR/arcgis/rest/services/Wachusett_Reservoir_Watershed_Drainage_and_Stormwater_Infrastructure/FeatureServer | **download** (downloaded 30 Nov, `data/drainage/wachusett_dcr/`) | 15,605 lines (13,510 pipes/culverts, 1,215 estimated flowlines, 880 ditches); pipe size on only 1.4 % (mostly 12 in); 19,157 structures typed (8,187 storm drains, 4,175 manholes, 2,001 drain inlets, 3,889 outlets; inlet and grate type on about 30 %); 355 basins; published 10 Sep 2026. No pipe-to-structure ids: connectivity by snapping | inlets and connectivity for the watershed towns (incl. two held-out sites: Holden JUL2023-01, West Boylston SEP2021-07); pipe sizes would be filled (12 in), so capacity is weak |
| Mendon | Tighe & Bond, "MendonCatchmentDelineation", public | https://services.arcgis.com/3RiQsDoOeneF0Q0P/arcgis/rest/services/MendonCatchmentDelineation/FeatureServer | download | MS4 catchments only (no pipes) | context |

No town drain layer was found on ArcGIS Online (30 Nov) for **Shrewsbury, Grafton, Northborough** (CMRSWC members, so through the
coalition request). Holden, Clinton and the other Wachusett watershed towns are covered in part by the DCR layer above; Gardner by the
Tighe & Bond layer. Most District
towns keep their maps in the coalition's password-protected system, so **the CMRSWC request (draft A) is the main route to District-wide
drainage**. The search is continuing town by town, with the EPA MS4 reports showing which towns have a finished map.
