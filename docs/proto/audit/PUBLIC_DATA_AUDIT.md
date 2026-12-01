# Public data audit (30 Nov 2026): every source in the October catalogues, checked against the repo

Brief: `claude/model_colab/2026-11-30_Prompt_Public_Data_Audit_and_Implementation.md`, Step 1–2.
Catalogues read in full:
- `2026-10-14_Model_Data_and_Precision_Upgrades.md`
- `2026-10-14_Public_Data_Inventory_for_Model.md`
- `2026-10-17_MassDOT_Repeat_Flood_Sites_Test_Set.md`
- `2026-10-31_Live_Inputs_Research.md`

Also cross-checked: `docs/proto/DATA_IDEAS.md` (24 Oct), the PROJECT_LOG §5–6 and a repo-wide text search for each source.

## Status words
| Status | Meaning |
|---|---|
| in the model | changes the deployed depths, closures or forecast |
| live context | fetched every cycle and shown, not used by the model |
| label / validation | used to score |
| archived | recorded for later, not used yet |
| tested, not adopted | with the §6 line |
| site only | used for figures or pages |
| Colab era | the October gradient-boosting model, retired when the physics model replaced it (§6 "learned ranking model") |
| not started | — |

**Availability** is checked today (30 Nov) where marked ✔; otherwise it is from the catalogue date.

## 1. Rain, observed and forecast
| Source | Status | Evidence | Still available? |
|---|---|---|---|
| IEMRE hourly | Colab era (replaced by MRMS) | no repo code | yes (IEM) |
| PRISM daily | Colab era | `docs/proto/advisors/datasets.md` | yes |
| MRMS MultiSensor QPE Pass1/Pass2 | **in the model** (radar replays, scoring, gate checks) | `docs/proto/live/LIVE_FEEDS.md`, `obs/CATALOG.md` | yes (AWS) |
| MRMS PrecipRate 2-min | **in the model** (0–1 h nowcast blend, `LF_NOWCAST=1`, adopted 9 Nov) | `forecast/NOWCAST_WINDOWS_PREREG.md` | yes |
| MRMS FLASH (CREST, QPE/FFG) | live context + tested, not adopted as a trigger (§6 observed-rain trigger) | `mrms_flash.yml`, `forecast/OBS_TRIGGER.md` | yes |
| MRMS ReAnalysis | not started | — | not checked |
| AORC v1.1 (1979–, 800 m hourly) | **not started** | no repo hit | yes per Oct; not re-checked |
| Stage IV | not started (MRMS covers it) | — | yes |
| NEXRAD Level II/III | not started (MRMS covers it) | — | yes |
| ASOS 1-min | validation only (IEM QPE check) | `iem_qpe_check.yml`, `rain/RAIN.md` | yes |
| HPD / COOP hourly | not started | — | not checked |
| CoCoRaHS daily | validation note only | `rain/RAIN.md` | yes |
| USGS precip gauges (00045) | validation (rain check) | `proto/rain/rain_fetch.py` | yes (OGC API) |
| Synoptic / MesoWest | not started (token, paid tier) | `DATA_IDEAS.md` | not checked |
| IMERG | fetched, not used (coarse) | `imerg.yml`, `proto/imerg_fetch.py` | yes |
| NLDAS-2 / NLDAS-3 | not started | — | NLDAS-2 no longer daily (Oct 31 note) |
| HRRR time-lagged ensemble (2 of 8) | **in the model** (live forecast) | `forecast_ens.yml`, `forecast/ENSEMBLE_PARITY.md` | yes |
| REFS | archived | `archive_feeds.yml`, `archive_feeds/FEEDS.md` | yes |
| RRFS deterministic | archived | `archive_feeds.yml` | yes |
| NBM | live context (week outlook) | `forecast.yml`, `outlook_test.yml` | yes |
| WPC ERO / MPD | live context (outlook) | `proto/outlook.py` | yes |
| ECMWF open data | archived daily | `proto/archive_daily.py` | yes |
| ECMWF third-party archive | not started | — | not checked |
| pySTEPS 0–2 h nowcast | **in the model** (0–1 h; 1–2 h failed, §5 nowcast check) | `nowcast_flood.yml` | yes |
| GFS/GEFS, AI weather models, StormCast, WPC 6-h QPF | not started (low value per catalogue) | — | — |

