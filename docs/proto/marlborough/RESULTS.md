# Marlborough: first data-request reply. Baseline, drainage layer and plan (30 Nov 2026)

Brief: `claude/model_colab/2026-11-30_Prompt_Marlborough_Drainage_and_Storm_Tracking.md`, Part A. Reporting only; nothing in the live
model changed.

## In plain words (for Mo)
The City Engineer named seven places that flooded. The model as it runs today does not close a road at any of them on the 8 August
2023 storm.
- **Ripley Road at McGee Avenue:** the closest call. The model puts 26 cm of water on the road against its 30 cm closure level, and
  the water beside the road rises above the road crest, so the model marks it "may close".
- **The three Mowry Brook culverts:** the modelled brook stays well below the road.
- **Hildreth Street, Farm Road at Country Lane and Maple Street:** the model shows almost no water.

The radar rain was heavy: 54–66 mm at the sites, 33–48 mm in the worst hour, around 9:30 AM. That is about the size of storm that
small town drains are designed for, and more at Ripley Road. The city says the drain pipes ran full. The model has no drain pipes,
so it cannot show pipes running full. This is the expected blind spot, written down before scoring. The city's public drainage
layer is detailed enough to fill it: 16,011 pipes, most with a size and a quarter with pipe-bottom elevations, plus about 11,000
catch basins. The next step is to add that pipe network to the model in a pre-registered way. The seven sites are now development
data, so the real test of the drainage version must come from another storm or another town.

## 1. Storm and rules (frozen before scoring: `PREREG.md`, commit 4929f3123)
- **Storm: 8 Aug 2023** (MetroWest catalogue storm, radar window from 07:00 UTC). "8/23" is not confirmed yet.
  - 18 Aug 2023 is also reported.
  - No 23 August storm is catalogued.
- **Run:** the District 3 radar run with today's live settings (20 m grid, T2 terrain).
  - The public map replay of 8 Aug 2023 stops near 42.34° N.
  - The sites lie at 42.336–42.348° N, mostly north of that edge.
- **Sites:**
  - M1–M3: the stream-crossing records on Mowry Brook.
  - M4–M7: the nearest point between the two named roads.
  - Segments within 30 m of each site point count.
- **Caught:** a matched segment at P ≥ 0.5.

## 2. Baseline (`BASELINE.md`, `baseline.json`; commit 1865eb1a2)

| Site | Kind | Caught | Max P | Peak depth on road | Peak time (EDT) | Crest readout |
|---|---|---|---|---|---|---|
| M1 Phelps Rd / Mowry Brook | culvert | no | 0.01 | 0.08 m | 11:00 | pool 8.9 m below road crest |
| M2 Royce Rd / Mowry Brook | culvert | no | 0.01 | 0.08 m | 11:30 | pool 3.4 m below crest |
| M3 Farm Rd / Mowry Brook | culvert | no | 0.01 | 0.07 m | 12:00 | pool 2.5 m below crest |
| M4 Ripley Rd at McGee Ave | surcharge | no (near miss) | 0.36 | 0.26 m | 10:30 | water beside road 0.17 m over crest; "may close" |
| M5 Hildreth St near Cook Ln | surcharge | no | 0.00 | dry | – | – |
| M6 Farm Rd at Country Ln | surcharge | no | 0.00 | dry | – | – |
| M7 Maple St south of Framingham Rd | surcharge | no | 0.01 | 0.06 m | 11:00 | – |

- **Score:** 0 of 7 on 8 Aug 2023 (culverts 0 of 3, surcharge 0 of 4), and 0 of 7 on 18 Aug 2023.
- **Expectation:** this matches what was written before scoring.
- **Radar rain at the sites (MRMS, 8 Aug 2023):** totals 54–66 mm; worst hour 33–48 mm, peaking about 09:30 EDT.
- **Model reference value:** the model's road-sag check assumes town drains sized for a 10-year hour of 43 mm.
- **Figure:** `fig/marlborough_aug2023.png`. It can be sent to the city if Mo decides to; nothing goes out from here.
- **Caveat on M1–M3:** the crossing points come from the statewide stream-crossings layer and can sit a few metres off the road. The
  crest is the highest ground within 20 m, so a large gap (M1) can include the embankment.

