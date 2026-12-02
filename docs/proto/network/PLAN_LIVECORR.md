# Pre-registration (frozen 2 Dec 2026): live correction from reported flood closures (TAB_BOARD request 26 Nov, item b)

Status: **frozen 2 Dec 2026** as written below (D2 of `claude/model_colab/2026-12-02_Prompt_Next_Steps_Mo_Delegated.md`, Mo-delegated), as a
**reporting-only variant**. Drafted 1 Dec; no word of the rule below changed at freezing. Nothing in the live model changes; any live use needs
Mo's yes after the result.
Companion to `PLAN_WORKZONES.md` (item a).

## Why
During a storm the forecast keeps its own closure list even after a road is reported flooded. Two corrections are possible:
1. **Observed closure → closed.** A segment with a reported flood closure is closed for the access and delay step, whatever the model said.
   This needs no test of skill (it is an observation), only a matching check.
2. **Raise the risk nearby.** A reported closure says the storm is hitting that area harder than forecast. The claim to test is that
   segments near a reported site (along the network or in the same small catchment) are more likely to be reported next.

## Data reality (checked 1 Dec)
- MassDOT roadway events have been archived every 10 min since October (`docs/proto/obs/massdot_events/`). In the 4 forward-test storms
  so far there were **0 flood-class events in District 3** (`docs/proto/prospective/MASSDOT_CHECK.md`). Live events alone cannot set or
  test a rule for many months.
- Past storms have time-stamped report labels (NWS local storm reports, NOAA Storm Events, MassDOT events where archived, DPW lists for
  Leominster and Lunenburg on 11 Sep 2023).
- Therefore: the rule for (2) is **set on the development storms only** (Leominster 11 Sep 2023, Aug 2021) and **tested once on the held-out
  District 3 storms** in time order (a report "arrives" at its report time; only reports before time t may be used at t). Locked storms stay
  locked.

## Rule (to be frozen)
1. **Inputs at time t:** reports with a report time ≤ t that pass the forward-test flood word rule, matched to segments by the 30 m rule
   (as `MASSDOT_EVENTS_PREREG.md` §2).
2. **Correction (1):** matched segments get P = 1 from their report time for the access and delay step, in a second variant
   ("with reports"); the forecast-only line stays the main line.
3. **Correction (2), one candidate, chosen on the development storms only:** segments within **k network hops** (k from {1, 2, 3}) or
   within the **same HUC12 catchment** of a reported site get their P raised by a factor f (f from {1.5, 2}); k, catchment vs hops and f
   are fixed on the development storms and written down before the held-out run.
4. Output: an updated ranked list every 30 min of the storm; no change to flood depths.

## Test (held-out storms, run once)
- Unit: each held-out storm with ≥ 2 time-stamped report sites in District 3.
- Score: of the report sites that arrive **after** the first report, the share that lands in the top 3 % of segments, ranked by the
  corrected P versus the forecast-only P at the same time (paired by storm).
- **Pass:** corrected recall higher on at least 2 of 3 storms with an increase ≥ 0.05 pooled, **and** flagged segments up ≤ 1.5×. Fewer than 3
  usable storms → report descriptively, no claim.
- Matching check for (1): 20 matched report-segment pairs inspected on the aerial; pass ≥ 18 of 20.

## Caveats written now
- Report times are when people reported, not when the water arrived; NWS times are often rounded.
- The held-out report sites have been looked at before (district misses diagnosis, 30 Nov), so this test re-uses seen labels; the result is
  reported with that caveat. Only the forward test gives clean labels.
- Reporting only for the first 3 forward-test storms after adoption; any public display needs Mo's yes and screenshots.

## Not in scope
Removing work zones (item a). Changing the flood engine or the closure threshold.