## 2. Hydrologic state
| Source | Status | Evidence | Still available? |
|---|---|---|---|
| NWM v3.0 retrospective | tested, not adopted (soil saturation as AMC, 9 Nov) | `runoff/NWM_AMC.md` | yes |
| NWM v3.1 operational (streamflow at culverts) | live context (culvert overtopping flags) | `proto/live_feeds.py nwm` | yes |
| NWM `SOILSAT_TOP` live | tested, not adopted (same test) | `nwm_soil.yml`, `runoff/AMC.md` | yes |
| NWPS API (flood stage) | live context (Rivers line) | `proto/usgs_api.py` | yes |
| HEFS | not started | — | not checked |
| USGS continuous (OGC API) | live context + validation (gauge rise checks) | `proto/usgs_api.py`; feed fixed 30 Nov | ✔ yes (old secret was broken; fixed) |
| Geoconnex crosswalk | not started | — | not checked |
| **SMAP L4 (9 km, 3-hourly)** | **not started** | only `ROADMAP_research.md` | ✔ yes, v8, 2015–; **needs a free NASA Earthdata login (Mo creates it)**; 2–3 day lag (Oct 31) |
| SNODAS | live context (ground state) | `proto/ground_state.py` | yes |
| ERA5-Land | not started | — | not checked |
| NEON HARV / Harvard Forest | not started | — | not checked |
| DCR drought indices | not started | — | yes (PDF) |
| Groundwater wells (USGS) | tested: proposal A passes the frozen rule but is not separable from terrain (§5, 20 Nov) | `groundwater/PREREG_A_RESULT.md` | yes |
| SSURGO | **in the model** (HSG for CN, water-table depth) | `soils.yml` | yes |
| Frozen-ground index (KORH) | live context; parametric study only (`LF_CN_FROZEN=knisel`, opt-in) | `ground_state.py`, `phase1/PARAMETRIC_CLEAN.md` | yes |

