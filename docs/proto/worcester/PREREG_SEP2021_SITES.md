# Worcester records, Sept 2021: site test rules (frozen 2 Dec 2026, before the records arrive)

D3 of `claude/model_colab/2026-12-02_Prompt_Next_Steps_Mo_Delegated.md` (Mo-delegated); second test case in `docs/proto/VALIDATION_PLAN.md` §4.
Source of labels: City of Worcester public-records request **W099082-113026** (DPW&P; 311 flooding requests, DPW work orders, closed-street
list for 18–20 Aug and 1–3 Sep 2021), answer due ~14 Dec 2026. **Nothing from it has been received or seen.** Reporting only.

## Storms
- **Scored: 1–3 Sep 2021 (Ida remnants, catalogue `sep2021`)**, a held-out District 3 storm.
- **Aug 2021 records (`aug2021`) are development data** (the storm informed October decisions): tabulated, never scored as a test.

## Which records count
1. Rows dated 1 Sep 2021 12:00 to 3 Sep 2021 23:59 local time (311 created date, work-order open date, closure start).
2. Flood-related: the text (type, description, comments, location) matches the forward-test word rule `FLOOD_RE` of
   `proto/storm_archive.py` and not `NOT_FLOOD` (water main, hydrant, sewer odor, ice). Closed-street rows count when their reason matches
   the rule; closures with no stated reason are listed, not scored.
3. Duplicates (same location within 150 m, any source) count once (a **site**, single-link 150 m clusters, as score_v2).

## Locating records (no tuning)
1. **Street address** → MassGIS address points (Worcester), exact number and street; if absent, the nearest address on the same street
   within 50 numbers, interpolated along the street. **Intersection** ("A St at B Ave") → the point on A nearest to B, accepted within
   150 m (as Marlborough). **Coordinates** given by the city → used as given.
2. A record that names only a street, or cannot be placed by step 1, is **unplaced**: counted and listed, not scored.
3. **Segments:** District 3 graph segments (`docs/graph_segments.json`) within **30 m** of the site point.
4. The locating code is written and run on the records **before** any model output is joined to them; the located table is committed first.

## Model runs scored
- **Deployed model:** whole-District 3 radar run with the live settings, `docs/proto/turing/dm_sep2021_ref/seg.json` (27 Nov 2026), or, if
  recalibration round 1 reaches its held-out stage first, its `rc_sep2021_<deployed>` run (same settings, same code as the winner);
  the result names which.
- **Any candidate model** (e.g. the recalibration winner) is scored with the same rules on its own sep2021 run, only if its settings were
  frozen before the records arrived.

## Measures (all reported)
1. **Sites caught:** a site with at least one matched segment at **P ≥ 0.5** (deployed closure rule). Count and share.
2. **Ranking:** within Worcester's segments in the run, sites hit when the top 3 % of segments by P are flagged; chance = 3 %; lift =
   recall / 0.03. Bootstrap over sites (2,000), 95 % interval.
3. Also listed, not scored: max P per site, peak depth, hours over 30 cm, source of each record.
4. **For a candidate vs the deployed model:** paired difference in sites caught and in top-3 % recall (bootstrap over sites); a candidate is
   "better here" if both differences are ≥ 0 and at least one interval excludes 0.

## Expectation written now
Most Worcester flood records will be drainage surcharge and street ponding on sloping streets, which the model does not represent
(no storm drains). Few sites are expected to be caught at P ≥ 0.5; the ranking measure is the more informative one.

## Disclosure
Worcester sites already in the NWS / NOAA / MassDOT label sets for sep2021 (those of the District run's strict sites that lie in Worcester) are reported separately
as "already known"; all other sites are new labels.
