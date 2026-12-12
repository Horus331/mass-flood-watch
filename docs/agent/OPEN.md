# Open work (Mass Flood Watch agent notes)

Updated 12 Dec 2026 15:25 UTC. Newest first. Remove an item once it is done.

## Hourly autopilot hand-offs (Mo approved 12 Dec, 15:03Z)
- The autopilot routine is read-only from 10:43 AM ET. It posts "Autopilot hand-off:" to the Mass Flood Watch task; that thread saves it
  (docs/agent/AUTOPILOT_LOG.md, BACKLOG/CLAIMS, the plan under its pre-registered checks, Turing jobs). Same go-live rules.

## Live culvert check (done 12 Dec)
- `suspect_culverts` in proto/live_feeds.py. Better fix still open: culvert drainage area over reach total drainage area
  (NLDI `tot` TOT_BASIN_AREA in map-comids, run on Actions; only 5 culverts have drn_km2 today).

## Segment split v2 live (Mo's yes, 12 Dec): finish the rollout
- Live now: Sept 2023 District replay (`docs/site/data/d3_sep2023/stretches.json`, Turing) and every new forecast cycle (forecast.yml,
  forecast_d3.slurm write `stretches.json`).
- Done 12 Dec 15:25Z: Turing stretches copied into the nine replay packs that have closures (aug2023_metrowest, jun2020_northbridge,
  leominster_sep2023, nov2026_worcester, sep2018_fitchburg, sep2018m_milford, sep2021_worcester, sep2022_webster, worcester_aug2021;
  the other four have none). Sept 2021 District v2 figures published (cascade.json, SPLIT_ACCESS_DIFF.md, RESULT.md, CHANGELOG).
  Known: about a third of stretch segments have no 30 cm piece in the pack, same as the live Sept 2023 District file; the viewer only
  draws a stretch while the pack itself shows the segment closed.
- Method text done 12 Dec: model tree access node (tree.json edited by hand: `python proto/model_tree.py build` fails on a pre-existing
  resolver error, LF_CN_AMC is an expression in forecast.yml since 4 Dec); How it works already says the flooded stretch is removed.
- Still open: recompute RDI (docs/proto/network/RDI_RESULT.md, marked as v1) with v2 on Turing; fix the model_tree resolver. Never Paper 1.
- Access figures are computed on Turing only (the projection differs ~21 cm elsewhere; `docs/proto/turing/envcheck_gap/`).
