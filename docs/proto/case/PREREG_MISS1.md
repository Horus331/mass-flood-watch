# MISS1: why does the model miss reported flood sites? (written 21 Dec 2026, before any open-storm site list is read)

Feature freeze (21 Dec): no new physics feature is built or tuned until this analysis names the biggest cause of misses.

## Storms

- The 2 development storms (sep2023, aug2021) and the open event-database storms run at deployed settings
  (proto/turing/plans/open_base_v1.json, docs/proto/events_open/PREREG_OPEN1.md).
- Not used: the 23 held-out storms (they judge the fix once, against the 32 % aim, so their misses must not shape it),
  the 38 locked final-test storms (storms.csv final_test True) and the PROTOCOL-locked storms. The script refuses them.
- Labels: published + written records (SCORE_AUDIT=1), matched exactly as score_v2 matched them (segpd.json geometry).

## Cause of each miss (first rule that applies; fixed now)

A site is caught when any matched road segment is in the run's top 3 % (score_v2 ranking, seed 0 tie order).

1. ranked: the model put 0.10 m or more of water on a matched road, but other roads ranked higher. (Ranking or budget, not missing water.)
2. beside: 0.30 m or more within 60 m of the report, but under 0.10 m on the matched road. (Road matching, road height, or location.)
3. small_stream: dry; a mapped stream draining under 10 km2 within 150 m, a NAACC crossing within 100 m, or the report is a washout,
   culvert failure or bridge damage. (Small channel or crossing not represented on the 20 m grid.)
4. stream_low: dry; a larger mapped stream within 150 m. (Channel kept the water: channel shape, inflow or rain too low.)
5. street: dry; none of the above. (Storm pipes and catch basins, or ponding on flat ground; the model has no pipes.)

"Dry" means under 0.10 m on the road and under 0.30 m within 60 m. Stream lines: docs/drain/streams.json (channels of about 5 km2 and up),
so cause 5 is an upper bound for pipes.

Reported beside the cause, not used to assign it:
- static_caught: the static H x V x C score (proto/prospective_static_list.py formula, District features, ties by segment id) has a matched
  segment in its top 3 % of the same box.
- rain: where a per-segment rain file exists (features_<storm>.csv), the peak hour at the site against the median at caught sites.
- start: whether the run started dry (all base runs did; SPINUP_D3 was adopted for forecasts only).

## Output and decision

docs/proto/case/MISS1.{json,md}: misses by cause, pooled (each site counts once) and by storm, with a bootstrap over storms for the
share of the top cause. The biggest cause is the one with the most misses. If it is "ranked", the next fix is ranking, not physics.
The fix for the biggest cause is then pre-registered on its own and judged once by the 3 % rate on the 23 held-out storms (32 % aim).

The Sep 2023 Leominster case (SEP2023_LEOMINSTER.md, made earlier the same night with these same rules) is the worked example.

## Amendment 1 (21 Dec 2026, ~04:00Z): rain-window check, dry-box split, decision rule

Disclosure: the per-site files of 62 open storms landed at 03:34Z, and the read-only autopilot ran this script on them at 03:45Z
(preview: "street" 218 of 306 misses). It also found the input fault below. The thread had not read the open-storm sites. The cause
rules above do not change; this amendment adds an input check and fixes the decision rule before the 23 Dec decision.

1. Input check. An open run is a rain-window fault when its box got less than half the District 3 median station total of its linked
   rain event (flood_meta rain_total_max_mm < 0.5 x storms.csv rain_total_p50_in x 25.4). 19 of the 62 runs fail it (the window rule
   t0 = first report - 12 h opened after the rain). Their storms are rerun under PREREG_OPEN1 Amendment 3 (same rule as Amendment 2).
2. Three views, all reported: (a) all runs; (b) rain-OK runs only; (c) rain-OK runs plus the Amendment 3 reruns in place of the faulty ones.
   The 7 Amendment 2 reruns (open_a2_v1) count as open runs.
3. Dry-box split (descriptive, not a cause): a run is "box dry" when under 1 % of its segments have 0.10 m or more of water.
   Misses in box-dry runs are counted apart: there, the top 3 % is ordered by near-zero depth, so the location rules say little.
4. Decision rule. "street" is named the biggest cause only if it is the top cause in view (c) AND among misses outside box-dry runs.
   Otherwise the biggest cause is "model short of water" (box-dry runs, plus "stream_low" and "small_stream" outside them), and the
   fix to pre-register is the water-volume line (VOL1, then HAND v2). Cold-season storms whose rain fell as snow (LF_PHASE) stay as run.
5. Open runs have no written-record file, so their score_v2.json is their audit score; the script reads it when score_v2_audit1.json is absent.

## Amendment 2 (21 Dec 2026, ~06:55Z, before the 18 Amendment 3 reruns land): the verdict compares both branches

Disclosure: the provisional counts of 70 runs (including the 6 Amendment 2 reruns) were read by the thread at 05:05Z and by the
autopilot at 05:45Z and 06:45Z. Rule gap found in Amendment 1 point 4: it checks that "street" leads the location causes, but never
weighs it against its own other branch, "model short of water", although point 3 already says the location rules say little in
box-dry runs. This amendment replaces point 4; points 1-3 and 5 stand.

Counted in view (c) (rain-OK runs plus Amendment 3 reruns that pass the rain check; still-short reruns apart):
- STREET = "street" misses outside box-dry runs.
- WATER = all misses in box-dry runs + "small_stream" and "stream_low" misses outside box-dry runs.
- "ranked" and "beside" count for neither.

Verdict "street" only if all three hold; otherwise "model short of water":
1. STREET > WATER.
2. STREET > WATER with each storm left out in turn.
3. STREET > WATER without reports whose only type is other_damage (non-flood damage).
Also reported: a storm-clustered bootstrap interval (2,000 draws) for STREET - WATER.

If the verdict is "model short of water", the next step is VOL1 (rain volume reaching the box vs MRMS, and where the water goes),
pre-registered on its own before any routing or soak-in change. If "street", the fix must add a ranking signal (road low spots or
311 call history), since sinks cannot add water to a dry model (DRAINS, INLETS); it is tested first on aug2021 (development).
