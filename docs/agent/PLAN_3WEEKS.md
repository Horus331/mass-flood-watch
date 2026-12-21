# Mass Flood Watch: plan for 21 Dec 2026 - 10 Jan 2027 (figure: PLAN_3WEEKS.png)

Feature freeze: nothing new is built until MISS1 names the biggest cause of misses; then only that cause is fixed and tested once.

Week 1 (21-27 Dec)
1. MISS1 over the dev + 71 open storms (docs/proto/case/PREREG_MISS1.md) -> biggest cause + bar chart. Decision 23 Dec.
2. HWM2010 with river inflow (PREREG_HWM2010 amendment 1) -> does inflow close the low bias? Feeds MISS1's "stream stayed in banks".
3. Pre-register the fix for the biggest cause (rules before runs). If it is street pipes, the honest fix without pipe data is limited
   (road low spots / ponding on flat ground in the ranking); if ranking, a ranking fix; if small streams, the small-channel fix (VOL1/HAND v2).
4. 24 Dec forward test: shadow runs from 22 Dec 12Z, score after the storm with two label reads (~26-27 Dec).
Week 2 (28 Dec - 3 Jan)
5. 28 Dec forward test if the gate fires; score ~30-31 Dec.
6. Build and tune the fix on the open storms only.
7. Prof. Tao's 10/100-year road list: drop trails and unnamed segments; Wachusett dike check for Ash Street.
Week 3 (4-10 Jan)
8. One test on the 23 held-out storms, 3 % rate, aim 32 %. Decision ~6 Jan: adopt (live + changelog) or not.
9. CAL1 joint tuning on the resulting model (Ax, PREREG_CAL1.md).
10. Figures for the January advisor meeting: miss chart, Leominster map, forward-test results, before/after 3 % rate.

What could slip: the Turing queue over the holidays (24-25 Dec, 31 Dec - 1 Jan); the 28 Dec storm may not come; data replies slow
over the holidays; a pipes fix stays partial until pipe data arrives.
