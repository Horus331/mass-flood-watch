# Mass Flood Watch: plan for 25 Dec 2026 - 10 Jan 2027 (figure: PLAN_3WEEKS.png; revised 25 Dec 2026 11:27Z)

## Revision of 27 Dec (13:26Z, weekly review): LEARN1 moves to the rebuild task (docs/proto/rank/LEARN1_HANDOVER.md); this thread keeps the live site, the 28 Dec forecast and storm scoring, and does not open the 23 held-out storms. Items 1, 3 and 5 below are now the rebuild's.

## Revision of 25 Dec: the main line becomes a learned ranking (decided 25 Dec after Mo's call; physics tweaks stop)
Why: weeks of physics fixes all landed inside the noise; the 3 % rate is still 26.8 % (33/123). MISS1 (docs/proto/case/MISS1.md): of 292
misses (rain-checked view), 65 (about a fifth) are street-drainage misses where the model had water elsewhere in the box; most of the rest
sit in boxes where the model put almost no water anywhere ("short of water", 204); 73 % of all misses are at street locations. Going from
20 m to 10 m kept the same closure decision on 94.6-100 % of roads (RESULT_P1). The open-storm table (docs/proto/rank/RANK1_TABLE.md)
shows that combining the model's ranks with static and traffic ranks catches more report sites than any one alone.
So the physics model becomes one input layer of a learned ranking whose target is the flood reports.

Main line
1. LEARN1 (was RANK1), rules 26-27 Dec: a small learned ranking of road segments (logistic regression and shallow gradient-boosted trees,
   about 10 inputs): model water (p, depth, time over 30 cm), hazard (FEMA share, HAND v2, sink depth x upslope area), traffic counted once,
   road class, stream and culvert distance. Target: report sites (150 m clusters). Train and choose on the District 3 dev + open storms
   only (70 runs, 392 sites in MISS1), whole storms kept apart between training and checking (leave-storm-out).
2. Required comparisons on every check: equal3, static + traffic, traffic alone, the model alone. State plainly whether the physics layer
   adds anything (learned model with vs without the physics inputs), and whether reports lean toward busy roads (score within traffic
   tenths beside the normal rate).
3. Label check first (27-28 Dec): a learning curve (rate vs number of training storms). If it is still rising at the full set, the labels
   are too few; the fixes are more report sites (the 6 data requests Mo sends after the holidays; the fixed MassDOT log from 25 Dec;
   SeeClickFix history) checked against the data-requests Doc first.
4. Second test: Districts 4-6 (81 storms, 510 sites), as the protocol agreed with the advisor says: test only, nothing fitted on them.
   Their roads are OpenStreetMap with class-default traffic, so only the arm without traffic can be tested there.
5. One test on the 23 held-out storms, 5-7 Jan: 3 % rate against 32 % (40/123; now 26.8 %, 33/123), red-line rate and % roads flagged
   beside it; 34-39 hits = "not shown", not "no gain". Decision 7 Jan.

