# Water-depth observations for the development storms (P3, Physics Round 2)

Built 4 Dec 2026 by `proto/depth_obs.py` from data already in the repo and the Project; the CSV/JSON beside this file hold every row.
**Nothing here has been compared with the model.** The depth bounds come from the wording by fixed rules (below), written before any
comparison. The later check (model peak depth at the matched road point vs these bounds) is reporting only: Sept 2023 is the
calibration storm, Aug 2021 and 18 Aug 2023 are development storms. No held-out storm is in this table.

## Rules (fixed 4 Dec 2026, before any comparison)

Depth = metres of water over the road surface (over the road crest at a culvert or bridge). Gauge rows (G) are river stage rise, a different quantity, used for the river check.

| Rule | Meaning | Bound |
|---|---|---|
| Q | a stated number ("3 feet", "4-6 ft", "6-8 in of water"; pipe sizes such as "30 in CMP" are ignored) | the number(s) |
| R | a reference object | headlight deep 0.60–0.80 m; half way up the doors 0.40–0.60; above the tires ≥ 0.50; vehicles submerged ≥ 0.50; several feet ≥ 0.60 |
| O | water over a crest at a culvert or bridge ("overtopped", "breached the roadway", "water over the road") | > 0 over the crest (lower bound 0.01 m) |
| S | a state only (flooded, deep water, impassable, flowing along the road, surcharge) | none: wet / not wet only |
| G | USGS gauge peak stage and rise above the lowest stage in the stored record window | the rise (m) |

Quality: A = official observer or agency with a number (incl. USGS); B = named agency, town or reporter (reference object, overtopping); C = crowd map or media state.

## Table

