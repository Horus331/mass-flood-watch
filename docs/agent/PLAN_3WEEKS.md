# Mass Flood Watch: plan for 21 Dec 2026 - 10 Jan 2027 (figure: PLAN_3WEEKS.png; revised 23 Dec 2026)

Feature freeze holds: one fix at a time, rules written before runs, judged once on the 23 held-out storms at the 3 % budget against 32 %.

## Revision of 23 Dec (Mo asked on a call why nothing is improving; the score is still 26.8 %)
- Done so far: MISS1 named "model short of water" (21 Dec); the volume fix VOL1 then adopted nothing (22 Dec). No more volume tweaks.
- The next fix is a **ranking / where-water-lands fix**, because of what the misses show. In the Sep 2023 Leominster case
  (docs/proto/case/SEP2023_LEOMINSTER.md), of 53 missed sites: 14 had water on the road (0.12-0.18 m) but ranked 153-247 with the cut at
  136 (a 5.5 % budget would catch them); 18 were dry in the model with a small stream or culvert next to the site; 17 point to street
  drainage (no pipe data); 3 had water within 60 m but not on the road; 1 a larger stream kept in its banks.
- **Decision point 7 Jan 2027.** If the ranking fix reaches 32 % on the held-out storms: live + changelog, then the joint settings tune
  (CAL1). If not: change approach, decided from the official-report open storms and the Districts 4-6 storms (not from the held-out 23).
  Correction 23 Dec 23:50Z: the static H×V×C score is 29.3 % (36/123) on the same 123 sites as the model's 26.8 % (33/123); the 31.6 %
  quoted earlier is on the 98 published sites only (docs/proto/scoring/STATIC_COMPARE.md). Static minus model on the 123 sites: -6.3 to
  +13.3 points, so static is not shown better. "Static as the base" is therefore an option to test, not a ready fallback.

## Week 1 (21-27 Dec)
1. MISS1 (done 21 Dec): biggest cause "short of water". VOL1 (done 22 Dec): not adopted.
2. HWM2010 with river inflow (PREREG_HWM2010 amendment 1).
3. HAND v2 built 23 Dec (checks pass; report sites sit at the 48th percentile of road HAND, so little gain expected on its own).
4. 24 Dec forward test: shadow runs from 22 Dec 12Z, score after the storm with two label reads (~26-27 Dec).
5. 26-27 Dec: pre-register RANK1, the ranking fix: rank road segments by the model's water together with the static H×V×C score and
   low-ground measures (HAND v2, sink depth x upslope area from SITEDEP1), with weights tuned on the open storms only.
## Week 2 (28 Dec - 3 Jan)
6. 28 Dec forward test if the gate fires; score ~30-31 Dec.
7. Build and tune RANK1 on the open storms only (no held-out storm touched).
8. Prof. Tao's 10/100-year road list: drop trails and unnamed segments; Wachusett dike check for Ash Street; hollow-road flag (HOLLOW1).
## Week 3 (4-10 Jan)
9. 5-7 Jan: one test on the 23 held-out storms, 3 % rate (red-line rate and % roads flagged beside it). **Decision 7 Jan**: adopt, or
   change approach as above.
10. Then CAL1 (if adopted) or the change of approach (if not), decided as above.
10b. After the 7 Jan step (Mo asked 25 Dec when we go finer than 20 m): queue a 1 m test only where the forecast flags risk (FINE1M_FLAGGED in the backlog); no Turing time before the ranking fix and the District switch are done; live only if it improves the result.
11. Figures for the January advisor meeting: miss chart, Leominster map, forward-test results, before/after 3 % rate.

What could slip: the Turing queue over the holidays (24-25 Dec, 31 Dec - 1 Jan); the 28 Dec storm may not come; data replies slow over
the holidays; street drainage stays a known gap until pipe data arrives.
