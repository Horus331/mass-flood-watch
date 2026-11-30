# Town public data inventory, District 3 (v1, 30 Nov 2026)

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