6. Stop rule, fixed 11:28Z 25 Dec before any training (Mo asked on a call for the plain truth from now on): if the learned ranking does not
   beat static hazard + traffic (the no-model ranking) at the 3 % budget on the leave-storm-out checks, with a storm-bootstrap interval
   that excludes 0, this road is not working either, and the report says so in its first line. The same holds at the held-out test.
   Edit 25 Dec 12:51Z, still before any run (cleaned labels make traffic alone stronger than static + traffic): the comparison is the BEST
   of static hazard + traffic and traffic alone. Printed beside the rule: its power on the final key (on the cleaned open key, about 92
   sites, SE about 3.9 points: a true +5 passes about 25 % of the time, +8 about 54 %, +10 about 73 %), so a miss reads "not shown with
   this few flood labels"; the number of clean labels is LEARN1's first check. The held-out baseline is restated on the clean key inside
   the one 5-7 Jan run, beside 33/123 on the old key, before any new arm is read.
   Edit 25 Dec 14:07Z, still before any run (checked on the rebuild branch's cleaned open key, flood/score.py, 39 storms, 90 sites: a plain
   list of busy roads scores 34.4 % on the headline but 6.4 % on the traffic-fair score; the old model 17.3 % and 12.7 %): LEARN1 must pass
   BOTH (a) the headline against the best of the busy-roads list and static + traffic, and (b) the traffic-fair score (top 3 % inside each of
   ten traffic groups, flood/score.py) against the busy-roads list, each with a storm-bootstrap interval excluding 0. Both scores are always
   printed. A gain on the headline alone says nothing about water. The shared key is the rebuild's flood/truth (its reading rule,
   RULE.md), with LABELS_OPEN_AUDIT.md Amendment 2 (midpoint re-placement) applied before it is frozen.
   Edit 26 Dec 03:04Z, still before any run (autopilot lead, reproduced here with flood/score.py on the cleaned open key, 39 storms, 90 sites;
   road length from docs/graph_segments.json): road length alone scores 24.4 % headline and 17.8 % traffic-fair, above the old model (17.3 /
   12.7); length x cars a day, with no water in it, scores 35.6 % and 15.6 %. So the no-water reference set for both (a) and (b) adds road
   length and length x traffic: LEARN1 passes only if it beats the BEST no-water list on each score (headline: busy roads, static + traffic,
   length, length x traffic; traffic-fair: busy roads, length, length x traffic), each with a storm-bootstrap interval excluding 0. Road
   length is also given to LEARN1 as an input, so a gain is not only "longer roads catch more reports". The 3 %-of-length budget (LEN_BUDGET1)
   stays printed beside both.
   Correction 26 Dec 03:51Z, still before any run (autopilot 03:45Z lead, reproduced with flood/score.py at rebuild ad2ff11b0): my 03:04Z
   "length x traffic" multiplied length by traffic.npz, which holds log10 of cars a day, and my length came from my own sum over
   docs/graph_segments.json. The reference lists are now the rebuild's committed files: baselines/length.npz 24.4 % headline / 18.4 %
   traffic-fair; baselines/length_traffic.npz (length x raw cars) 33.3 % / 21.3 %; length x log10 cars 35.6 % / 15.6 % (kept as a
   fourth list). The bar on each score is the best of all no-water lists on that score, so the traffic-fair bar is now 21.3 %, not 15.6 %.
   Whether a by-length score (3 % of road length) is a pass condition is left to the LEARN1 prereg; it stays printed.
7. Every model report opens with one plain line: are we on the right road or not, and why, even when the answer is bad.

Kept as planned: the 24 Dec storm score (26-27 Dec), the whole-District switch (SWITCH_D3, before the 28 Dec storm if its checks pass;
FC_ALLBOXES1 ships otherwise), the live-site fixes. Stopped: new physics tweaks (SPINUP_LONG1 and OBS_FILL1 only as SWITCH_D3 needs them).
Queued behind: the 1 m flagged-area test (FINE1M_FLAGGED), CAL1.

## Dates
- 25-27 Dec: storm capture; 24 Dec score with two label reads; SWITCH_D3 checks 3-6; LEARN1 rules written before any training.
- 27-28 Dec: feature table for the dev + open storms; label check (learning curve).
- 28 Dec: forward test if the gate fires; switch or FC_ALLBOXES1 live before it.
- 29 Dec - 3 Jan: train and choose on the dev + open storms (leave-storm-out); comparisons; Districts 4-6 test.
- 5-7 Jan: one held-out test. Decision 7 Jan: adopt (live + changelog), or say plainly what failed and what data would fix it.
- 7-10 Jan: figures for the January advisor meeting; the 1 m test if the queue allows.

What could slip: Turing over the holidays; the 28 Dec storm may not come; too few labels (step 3 says so early); street drainage stays a
known gap until pipe data arrives.

## Earlier plan (21-23 Dec, superseded 25 Dec)
### Revision of 23 Dec (Mo asked on a call why nothing is improving; the score is still 26.8 %)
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