## 3. Terrain, land cover, drainage, structures
| Source | Status | Evidence | Still available? |
|---|---|---|---|
| 3DEP lidar (10 m in the solver; 1 m for the edge index) | **in the model** (T2 terrain) + Paper 2 index | `proto_vt.yml`, `edge_spi.yml` | yes |
| **MassGIS 2021 QL1 0.5 m lidar** | **not started** (3DEP 1 m used instead) | no repo hit | not re-checked |
| OWP HAND / FIM | baseline comparison (FIM vs model) | `fim.yml`, `sim/fim_maps.py` | yes |
| NFIE/CFIM HAND | baseline only (D4–6) | `obs/CATALOG_D456.md` | — |
| NLCD impervious (30 m) | **in the model** (CN, Manning n) | `nlcd.yml`; run logs "NLCD impervious: 30/30 tiles" | yes |
| Annual NLCD C1.2 (year-matched) | not started | — | not checked |
| **MassGIS 2016 LCLU (1 m impervious)** | **not started** | no repo hit | ✔ yes (statewide FGDB 2.8 GB, tiles, services; impervious = COVERCODE 2) |
| MassDOT Road Inventory (curb, shoulder, surface) | **not started** (the ArcGIS export only notes that our segment ids are not Road Inventory ids) | `proto/arcgis_export.py` | yes per Oct; not re-checked |
| MassDOT Sidewalks | not started | — | not checked |
| MA CRDS tool | not started (scenario use only) | — | yes |
| NHDPlus | **in the model** (channels, culvert COMIDs) | `live_feeds.yml`, `arcgis/METHOD.md` | yes |
| FEMA NFHL | tested, not adopted (FEMA zones in the ranking made it worse, §6) | `PROTOCOL_v3.md` | yes |
| MassDEP wetlands | not started (the solver's wetland Manning n comes from NLCD wetland classes) | `sim/colab/w9_lisflood.py` | yes |
| Dams (NID / DCR) | tested, not adopted (drains/inlets/dams layer: no extra sites, §6) | `dams.yml`, `score_v2.py` | ✔ NID site up (details not read) |
| **Municipal MS4 maps** | **not started until today** (Marlborough found 30 Nov) | `DATA_IDEAS.md` only | ✔ Marlborough yes; others → Part C |
| MVP / Hazard Mitigation Plans | not started | `DATA_IDEAS.md` (#10) | → Part C |
| OSM road graph / tags | **in the model** (road network); underpass tags not used | `label_geocode.yml` | yes |
| Mapillary / KartaView | not started | — | not checked |
| Buildings (OSM) | site figures only | `proto/site_layers.py` | yes |
| NAIP | site figures only | `site_layers.py` | yes |
| Copernicus GFM / Sentinel / OPERA DSWx | not started (flash floods drain before an overpass, `DATA_IDEAS.md`) | — | — |
| JRC GSW / Global Flood Database | not started (low value) | — | — |
| MassDOT culverts / bridges, NAACC | **in the model** (crossings, notches, crest readout) | `crossings_all.yml` | yes |
| MassDOT stormwater inlets (28,936 in D3) | tested, not adopted as a uniform sink (`LF_INLETS`, §6) | `inlets_test.yml`, `drains/INLETS.md` | ✔ yes (see Step 2) |

## 4. Labels
| Source | Status | Evidence | Still available? |
|---|---|---|---|
| NCEI Storm Events | label | `obs_catalog.yml` | yes |
| NWS LSRs | label | `obs_catalog.yml` | yes |
| NWS FFW polygons (IEM) | baseline (NWS-warning baseline) | `baseline_nws.yml` | yes |
| FEMA NFIP claims | not started | `DATA_IDEAS.md` | not checked |
| FEMA PA | checked: no Sept 2023 road projects (DR-4780 denied) | `proto/fema_pa.py` | yes |
| USGS STN high-water marks | checked: none in D3 2018–2026 | `hwm_ma.yml`, `DATA_IDEAS.md` | yes |
| SeeClickFix | label (forward test) + live context | `scf_fetch.yml` | yes |
| MassDOT Roadway Events | archived every 15 min + after-storm check | `events_log.yml`, `MASSDOT_EVENTS_PREREG.md` | yes |
| MassDOT Repeating Flood Areas | validation set (38 D3 sites) | `docs/proto/massdot/IMPORT.md` | not re-checked (staging host) |
| **Groundsource (news floods)** | **not started** | `DATA_IDEAS.md` only | ✔ yes: Zenodo 18647054, CC BY 4.0, one parquet 667 MB; a newer version exists |
| **NFIRS geocoded incidents** | **not started** | no repo hit | ✔ yes: OpenFEMA GeoPackages 2014–2025 (final; NFIRS replaced by NERIS Jan 2026) |
| mPING | not started (needs a token) | mentioned in code comments only | not checked |
| CoCoRaHS significant weather reports | not started | `DATA_IDEAS.md` | not checked |
| MassDOT GoTime | not started (key pending since 24 Nov) | `keys_check.yml` | key pending |
| Public records (MassDOT HOC, DPW, CAD) | in progress via Mo (MEMA sent 21 Nov; Worcester portal 30 Nov; 9 town emails 30 Nov) | `claude/research/2026-11-30_Data_Request_Replies.md` | — |
| FHWA ER damage reports | not started | — | request only |
| MassDOT Board highway reports | not started | — | yes (PDFs) |
| OpenFEMA PA project text | checked with FEMA PA (none for Sept 2023) | `fema_pa.py` | — |
| Waze | not started (via MassDOT; asked through David Henriques) | `DATA_IDEAS.md` | partner only |
| Reddit / GDELT / Bluesky | not started (low value) | — | — |
| Worcester open data | not started (311 is a records request now) | — | — |
| MEMA situation reports | request sent by Mo 21 Nov | PROJECT_LOG | waiting (~7 Dec) |
| MassDEP sewage-overflow notices | not started | `DATA_IDEAS.md` | not checked |
| MassDOT TCDS counters | not started | — | not checked |
| **USGS Real-Time Flood Impact locations** | **not started** | no repo hit | not checked |
| Town hazard-mitigation plan hotspot lists | not started | `DATA_IDEAS.md` | → Part C |
| TRIP modelled road flooding (2-yr 24-h) | not started | — | service not confirmed |
| MassDOT 511 cameras | archived during storms | `cameras.yml` | yes |
| Objective labels (ARI exceedance, QPE/FFG, flood stage) | not started as labels | — | needs Atlas 14 |

## 5. Condition, exposure, consequence
| Source | Status | Evidence | Still available? |
|---|---|---|---|
| NBI bridges | used for crossing type / bridges | `nbi.yml` | yes |
| **NBI items 113, 61, 62, 71 (scour, channel, culvert, waterway)** | **not started as condition data** | `phase1/LEOMINSTER_MISSES.md` mentions only | yes (legacy until 2025, SNBI from 2026) |
| **NOAA Atlas 14 Vol. 10 grids** | **partial**: only the 10-yr 1-h value (43 mm) in the sag check and the gate notes | `forecast/GATE.md`, `drains/PREREG_C2_ROADS.md` | ✔ yes (PFDS GIS grids page) |
| NOAA Atlas 15 | watch | — | not yet final |
| OPERA DISP-S1 | not started | — | not checked |
| HPMS pavement | not started | — | not checked |
| HIFLD | not used (facilities from other sources) | `facilities.yml` | HIFLD Open gone |
| FEMA NRI, CDC SVI | not started | — | not checked |
| Census (blocks, population) | **in the model** (residents losing access) | `census.yml` | yes |
| LODES, parcels, Overture | not started | — | — |
| FloodNet-style sensors | proposal only | — | — |

## 6. Methods named in the catalogue
| Method | Status | Evidence |
|---|---|---|
| PU learning, Empirical Bayes shrinkage, conformal, LSTM/δHBV, survival model | Colab era / not started; the advisors ruled out ML before physics validation (3 Nov, §6) | `ml/RESULTS.md`, `ROADMAP_research.md` |

## Step 2: new sources found by the meeting tab (checked 30 Nov)

### MassDOT Stormwater Asset Database
- **Service:** `https://gisstg.massdot.state.ma.us/arcgis/rest/services/Assets/Stormwater/FeatureServer`
  - Layers: 0 Stormwater Control Measure, 1 Storm Discharge Point, 2 Inlet, 3 Manhole, 4 Miscellaneous Structure, 5 Conveyance.
  - Coordinates: EPSG:26986.
  - Max records per query: 20,000.
- **Terms:** the layer's copyright text says the data is in the public domain.
- **Conveyance fields:**
  - MATERIAL (coded)
  - PIPESIZE (coded inches, "Unknown" allowed)
  - LINETYPE (Pipe / Swale / Underdrain)
  - CULVERT (Y/N)
  - OWNEDBY, MAINTBY, DATASOURCE, District, Town, ServiceStatus
  - **No inverts, no from/to node ids.**
- **Counts:**
  - Inlets: 28,936 in District 3 (the set behind `LF_INLETS`).
  - Manholes: 20,331 in District 3.
  - **Conveyance:** only 6,940 lines statewide, the District field is blank on 6,922 of them, and only **331 lines fall in the District 3
    solver box**. So MassDOT's pipe network is barely mapped.
- **Use:**
  - inlet and manhole positions on state roads
  - the few pipes there are
- **Not a substitute** for town pipe networks.

### Central Massachusetts Regional Stormwater Coalition (CMRSWC)
- **Members (30):** Ashland, Auburn, Ayer, Charlton, Dudley, **Fitchburg**, **Framingham**, Grafton, Holden, Hopedale, Hopkinton,
  **Lunenburg**, **Marlborough**, Millbury, Natick, **Northbridge**, Northborough, Oxford, Palmer, Paxton, Rutland, Shrewsbury,
  Southborough, Southbridge, Spencer, **Sterling**, Sturbridge, Uxbridge, West Boylston, Westborough.
  - Source: https://www.centralmastormwater.org/195/Member-Communities
- **The mapping is not public.** Town dashboards are on PeopleGIS (`www.mapsonline.net/cmrswc/Map_TOWNNAME.html`), "password
  protection" (https://www.centralmastormwater.org/208/Mapping-GIS). Not accessed.
- **Background:** WPI WROC 2021 project D21, "Integrating GIS Data Between Communities and State Agencies" (CMRSWC and MassDOT data
  sharing): https://wp.wpi.edu/wroc/?p=1600
- **Request route:** a short data-sharing request through the coalition, possibly via Prof. Mathisen first. Draft in
  `claude/research/2026-11-30_Town_Public_Data_Inventory.md`.
- **Value:** pipe networks for about 30 towns at once, including 6 of the 13 priority towns.

### CTDOT Drainage Network
Schema reference only, read when the SWMM schema is fixed. Not data for District 3.

## What the audit changes in the Step 3 order
1. **Drainage → SWMM** stays first. Sources:
   - Marlborough (downloaded 30 Nov)
   - town layers (Part C)
   - CMRSWC by request
   - MassDOT for inlets and manholes only

   MassDOT pipes are too sparse to stand alone.
2. **Antecedent ground state:** NWM soil saturation already failed (9 Nov), and the frozen-ground index is only opt-in. SMAP L4 needs an
   Earthdata login (Mo). SNODAS is already live context. Next is a pre-registered test of SMAP vs the 5-day-rain class, on the same
   storms and the same rule as the NWM_AMC test.
3. **Finer terrain:** reuse the Paper 2 1 m pipeline (`edge_spi.py` tiles). The QL1 0.5 m data is not started.
4. **MassGIS 2016 1 m impervious:** not started and available. *(30 Nov, data check)* Public raster services found: Massachusetts
   C-CAP high-resolution land cover 2016 (`gis.eea.mass.gov/imgsvr/rest/services/Hosted/Massachusetts_C_CAP_Land_Cover_High_Res_2016/ImageServer`)
   and 2021 C-CAP impervious (`gis.eea.mass.gov/server/rest/services/imagery/impervious_surface_CCAP_2021/MapServer`, EPSG:5070).
   Why it moved up: the district miss diagnosis (`docs/proto/district/MISSES.md`) found the rain excess at road cells near zero under
   50–107 mm of radar rain; the site-cell readout (`miss_cells_1`) checks whether the 30 m NLCD impervious share at those cells is low.
   A swap of NLCD for 1 m impervious would need its own pre-registration (pavement runoff alone was already tested: `urban/DCIA.md`).
5. **Atlas 14:** partial (one value). Full grids are available. *(1 Dec, data pulled)* `data/atlas14/na14_d3_pds.npz`: partial-duration
   grids for 1, 2, 3, 6, 12, 24 h × 1–100 yr over District 3, in mm (`proto/atlas14.py`, workflow `atlas14.yml`); unit check 10-yr 1-h at
   Worcester 42.3 mm (repo value 43). Not read by the model yet.
6. **Labels:** Groundsource and NFIRS are not started and both are available. USGS Flood Impact is unchecked.
7. **NBI condition items:** not started.
8. **Dams:** already tested as a layer with no gain (§6). An upstream-dam *flag* for the Leominster cascade would be new, but it ranks
   low.
9. **HPMS pavement:** not started.
10. **OPERA DISP-S1:** plan only.