| ID | Storm | Place | Observed | Rule | Depth bound (m) | Q | Located |
|---|---|---|---|---|---|---|---|
| L005 | sep2023 | Route 2, Fitchburg | section of rte 2 eastbound is flooded headlight deep | R | 0.60–0.80 | B | approx |
| L009 | sep2023 | Route 2, Leominster | Route 2 Eastbound at Exit 99 - 3 feet of water across all of Rte 2 | Q | 0.91 | A | approx |
| L013 | sep2023 | Commercial Road, Leominster | Whitney Field mall parking lot flooded above tires on a fedex truck | R | ≥ 0.50 | B | approx |
| L021 | sep2023 | Route 117, Leominster | Route 117 has a section of road buckled with rapidly flowing water over the road | O | > 0 over crest | B | approx |
| L028 | sep2023 | Route 12 (Central St), Leominster | More submerged vehicles and flooded businesses along Central Street in the Downtown Leominster business district. | R | ≥ 0.50 | B | approx |
| L030 | sep2023 | Route 13 (Main Street), Leominster | the Nashua River overtopped Route 13 causing a sinkhole that swallowed several cars | O | > 0 over crest | B | approx |
| L046 | sep2023 | Exchange Street, Leominster | The brook overtopped the bridge, caused significant damage to the roadway, and washed away the bridge to three (3) homes. | O | > 0 over crest | B | approx |
| C011 | sep2023 | Route 2, Leominster | 4-6 ft floodwater on Route 2 below Route 12; roadway impassible, vehicles submerged and stranded | Q | 1.22–1.83 | C | approx |
| C070 | sep2023 | Water Half Way, Leominster | Deep water half way up doors; cars trapped and floating | R | 0.40–0.60 | C | approx |
| C079 | sep2023 | Lawrence Street, Leominster | Water running down Lawrence Street like a river, ripping up the asphalt | S |  | C | approx |
| C103 | sep2023 | Railroad And Road, Leominster | Culvert and stream overtopped; parking lot, railroad and road flooded | O | > 0 over crest | C | approx |
| C107 | sep2023 | Malburn Street, Leominster | Deep fast water down Malburn Street and across Lancaster Street (Brooks Pond Dam overtopped) | O | > 0 over crest | C | approx |
| C112 | sep2023 | Anthony Road, Leominster | Anthony Road culvert: water overtopped road; 30 in CMP culvert compromised | O | > 0 over crest | C | approx |
| C113 | sep2023 | Arlington Street, Leominster | Arlington Street culvert: water overtopped road; culvert compromised, part of road washed away | O | > 0 over crest | C | approx |
| C115 | sep2023 | Road, Leominster | Water deeper than expected; road had to be closed | S |  | C | approx |
| C121 | sep2023 | Industrial Road, Leominster | 6-8 in of flowing water along Industrial Road | Q | 0.15–0.20 | C | approx |
| C122 | sep2023 | Industrial Road, Leominster | 6-8 in of flowing water along Industrial Road | Q | 0.15–0.20 | C | approx |
| W001 | aug2021 | Route 20, Worcester | Four cars on Route 20 in Worcester were submerged by fast-rising water on Thursday. | R | ≥ 0.50 | B | exact |
| W002 | aug2021 | Route 20, Worcester | a portion of Route 20 at Grafton Street was shut down for hours after four cars became submerged in water | R | ≥ 0.50 | B | exact |
| W013 | aug2021 | Route 12 (Main Street), Oxford | drivers were urged to avoid the area of the police station | S |  | B | town |
| W101 | aug2021 | Sever Street, Worcester | a kayaker paddling down a flooded Seaver Street in Worcester | S |  | B | approx |
| MEMA-01 | sep2023 | Route 2 at Route 12 interchange (Exit 99), Leominster | Several feet of water on Route 2; pumping (MassDOT D3 IDA) | R | ≥ 0.60 | B | from L009 (same place, wx1box report) |
| MEMA-02 | sep2023 | 197 Upper North Row Rd, Sterling | Culvert overtopped the road; washout on downstream side (Sterling IDA + FEMA write-up) | O | > 0 over crest | B | exact |
| MEMA-03 | sep2023 | Kingman Dr bridge over Fall Brook (L-08-036), Leominster | Water overtopped; railing and headwall damage (MassDOT D3 IDA) | O | > 0 over crest | B | NBI L080366RJ (docs/network/nbi_ma.json) |
| MEMA-04 | sep2023 | 283 Redemption Rock Trail access road, Sterling | East Wachusett Brook overtopped the access road (Sterling IDA) | O | > 0 over crest | B | exact |
| MEMA-05 | sep2023 | Exchange St bridge over Monoosnoc Brook (L-08-034), Leominster | Severe scour; bridge closed (MassDOT D3 IDA); see L046 for overtopping | S |  | B | from L046 (same bridge) |
| MEMA-06 | sep2023 | Route 13 (Main St) Mead St to Hamilton St, Leominster | Water flowed along Route 13 for several days (MassDOT D3 IDA) | S |  | B | to locate |
| MEMA-07 | sep2023 | Rte 113 culvert (Unkety Brook), Pepperell | Undersized culvert backwater; water breached roadway (Pepperell PDA email) | O | > 0 over crest | B | exact |
| MEMA-08 | sep2023 | Rte 2 WB at Jackson Rd, Harvard | Route 2 WB flooded; MassDOT pumped (MassDOT D3 IDA) | S |  | B | to locate |
| MARL-M1 | aug2023b | Phelps Road culvert over Mowry Brook | Mowry Brook overtopped Phelps St (damage) | O | > 0 over crest | B | site rule (docs/proto/marlborough/PREREG.md) |
| MARL-M2 | aug2023b | Royce Road culvert over Mowry Brook | Royce Rd overtopped (debris-clogged culvert) | O | > 0 over crest | B | site rule (docs/proto/marlborough/PREREG.md) |
| MARL-M3 | aug2023b | Farm Road culvert over Mowry Brook | Farm Rd overtopped (debris-clogged culvert; culvert damaged) | O | > 0 over crest | B | site rule (docs/proto/marlborough/PREREG.md) |
| MARL-M4 | aug2023b | Ripley Road at McGee Avenue (Millham Brook drain surcharged) | Drain surcharge at Ripley Rd / McGee Ave; road closed temporarily | S |  | B | site rule (docs/proto/marlborough/PREREG.md) |
| MARL-M5 | aug2023b | Hildreth Street near Cook Lane (two drainage systems meet, surcharged) | Drain surcharge at Hildreth St / Cook Ln; road closed temporarily | S |  | B | site rule (docs/proto/marlborough/PREREG.md) |
| MARL-M6 | aug2023b | Farm Road at Country Lane (undersized drain, surcharged) | Drain surcharge at Farm Rd / Country Ln; road closed temporarily | S |  | B | site rule (docs/proto/marlborough/PREREG.md) |
| MARL-M7 | aug2023b | Maple Street south of Framingham Road (undersized drain, surcharged) | Drain surcharge on Maple St south of Framingham Rd; road closed temporarily | S |  | B | site rule (docs/proto/marlborough/PREREG.md) |
| MARL-M8 | aug2023b | Glen Street near Ripley Road (drainage surcharge; city reply 1 Dec) | Drain surcharge at Glen St near Ripley Rd | S |  | B | site rule (docs/proto/marlborough/PREREG.md) |
| USGS-01094400-sep2023 | sep2023 | North Nashua River At Fitchburg, Ma | peak stage 6.21 ft at 2023-09-11T21:15; rise 1.12 m above the lowest stage in the record window | G | 1.12 | A | exact |
| USGS-01094500-sep2023 | sep2023 | North Nashua River Near Leominster, Ma | peak stage 12.54 ft at 2023-09-12T00:30; rise 3.12 m above the lowest stage in the record window | G | 3.12 | A | exact |
| USGS-01095220-sep2023 | sep2023 | Stillwater River Near Sterling, Ma | peak stage 9.09 ft at 2023-09-12T04:37; rise 1.34 m above the lowest stage in the record window | G | 1.34 | A | exact |
| USGS-01095503-sep2023 | sep2023 | Nashua River, Water Street Bridge, At Clinton, Ma | peak stage 5.24 ft at 2023-09-13T08:00; rise 0.60 m above the lowest stage in the record window | G | 0.60 | A | exact |
| USGS-01096000-sep2023 | sep2023 | Squannacook River Near West Groton, Ma | peak stage 4.54 ft at 2023-09-12T08:45; rise 0.79 m above the lowest stage in the record window | G | 0.79 | A | exact |
| USGS-01096500-sep2023 | sep2023 | Nashua River At East Pepperell, Ma | peak stage 7.56 ft at 2023-09-14T02:23; rise 1.60 m above the lowest stage in the record window | G | 1.60 | A | exact |
| USGS-01162000-sep2023 | sep2023 | Millers River Near Winchendon, Ma | peak stage 5.87 ft at 2023-09-13T03:45; rise 0.50 m above the lowest stage in the record window | G | 0.50 | A | exact |
| USGS-01162500-sep2023 | sep2023 | Priest Brook Near Winchendon, Ma | peak stage 3.55 ft at 2023-09-12T14:45; rise 0.17 m above the lowest stage in the record window | G | 0.17 | A | exact |
| USGS-01163200-sep2023 | sep2023 | Otter River At Otter River, Ma | peak stage 3.37 ft at 2023-09-12T17:45; rise 0.69 m above the lowest stage in the record window | G | 0.69 | A | exact |
| USGS-01172500-sep2023 | sep2023 | Ware River Near Barre, Ma | peak stage 3.89 ft at 2023-09-14T14:15; rise 0.25 m above the lowest stage in the record window | G | 0.25 | A | exact |
| USGS-01109730-aug2021 | aug2021 | Blackstone River, W. Main St., At Millbury, Ma | peak stage 7.24 ft at 2021-08-19T14:15; rise 1.69 m above the lowest stage in the record window | G | 1.69 | A | exact |
| USGS-01110000-aug2021 | aug2021 | Quinsigamond River At North Grafton, Ma | peak stage 2.32 ft at 2021-08-19T22:00; rise 0.36 m above the lowest stage in the record window | G | 0.36 | A | exact |
| USGS-01110500-aug2021 | aug2021 | Blackstone River At Northbridge, Ma | peak stage 7.86 ft at 2021-08-19T19:45; rise 1.45 m above the lowest stage in the record window | G | 1.45 | A | exact |
| USGS-01109730-aug2023b | aug2023b | Blackstone River, W. Main St., At Millbury, Ma | peak stage 5.36 ft at 2023-08-18T11:45; rise 0.96 m above the lowest stage in the record window | G | 0.96 | A | exact |
| USGS-01110000-aug2023b | aug2023b | Quinsigamond River At North Grafton, Ma | peak stage 2.28 ft at 2023-08-18T17:45; rise 0.22 m above the lowest stage in the record window | G | 0.22 | A | exact |

