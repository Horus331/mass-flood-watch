# Data reassessment: every flood report the project holds, used or not (14 Dec 2026)

Mo (14 Dec, 18:28Z and 18:34Z): use every piece of information we haven't implemented yet, don't waste those efforts; reassess whether all
the data is used. This file accounts for the flood **reports** (the labels the 3 % measure is scored on). Model inputs (culvert sizes,
soil moisture, stormwater assets, pipes) are handled as their own steps, in the order below, each scored with the 3 % measure.

Built by `proto/labels_audit.py` (counts in `DATA_REASSESS.json`). Nothing was deleted; the published labels are unchanged.

## What was added
- `proto/data/audit_<storm>.csv`: official and written records (NOAA Storm Events, NWS reports, MEMA DR-4780 town records, Worcester
  public-records 311 calls, curated reports filed under a sibling storm) that fall in a scored storm but were not in its label files.
- `proto/data/audit311_<storm>.csv`: SeeClickFix 311 and MassDOT crashes on a water-covered road (a report of water, not a closure).
- Every row keeps its source, its quote and how it was placed (`[given]`, `[intersection]`, `[short road]`).
- Scoring reads them only with `SCORE_AUDIT=1` (+ audit_) or `SCORE_AUDIT=2` (+ audit_ and audit311_). Default scoring is unchanged
  until the result below is in and the change is logged.
- In the 23 held-out storm boxes: 104 published label rows (98 sites) + **36 audit rows + 22 audit311 rows**.
  Development storms (not in the headline): sep2023 +9 / +16, aug2021 +46 (mostly the Worcester August calls).

## Placement rules (fixed before scoring)
- Rows with coordinates keep them. Rows the event database put at the middle vertex of a named road longer than 800 m are dropped:
  a 30 m match on a random point of a long road would score noise.
- Town-only rows: road names in the quote are matched to named roads of the same town in `docs/graph_segments.json`. Two named roads
  that meet within 40 m give the meeting point; a single named road at most 800 m long in that town gives its middle vertex; anything
  else stays out, with the reason.
- A new row within 30 m of an existing label of the same storm is a duplicate. New rows within 30 m of each other are merged.
- FROZEN_FINAL storms (38) get no file now: their reports stay in the event database as final-test labels, never tuned or scored early.

## Per source (counts are per storm file: a report in a storm scored in three boxes counts three times)
| source | rows | outside the 25 scored storms | already used | added now | merged | dropped: no road named | dropped: long road, no cross street | dropped: at middle of a long road |
|---|---|---|---|---|---|---|---|---|
| MEMA DR-4780 town records (Sept 2023) | 36 | 0 | 2 | 11 | 0 | 3 | 20 | 0 |
| MassDOT water-surface crashes | 364 | 316 | 6 | 50 | 0 | 0 | 0 | 0 |
| NOAA Storm Events / NWS LSR | 901 | 684 | 29 | 77 | 39 | 66 | 16 | 29 |
| SeeClickFix 311 | 975 | 832 | 19 | 129 | 5 | 0 | 0 | 0 |
| Worcester public records W099082 (311 calls) | 65 | 0 | 0 | 48 | 4 | 4 | 9 | 0 |
| curated reports (other label files) | 278 | 55 | 135 | 82 | 8 | 5 | 0 | 27 |
| news / town records | 189 | 189 | 0 | 0 | 0 | 0 | 0 | 0 |
"Outside the 25 scored storms" is not lost: those rows are the labels of the 93 open and 38 frozen event-database storms, for the
calibration task (task 5) and the final test.

## Other files looked at
- `/mnt/project-files/uploads`: meeting slides and a rehearsal script, no data.
- Worcester work orders (56): crew notes on storm structures and manholes, no street-flood time or place beyond the 311 calls; kept raw.
- MEMA rows outside District 3 (North Attleboro, Attleboro, Springfield, Wilbraham, 19 rows): outside the model area.
- Town hazard-plan repeat flood roads (296, `known_sites/`): undated, so not labels; kept for checking.

## Model-input data not yet used, and the order (Mo's plan, 14 Dec 18:59Z)
1. Flood labels (this file).
2. NAACC culvert sizes: the sized-culvert test is running (`docs/proto/culverts/PREREG_SIZED.md`).
3. SMAP soil moisture: data only until its 9-storm test passes.
4. MassDOT stormwater staging assets (28,936 inlets, 20,331 manholes in District 3).
5. Pipes: held back until coverage is enough not to favour the few towns that have them (`/mnt/project-files/mass-flood-watch/pipes_audit`).

## Result (3 % measure, held-out 23 storms)
Same model runs (the 25 base runs of `inflow_v1`), three label sets (`relabel_plan` on Turing, 14 Dec 21:28Z; `proto/audit_eval.py`, table in `RESULT.md`):

| labels | sites | inside top 3 % | rate @3 % | 90 % CI | red-line rate | roads flagged |
|---|---|---|---|---|---|---|
| published | 98 | 23 | 0.235 | 0.138-0.333 | 0.061 (6) | 0.0019 |
| + written records (MEMA, Worcester city records, NWS, curated) | 123 | 33 | 0.268 | 0.163-0.366 | 0.081 (10) | 0.0019 |
| + also 311 calls and crash records | 142 | 37 | 0.261 | 0.156-0.351 | 0.070 (10) | 0.0019 |

The published row reproduces the published 23.5 % exactly, so the rescoring is sound. Adding the 25 written-record sites moves the rate
by +3.3 points, under the ~5 point noise level: the published score was neither flattered nor hurt by the reports it left out. The 19
extra 311/crash sites are hit at about the same rate (4 of 19).

Calibration storm sep2023 (report only, not part of the decision): published 39.2 % (31/79), + written records including the
unused MEMA DR-4780 rows 38.4 % (33/86), + 311/crashes 33.3 % (33/99). The 13 extra 311/crash sites in that storm are all missed.

**Decision:** tests already running (culvert sizes, soak-in, leave-one-storm-out) are judged on the published labels they were
registered with. From the next test on, the 3 % headline is scored on published + written records (123 sites, baseline **26.8 %**,
red-line 8.1 %), with the 311/crash set shown beside it. The scoring default switches (`SCORE_AUDIT=1`) once those three tests are scored.
