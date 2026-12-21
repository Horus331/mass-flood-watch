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
