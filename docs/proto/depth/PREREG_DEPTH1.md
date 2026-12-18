# DEPTH1: how close is the model's water level to measured water levels? (pre-registered 18 Dec 2026, before any DEPTH1 number)

**Why.** Mo asked (18 Dec 2026) to measure water-depth accuracy the way the Texas State group did: their poster compares modelled depth
with measured depths for one hurricane and reports MAE, RMSE, KGE, NSE and R², rated against Moriasi et al. (2015). Mass Flood Watch so far
scores only *which roads* close (the 3 % rate). DEPTH1 adds *how deep*, reported beside the 3 % headline. It decides nothing and tunes
nothing.

**What is measured.** At every USGS stream gauge inside a run box, `proto/score.py` (unchanged) already gives the observed and modelled
peak *stage rise* (peak level minus the level at the start of the run) and the peak water-surface elevation. Primary quantity: peak stage
rise in metres, one pair per gauge and storm. Secondary: peak water-surface elevation (m). The secondary numbers are shown with a warning:
gauges sit at very different heights, so R², NSE and KGE on raw elevations are inflated by the spread of the gauges, not by skill.

**Which runs.** Tier A (now): the deployed model's runs of the catalogue storms, `docs/proto/inflow/inflow_v1/inf1_*_base/score.json`
(25 storms; deployed settings). sep2023 is where the soak-in scale ×0.88 was set from two gauges (docs/proto/parity/BASELINE.md), so its
gauges are reported apart as "tuning gauges" and left out of the pooled numbers. Tier B (later): the 69 open storms, once USGS gauge
records for their boxes and dates are fetched and the kept runs are re-scored on Turing (same `proto/score.py`). Locked protocol storms and
the frozen final-test storms are never used.

**Rules fixed now.**
- A pair counts when both observed and modelled rise exist. Pairs whose observed record has a gap at the peak (`gap_flag`) are reported
  apart and left out of the pooled numbers.
- Metrics, pooled over pairs: n, mean error (bias), MAE, RMSE, R² (squared Pearson r), NSE (Nash and Sutcliffe 1970), KGE (Gupta et al.
  2009), and the number of gauges where the model shows no rise (< 0.05 m) while the river rose ≥ 0.3 m. Also per storm.
- Moriasi et al. (2015) ratings are quoted word for word from the paper only after it has been read; until then no rating word is used.
  Their thresholds were written for streamflow series, not for peak levels, so any rating is shown as a guide, not a pass mark.
- The Texas State figures are shown beside for context only: different place, different quantity (measured depths after one hurricane).
- Nothing here changes the model. Changes under about 5 points on the 3 % rate stay noise; DEPTH1 has no threshold of its own.

Script: `proto/depth_eval.py` → `docs/proto/depth/DEPTH1.json` and `DEPTH1.md`.

## Note added 18 Dec 2026 (after tier A, before tier B data)

Measured water depths already in the repo, found after tier A was written: the P3 road-depth table (`docs/proto/obs/DEPTH_OBS.md`,
rules fixed 3 Dec 2026) and its readout against the deployed 20 m runs (`DEPTH_OBS_RESULT_20m.md`: the model is below 22 of 24 bounded
road observations and above none, on sep2023, aug2021 and aug2023b). `proto/depth_table.py` applies the same fixed rules to every label we
hold in District 3: 24 rows with a depth bound over 8 storms (`road_depths_d3.csv`). USGS STN holds no high-water marks inside District 3
towns in the repo's copy (the 2010 marks are in southeast MA); `proto/depth_gauges_fetch.py stn` re-checks the live service. Tier B gauge
records: `proto/depth_gauges_fetch.py gauges` (workflow depth_obs.yml), then Turing kind gauge_rescore. Rules above unchanged.

### Note added 2026-12-18 14:45Z (before any model comparison with these marks)
The USGS STN service has no high-water marks inside District 3, but USGS Open-File Report 2010-1315 (Zarriello and Bent, doi 10.3133/ofr20101315) does: 67 of its 433 marks for the March-April 2010 flood sit in 19 District 3 towns (Sudbury River 33, Nashua River 16, Assabet River 13, Charles 3, Otter River 2), elevations in NAVD 88. They are kept as published (data/validation/ofr2010_1315/MA-HWMs.zip) and listed in docs/proto/depth/ofr2010_d3.csv. The model has no run for 2010 yet: its radar rain (MRMS) starts after 2010, so a 2010 replay needs another rain source. That replay is set out in its own plan before any number is looked at.