## 3. City drainage layer (public, no login)
- **Service:** `Drainage Data Public View`, City of Marlborough GIS (ArcGIS Online organization `bpeS3swje8g57sok`, public item
  92324333339e4bd78d06e50f9483cfb8):
  https://services3.arcgis.com/bpeS3swje8g57sok/arcgis/rest/services/Drainage_Data_Public_View/FeatureServer
  - Coordinates: NAD83 Massachusetts Mainland, US feet (EPSG:2249).
  - Last edit: 19 Nov 2026. Editor tracking is on, so the layer is maintained.
  - Extent: about 11.7 × 7.3 km, which covers the whole city.
- **Layers:**
  - Drain Pipe (8, lines)
  - Catch Basin (15)
  - Drain Manhole (83)
  - Outfall (0)
  - Culvert (7, lines)
  - Headwall (4)
  - Outlet Control Structure (3)
  - Detention Basin (9)
  - Open Drainage (1047)
  - Sub-Drain (1042)
  - Dams (1039)
  - Hydraulic_Vulnerability_Points (1048)
  - Allpoints_Old (1049)
  - Tables: outfall inspections, illicit discharge, catch-basin survey
- **Drain Pipe fields:**
  - Diameter (inches)
  - Material
  - UpstreamIn, Downstream (inverts)
  - Slope
  - USMH, DSMH (manhole ids, so the network can be connected)
  - StreetName, InstallDat, PlanName
- **Counts (queried 30 Nov):**
  - pipes 16,011
  - with a diameter 13,708 (86 %)
  - with both inverts 4,087 (26 %)
  - catch basins 10,952
- **Terms:** the service gives no copyright or licence text, and the city site has only a general copyright notice. The data is
  published publicly by the city, and the City Engineer pointed us to it. Credit "City of Marlborough GIS" and do not republish the
  raw layer on the website.
- **`Hydraulic_Vulnerability_Points`** looks like the city's own list of problem spots. It is a candidate label source, read only;
  it is **not** used in any test until its contents and meaning are clear (ask the city).
- **Download:** in progress through a GitHub Actions workflow (paged queries, maxRecordCount 2000). The raw copy is kept with its
  query URL and date, in the private papers repo or as a run artifact, not on the public site.

## 4. Why this is not a fourth drain attempt (PROJECT_LOG §6)
The three failed variants used generic rates everywhere:
- C2: a 25 mm/h sink on built-up roads
- `LF_INLETS`: a uniform catch-basin sink
- a drains/inlets layer

None of them knew where the pipes are, how big they are or where they discharge. This is a mapped network for one city, with real
diameters (86 %), connectivity (manhole ids) and outfalls. It is also aimed at what the city reported, pipes running full, which a
generic sink cannot reproduce.

## 5. Plan: drainage with pipe capacity and surcharge (draft for pre-registration; nothing run)
1. **Network.** Build the graph from pipes and manholes (USMH/DSMH, else endpoint snapping within 1 m). Each catch basin drains to the
   nearest pipe node. Each connected system ends at an outfall or open drainage.
2. **Capacity.** Each pipe's full-flow capacity comes from Manning (n by material: concrete 0.013, PVC/HDPE 0.011, CMP 0.024, else
   0.013), with slope taken in this order:
   - inverts
   - the Slope field
   - lidar ground along the pipe, floored at 0.5 %

   A system's capacity is limited by its smallest pipe on the path to the outfall; the simple version uses that limit.
3. **Coupling with the solver.**
   - Each 20 m cell with a catch basin removes surface water up to the inlet limit, and the total removed per system is capped at
     the system's capacity.
   - The removed volume reappears at the outfall cell, with no travel time in the first version.
   - Where inflow exceeds capacity, the water stays on the surface, which is the surcharge.
4. **Where.** Marlborough only, opt-in switch (`LF_DRAINNET=marlborough`), the same storm settings as the deployed run.
5. **Development check (not a test):**
   - Do M4–M7 gain water?
   - Does the town's total closure count fall where drains remove water?
   - Is there no new closure upstream of outfalls?
6. **Test (pre-registered before any run):** needs labels the development did not see. Options:
   - another Marlborough storm with city records (ask the city which storms they have)
   - another town with a public pipe layer and its own flood list (Part C searches for these)

   Pass rule to be fixed in the pre-registration: site recall up and flags not up, compared with the deployed model.
7. **Live.** Nothing goes live without Mo's yes and screenshots.

## Files
- `docs/proto/marlborough/PREREG.md`, `sites.json`, `baseline.json`, `BASELINE.md`, `fig/marlborough_aug2023.png`
- `proto/marlborough_sites.py`, `proto/turing/site_readout.slurm` (queue kind `site_readout`)
- Turing readouts: `docs/proto/turing/dm_aug2023_ref/marl_sites.json`, `dm_aug2023b_ref/marl_sites.json`
