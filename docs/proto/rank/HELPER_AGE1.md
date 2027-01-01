# HELPER_AGE1: are the old model's saved helper files older than what they are used with? (1 Jan 2027 23:10Z; report only, from the autopilot)

Checks written beforehand: (a) every helper has a named source and build commit, or is listed as unknown; (b) for each that looks stale,
rebuild a copy beside it and count rows that differ by more than 4 cm or change road; (c) report only, change nothing live.

## (a) Inventory (file, build commit and date, source)

| helper | commit, date | source | older than what it is used with? |
|---|---|---|---|
| docs/graph_segments.json (road roster, 52,698 segments) | 58a3f9fbc, 17 Oct | MassDOT road inventory | it is the roster |
| docs/site/data/forecast_d3/network.json | 6766834fb, 6 Nov | proto/build_network.py from graph_segments | no (built after the roster) |
| docs/network/crossings_all.json | 917e48a7a, 21 Oct | crossing inventory + NAACC surveys + NBI | no |
| docs/network/nbi_ma.json | 0f1774273, 18 Oct | NBI structures | no |
| docs/network/facilities.json | aa296398c, 18 Oct | OSM | no |
| proto/data/inlets/massdot_inlets.csv.gz, massdot_conveyance.csv.gz | c01875e12, 31 Oct | MassDOT inlet / conveyance snapshot | no (LF_INLETS opt-in) |
| proto/data/massdot_repeat_flood_d3.csv | c2a18f391, 21 Oct | MassDOT repeat-flood list | no |
| docs/prone/flood_reports.json | 0f7338e44, 17 Oct | flood-prone roads, Districts 3-6 | no |
| docs/proto/ml/closure_lr_all.json | ccd890b9e, 22 Oct | closure_ml, 9 storms | learned model, off by default (PROTO_ML=0) |
| docs/proto/forecast/qmap.json | caf97f29b, 23 Oct | forecast_ens.py qmfit | not checked against newer rain; no newer fit exists |
| docs/proto/scoring/BASELINE_v2.json | aa92da2ab, 23 Oct | PROTOCOL.md | frozen on purpose |
| docs/proto/design/roads_10yr.csv | ee22933f4, 20 Dec | design_v1 / v1b runs (start water on lake cells) | YES: design_v3 (22 Dec, no start water on lake cells) is newer |

Road and ground heights: the old model keeps no saved road-height table; sim/colab/w9_lisflood.py samples the lidar ground and its crest
in every run, and the old model's ground has had no rebuild since. So the rebuild's BESIDE_STALE1 kind of fault cannot happen there.

## (b) The one stale-looking helper, rebuilt beside it

docs/proto/design/roads_10yr_v3.csv: the same merge (proto/design_rank.py, fixed home tile per road) over the 26 design_v3 10-year tiles.

- 6,248 roads in both; 93 (1.5 %) differ by more than 4 cm; 41 only in the old file, 13 only in the new one.
- Red line (p_close >= 0.5): 692 old, 710 new, 687 shared.

So the 10-year map used by DESIGN_VS_STORM1 is slightly stale, not badly. DESIGN_VS_STORM1's result (the fixed map ahead on every key,
every range including 0) is not re-run here; a re-run with roads_10yr_v3.csv would need its own check written first.

## (c) Nothing live changed. Held-out storms stay closed.
