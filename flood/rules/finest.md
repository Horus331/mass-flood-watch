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
