# How fine must the water be? Rule written 27 Dec, before any run
Asked for: the smallest squares possible, a quarter of a metre if it can be done. What exists: the state's 2021 laser map gives one height per half metre. A quarter metre would be made up between two real heights, so half a metre is the finest true answer, and it is the reference here.
Places: two windows of 800 x 800 m, chosen before any run as the windows with the most reported flood spots of the two building storms (4 and 6): one in Leominster (September 2023), one in Worcester (August 2021).
Runs: the same water on the same ground four ways. (a) as the model works: squares of 20 m that keep the 2 m heights inside; (b) every 2 m square its own water; (c) every metre; (d) every half metre = the reference. Rain 40 mm in one hour that all runs off, then one dry hour. No drains, no soil, no water from outside, same roughness: only the size of the squares differs.
Read: the model's own number for a road, metres of it under more than 15 cm (points every 5 m along the road, deepest water within 4 m of the point), for every road with 50 m or more in the window (30 m off the rim).
1. Order: rank correlation of the roads with (d). 2. Wet points: share of the wet points of (d) that are found, and share of false ones.
GOOD ENOUGH = order 0.90 or more, found 80 % or more and false 20 % or less, in both windows. The coarsest way that is good enough is the right one. If (a) is not, the finest squares are used where a coarser pass shows water (the plan's "fine water in risky places"), and that is then tried on the building storms.

## Result, 27 Dec 10:12Z: 20 m and 2 m are NOT good enough, 1 m nearly, half a metre is the reference
| Against half a metre | Leominster: order, found, false | Worcester: order, found, false | Time for 0.64 km2 and 2 hours (2 cores) |
|---|---|---|---|
| 20 m squares with the 2 m heights inside (the model today) | 0.77, 0.32, 0.06 | 0.87, 0.63, 0.04 | 2 s |
| 2 m | 0.74, 0.55, 0.07 | 0.87, 0.71, 0.02 | 1 min |
| 1 m | 0.89, 0.80, 0.04 | 0.97, 0.86, 0.01 | 15 min |
| half a metre | 1 | 1 | 2 h 10 min |
What the coarse ways miss is water along the street itself: gutters and low spots narrower than 2 m. In the window as a whole the share of ground under 15 cm is the same from 2 m down (6.8, 6.9, 6.9 %); 20 m gives 5.9 % in Leominster.
Marks: order 0.90, found 80 %, false 20 %, in both windows. 1 m misses by a hair (order 0.89 in Leominster), 20 m and 2 m miss clearly.
A cheap way tried: the water of a coarse run laid on the half-metre ground. From 20 m it puts half of its wet points in the wrong place (false 0.48), from 2 m 0.40; from 1 m it works (found 0.96, false 0.09, order 0.94). Worcester: 0.87 / 0.77 / 0.13 from 20 m, 0.97 / 0.98 / 0.09 from 2 m, 0.99 / 0.99 / 0.02 from 1 m (order, found, false). So 1 m water read on half-metre ground passes the marks in both windows, at an eighth of the cost, and 2 m water does so in Worcester only. This way of reading was not in the rule; it is taken as the candidate for the trial, not as passed.
What this does not say: that finer water finds more REPORTED roads. 10 m squares did not (rules/flow.md). By the rule the fine squares are now tried on the building storms, only where the coarse pass shows water. Cost to plan with: 1 m is about 0.4 processor hours per 0.64 km2 and 2 hours of storm, so 1,500 places of 200 x 200 m through a 24-hour storm are about 450 hours: a night on Turing, not a live forecast on GitHub.

## The trial on the building storms: rule written 27 Dec, before any score of it is seen
First a quicker engine for squares with one height each (flood/plain.c, water.run_fine): the same equations, 4 times quicker on one processor than water.c (374 s against about 1,400 processor seconds for the 1 m window of Leominster), same number of steps, depths within 8 mm everywhere and 0.004 mm on average.
Where: every tile of 300 m (60 m of land around it) that one of the first 10 % of the roads of the big run passes through, August 2021 and September 2023: 2,509 tiles, 1 m squares (pieces/fine.py, jobs/fine_run.py).
Water: the three wettest hours, what the soil sheds and what the street pipes cannot take, from the same pieces as the big run. No river from above, no water from the pipes' ends: it is the water of the street itself, and it stands beside the big run, not in its place. Read on the 1 m ground, not on half a metre, because half-metre tiles are not in store.
The number of a road: metres under more than 15 cm on the fine squares.
Test: does its place among the roads with fine water add to the list of the second version (rank.second, weights kept as they are)? A road without a fine tile gets 0, and the middle is taken off, so that being chosen counts for nothing. Two weights only, the list and the fine water, fitted on one storm and read on the other, both ways. It GOES IN if the gain in log chance per report is above 0 in both directions and the range of all 141 spots (drawn within their storm) is above 0. Shown beside it: the three scores with and without.
(Changed before any fine water was read: in a rehearsal with random fine water the first form of this test, all fine roads put before all others with seven weights fitted on one storm, let the random water in. checks/fine_test.py rehearse now counts how often random water passes.)
If it does not go in, the finest squares have been given their fair try, and 20 m squares stay for the district.

### Read 28 Dec 05:15Z, all 54 parts: STAYS OUT
857 roads of August 2021 and 450 of September 2023 have fine water; 34 of 55 and 44 of 86 spots lie on them. Gain per report -0.002 and -0.003, together -0.003 (-0.009 to 0.003); the weight found for the fine water is -0.03 on one storm and 0.06 on the other, so nothing.
| Top 3 %, weights from the other storm | August 2021 | September 2023 |
|---|---|---|
| The list | 36.4 / 32.7 / 30.9 | 44.2 / 31.4 / 22.1 |
| The list with fine water | 36.4 / 32.7 / 29.1 | 44.2 / 32.6 / 23.3 |
In plain words: 1 m squares see the water along the street much better, and that does not tell which of the wet roads people report. The finest squares have had their fair try and 20 m squares, with the 2 m heights inside, stay for the district. Limits: only the first tenth of the roads had fine water, and only the street's own water, no brook from above.
