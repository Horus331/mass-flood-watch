# River inflow at the box edge: pre-registration (written 12 Dec 2026, before any run of this test)

## Why
- Every scored and live box is a closed 20 x 20 km square: rain that falls upstream of the box never arrives. A river that enters the box
  carries none of its upstream water (`sim/colab/w9_lisflood.py`: "inflows: none"). This was tried only in Vermont (`vermont_jul2023/`)
  and never in District 3 (IMPROVE_20.md item 9).
- The model's river rises are low on 22 of 24 storms (`parity/BIAS_BY_STORM.md`). From the existing runs' `score.json` files
  (baseline runs only, read before this test, no candidate exists yet): median modelled / observed rise 0.34 over 72 gauge-storms; by
  drainage area < 30 km2 0.04, 30-100 km2 0.33, 100-300 km2 0.44, > 300 km2 0.67. Gauge basins reach outside their box (aug2021 box:
  64-81 % of the basin inside).
- Honest prior, written now: most missed road sites are on small streets where the water comes out of the drainage system
  (`district/MISSES.md`), so I expect the road gain to be small. The test is cheap (50 CPU runs) and closes the question either way.

## What changes (candidate arm `inflow`)
`LF_INFLOW=usgs LF_INFLOW_SCOPE=edge LF_INFLOW_DONOR=external LF_INFLOW_MIN_KM2=10`, everything else as live.
- `LF_INFLOW_SCOPE=edge` (new, `sim/colab/lf_inflow.py grid_entries`): every river that enters the box with at least 10 km2 upstream,
  found on the state channel grid (channels30, NHDPlus HR areas), not only the rivers above a scored gauge. Its NHDPlus V2 catchment comes
  from NLDI (the candidate whose basin area is closest to the grid area, within a factor 2; otherwise the entry is skipped and logged).
- Discharge: the existing `lf_inflow` donor rule (largest gauge upstream, else the first gauge downstream on the main stem; USGS 15-min
  discharge times the area ratio). `LF_INFLOW_DONOR=external`: never a gauge inside the box that the run is scored on.
- Point sources 3 cells inside the edge on the channel, as in Vermont.

**This arm uses observed river flow, so it is an upper bound, not a forecast.** It cannot go live as it is.

## Runs (`proto/turing/plans/inflow_v1.json`, made by `proto/turing/inflow_plan.py make`)
- Base arm = live settings (20 m, CN x 0.88, AMC II, 2 mm/h, LF_PARITY=1, T2 terrain, LF_PHASE=1, depth from rain onset), on the same
  catalogue boxes, hours and pinned commit as the candidate. Both arms on Turing's CPU (`run_inlets.slurm`), so they are paired.
- Storms: development sep2023, aug2021 (reported only); decision set held-out 23 (PROTOCOL v2). Locked storms are never run.

## Decision (all on held-out 23)
1. **Roads (decides):** PROTOCOL v2 §5a, k = 1, with `python proto/inlets_eval.py --dir docs/proto/inflow/inflow_v1` (run prefix `inf1`
   read as the candidate). All five conditions must hold.
2. **Gauges (reported, does not decide):** `python proto/inflow_gauges.py`: median modelled / observed rise and median |ln| per arm, by
   drainage area, and coverage (entries found, entries with a donor, upstream km2 fed).

## What a result means
- **§5a pass:** a forecast version is worth building. Stage B (its own pre-registration, before any run): the same entries, with flow from
  the National Water Model instead of gauges; it must pass §5a too before anything goes live.
- **§5a fail:** river inflow does not improve the road ranking even with observed flow, so no forecast version is built for roads. Nothing
  changes live. The gauge readout is still reported (it says how much of the low river rise is the closed box).

## Execution (fixed now)
- Base arms (indices 0-24) and the two development inflow runs (25-26) go first. The development inflow runs are a smoke test: they are
  read only for whether sources were built (log line "LF_INFLOW_SCOPE=edge: N rivers enter the box" and the sources count). No setting may
  change after them; only a code error that stops sources being built may be fixed (then noted here, before the held-out inflow runs).
- Held-out inflow runs (27-49) go after the smoke test.
- A held-out inflow run whose inflow step fails on web errors (log "LF_INFLOW failed") is re-run once with a new id; if it fails again it
  is scored as it is (no inflow), which counts against the candidate.

## Execution note, 12 Dec 2026 ~23:10 UTC (written before any held-out inflow run; no setting changed)
The two development smoke runs (sep2023, aug2021) found the rivers (7 and 6 grid entries) but built no source: on Turing the donor
step asked the USGS OGC API once or twice per candidate gauge and was held for over an hour by HTTP 429 (rate limit), and several
grid entries were dropped as "no matching NHDPlus V2 catchment" because the 30 m channel cell sat in a side catchment next to the
NHDPlus line (sep2023's 286 km2 east river among them). Both are code errors that stop sources being built. Fixes (code only):
1. Web calls move off Turing: `.github/workflows/inflow_prep.yml` runs `lf_inflow.py --prep` on GitHub Actions (with the repo's USGS
   key) and writes `docs/proto/inflow/prep/<storm>.json`; the Turing runs read it through `LF_INFLOW_PREP` and make no web calls.
   The entries, donors and hydrographs are built by the same `build_inflows` code with the same settings.
2. Donor gauges: drainage areas for all candidates now come from one bbox query, and discharge is fetched in choice order (largest
   upstream area first, nearest downstream first) until the first gauge with data. The chosen donor is the same as before.
3. Grid entry matching: when the NHDPlus catchment at the channel cell is under half the grid's upstream area, the next comids
   downstream (3 km) are tried too, with the same x2 tolerance.
The base runs (0-24) were made at the earlier code pin; the inflow-off path is unchanged by these fixes. The inflow runs (development
and held-out) are re-made at the new pin as plan `inflow_v2` with the same storms, boxes and settings plus `LF_INFLOW_PREP`, and are
scored against the same base runs: results go to docs/proto/inflow/inflow_v2, and `proto/inflow_join.py` copies the 25 base runs
(inflow_v1) and the 25 inflow runs (inflow_v2) into docs/proto/inflow/scored, which the decision command then reads
(`python proto/inlets_eval.py --dir docs/proto/inflow/scored`).
- Addendum 13 Dec 2026 ~02:20 UTC (still before any held-out inflow run): the inputs are made one storm per Actions job. Drainage areas of the
  candidate gauges come from the WaterServices site service (many gauges per request); the OGC bbox query paged through thousands of
  locations and used up the repository's shared USGS key quota, so the prep jobs no longer use the key. Same donor rule, same settings.
- Addendum 13 Dec 2026 ~03:00 UTC (before any held-out inflow run): candidate gauges' discharge is fetched in batches (OGC 10 per request,
  then one WaterServices request for the rest), because the old service answered one-at-a-time requests slowly (HTTP 503). Same values,
  same donor rule.
- Addendum 13 Dec 2026 ~04:15 UTC (before any held-out inflow run): a gauge whose discharge request got no answer (WaterServices HTTP 503
  after all retries) was treated like a gauge with no data, so a service outage could move the choice to the next gauge. Now a request
  that gets no answer is retried twice more after a pause; if it still gets none, the gauge is listed in `failed_ahead` of that entry and
  the storm is written as `<storm>.incomplete.json` and redone by the next dispatch, so every donor is chosen on real answers. All 25
  storms are prepared again with this rule; the one storm prepared before it (aug2023) is kept for comparison in prep/old_code.
  Downstream candidates with no drainage area in the site service are passed over without a request (they could never be chosen:
  the donor needs an area); asking the OGC API for their area paged through the state's locations into HTTP 429 for hours.