## Counts

52 rows: Q 4, R 7, O 14, S 12, G 15 (sep2023 35, aug2021 7, aug2023b 10).

## Not in the table (and why)

- **Leominster DPW damage list (54 points):** describes damage (washouts, pipes), not water depth; it stays the closure/damage label set.
- **Lunenburg PDA (11 Sep 2023; dimensions, 47 photos, private papers repo):** washout sizes, not water depth; a photo review for water lines is possible later.
- **SeeClickFix and crash-water records for these storms:** no wording about water depth.
- **Pepperell Rte 113 (MEMA-07):** in the table, but Pepperell is outside the Sept 2023 District run box (checked at comparison time).
- **MEMA rows located after the first readout (5 Dec, by fixed sources, no model look):** MEMA-01 at the L009 point (same interchange), MEMA-03 at the NBI record of bridge L-08-036, MEMA-05 at the L046 point (same bridge). MEMA-06 (Route 13, a stretch) and MEMA-08 (Harvard) stay unlocated; both are states without a depth bound.
- **TrafficLand camera archive:** not received yet; it would add timed water levels.

## Next

Comparison script (later, reporting only): model peak depth (deployed closure depth grid, crest-relative at crossings) at the road point
nearest each located row within 30 m, per run (20 m District run and the P1 fine-grid runs); result = inside / below / above the bound; G rows against the model river stage rise at the gauge.
