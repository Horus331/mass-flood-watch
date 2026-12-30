# Rivers from the basins above: rules written 20:45Z, 25 Dec 2026
September 2023: 8 basins down to the North Nashua and Nashua. August 2021: 5 basins down the Blackstone. One change against the base: inflow from_above.
Kept if the mean of the two scores (length over 15 cm) on the building storms does not fall by more than 1 point, because rivers are physics that has to be there for roads along big rivers, and the March 2010 marks test them directly (rules/marks2010.md). Left out if it falls more, until I know why.

## Result of the first trial, 21:35Z
On the building storms, length over 15 cm: with rivers 34.8 / 29.8, without 34.0 / 31.2. Mean 32.3 against 32.6: kept by the rule above. The 10 m trial is in rules/squares.md.
But the rivers themselves are wrong, seen beside the gauges:
| River | Measured | Model |
|---|---|---|
| North Nashua near Leominster (285 km2), Sep 2023 | 156 m3/s at hour 12 | 98 at hour 26, a little further down |
| Blackstone at Millbury (185 km2), Aug 2021 | 68 at hour 8 | 9 at hour 7 |
Enough water is made (16.5 mm in the Worcester basin, 13 mm measured in the river), but 11 mm of it is still on the ground after 31 hours, most of it in the valley of the buried Mill Brook.
Why: the lidar sees the water surface of a river, not its bed, and a street where a river runs in a pipe; our cut was 4 m wide whatever the river; and rivers had the roughness of a meadow.

## Rivers as wide and deep as they are: rules written 21:55Z, before any big river was run with it
Every brook and river gets the width and depth of a Massachusetts river with that much land above it (terrain.channel): width by Bent and Waite 2013, depth by the line through the 365 crossings of the Massachusetts Stream Crossings Project. The bed lies that deep below the ground just beside the river, unless the lidar already saw it lower. Roughness 0.04 in squares with a brook or river, 0.08 elsewhere, both textbook numbers.
Seen before this was written: only Gates Brook (Aug 2021 3.36 against 3.17 m3/s in the same hour; Sep 2023 1.49 against 1.04).
Building: the three runs in experiments/gauges_dev.json. Judged on experiments/gauges_judge.json: 9 other gauges in 6 storms, and the same three in their other storms. Rivers held back by flood-control dams or by Wachusett are left out (Barre Falls, West Hill, Westville, East Brimfield, Birch Hill, Clinton), and so are Lake Quinsigamond and Lake Cochituate.
Usable: the river rose 1 mm or more. A run where it did not is shown and judged on this: the model must not rise more than 1 mm either.
Pass marks: (1) highest flow within half to twice the measured one in at least 70 % of usable runs; (2) its hour within 3 hours, or within a fifth of the measured time to peak, in at least 70 %; (3) the middle of model / measured highest flow between 0.75 and 1.33.

## Building runs, 22:03Z
North Nashua near Leominster, Sep 2023: 151 against 148 m3/s, hour 14 against 12, 29.2 mm against 27.8 (it was 98 at hour 26). At Fitchburg, higher up: 72 against 39, hour 12 against 9, 22.7 mm against 15.9 (city reservoirs above it, not in the model).
Blackstone at Millbury, Aug 2021: 18.7 against 65, hour 7 against 8, 5.2 mm against 12.4: still far too low. A trace down the bed of Mill Brook shows why: where the bed goes from square to square over a corner, the water finds only a slit. Changed, 22:12Z: beds go over the sides of squares only. In the Worcester basin 11.6 mm now leave in 31 hours, before 9.2, and before the wide beds 5.3. The three building runs go again; the judging runs have not started.

## Water held back at bends: found 23:15Z
Three building runs with the beds over the sides only: North Nashua near Leominster 161 against 148 m3/s (hour 14 against 12), Fitchburg 74 against 39 (12 against 9), Blackstone at Millbury still 20 against 65.
The Worcester basin alone was then run with the limit on speed at 3, at 6 and at none. It sent down at most 24, 33 and 18 m3/s. A limit that is loosened cannot make a river slower, so the engine itself was wrong. The scheme smooths the flow along its own direction a little at every step, against ripples (de Almeida et al. 2012). Where a brook turns, the squares ahead and behind carry nothing in that direction, so a fifth of the flow was lost to smoothing at every step, and the shorter the step the worse. A made-up brook with a turn at every second square stood 0.72 to 0.85 m deep where the straight one stood 0.40 m.
Now the smoothing works only where both neighbours carry a like flow, as on open slopes. The made-up brook stands 0.41 m deep, bends or not, at any limit on speed (tests/test_water.py). The Worcester basin now sends down 50 to 60 m3/s at hour 6 to 8, and runs 3 to 5 times faster.
Everything run before this (the road test, looks 16 and 17, the building storms, the first reading of the 2010 marks, the three small streams) was run with the fault. It touched water in brooks, much less water on open streets.
Two more changes from the same search stay in: a bed falls evenly between the spots where the lidar saw it, not in steps, and street pipes with room left take in water that stands on the paving.
Deeper built channels in towns were an attempt to mend the same miss by another road. They are off in the base. Tried once more on the three building runs (experiments/built.yaml): kept only if the Blackstone comes at least a tenth closer to its measured peak and the North Nashua does not get worse.

## Building runs after the mend, 23:50Z
| River | Measured | Natural beds | Built channels in towns |
|---|---|---|---|
| North Nashua near Leominster, Sep 2023 | 148 m3/s at hour 12, 27.8 mm | 191 at 13, 32.7 mm | 188 at 14, 32.7 mm |
| North Nashua at Fitchburg, Sep 2023 | 39 at 9, 15.9 mm | 89 at 11, 25.2 mm | 104 at 12, 25.5 mm |
| Blackstone at Millbury, Aug 2021 | 65 at 8, 12.4 mm | 34 at 13, 8.6 mm | 41 at 11, 8.5 mm |
By the rule, the built channels stay: the Blackstone comes 8 m3/s, 12 % of its measured peak, closer, and the North Nashua near Leominster is no worse. Fitchburg, which the rule did not name, gets worse (its city reservoirs are not in the model).
A looser limit on speed (6 in place of 3) now changes the Worcester basin by 2 %, so the limit stays at 3.
Known weak spots before judging: too much water from Fitchburg's reservoir land, and the Blackstone still too low and late. No more changes before the judging runs. They start now, once.

## Slow soil water inside the moving water: rule written 26 Dec 00:35Z, with 4 of the 8 judged rivers known
Those four peak about 1.4 times too high in the middle and hours too early where the land is woods and wetland, with the total water about right. The same store as in rules/ground.md ("Slow soil water"), soil water held back K hours, is tried here with real channels: K = 0, 6, 12, 24.
Building runs: Nashoba Brook 01097300, Sevenmile 01175670 and Gates Brook 01095434, Sep 2023, 18 Dec 2023, 9 Jan 2024 and 22 Dec 2022. They are known now and count for nothing later. K is chosen by the mean of |ln(model / river)| of the highest flow plus |hours apart| / 12 over the runs that rose 1 mm or more.
It goes in if the best K is not 0 and beats 0 by a tenth or more. Then it is judged on storms and rivers not used so far, with the same three pass marks.

## The judging runs, 00:50Z: NOT passed, by one of the three marks
8 of 11 gauges were back (the 9th, the East Branch Swift, lies outside our lidar; Stillwater's run lost its connection; the Assabet, the Sudbury and the North Nashua near Leominster were stopped to start the runs below). 39 storms, 27 usable.
1. Highest flow within half to twice: 70 % (mark 70 %). 2. Hour near enough: 81 % (mark 70 %). 3. Middle of model / river 1.42 (mark 0.75 to 1.33): fails. The model peaks too high, most of all in December 2023 and where the land is woods and wetland. In 6 of 12 storms where the river did not rise the model rose.
## Slow soil water: result, 00:50Z
11 usable runs on the three building rivers, score (peak error + hours / 12): K = 0 1.12, 6 h 0.60, 12 h 0.63, 24 h 0.94. Middle of model / river: 2.16, 1.26, 1.16, 0.76. By the rule K = 6 goes into the base.
It is judged on five storms that no river run has used, the ones with most river water among the open storms left (2 Jul 2023, 6 Mar 2025, 1 May 2023, 6 Mar 2024, 14 Mar 2023), at the same 11 gauges and Gates Brook (experiments/gauges_judge2.json). Same three pass marks. No change before they are read.

## Second judging, 01:42Z: NOT passed, just short
11 of 12 gauges (the Sudbury was stopped), 53 storms, 45 usable. 1. Within half to twice 67 % (mark 70 %). 2. Hour near enough 62 % (mark 70 %). 3. Middle of model / river 0.91 (passes; it was 1.42).
1 May 2023 is far too low at nearly every river (0.1 to 0.5 of the measured), and its rivers peak at hour 5 to 7, before the model has made water.
## The storm files were cut in the middle of their rain: found 01:35Z
Each file began at the first hour of the storm window of the old project. In many storms rain was already falling: on 1 May 2023 10 mm fell in the 24 hours before, on 11 Sep 2023 14 mm. The soil knew that rain, the streets, brooks and rivers did not: they began dry. All files are made again; where 1 mm or more fell in the 24 hours before, they begin 24 hours earlier (prep/storm_runoff.py). The hours that were there before are the same to the last digit.
This touches the road test and the building storm of Sep 2023 too: both are run again.
Third judging, on five storms not used in any river run (2 Mar 2018, 25 Jan 2023, 11 Apr 2024, 16 Feb 2025, 4 May 2025), same 12 gauges, same three marks (experiments/gauges_judge3.json). This is the third set of storms, so a pass counts for less than a first one would; if it fails, the rivers go into the first version with their numbers written beside them, and I go on.

## Ponds behind their dams: rule written 26 Dec 01:46Z, before any run
Until now a brook was dug straight through every pond and its dam, so ponds held nothing back. There are hundreds of mill ponds and reservoirs in the district, and the rivers that still peak too high and too early (Nashoba Brook, the North Nashua at Fitchburg) have many.
Change: where the lidar saw water that is level over a hectare or more, the pond keeps that level, starts full (1.5 m deep, an assumption that only decides how easily water crosses it), and its dam is open down to that level, as wide as the brook. Nothing fitted. Real gates and drawdown before storms are not in it.
Building runs: Nashoba Brook 01097300, Sevenmile 01175670 and the North Nashua at Fitchburg 01094400, Sep 2023, 18 Dec 2023, 9 Jan 2024, 22 Dec 2022, with the mended storm files, with and without ponds. Score as for slow soil water: mean of |ln(model / river)| + |hours apart| / 12 over usable runs.
It goes in if the score does not get worse, because the dams are really there.
Result, 02:50Z: they stay out, as a switch (experiments/ponds.yaml). 9 usable runs, 0.819 with ponds, 0.808 without. Fitchburg was read in one storm only (18 Dec 2023: 70 with, 69 without, 47 measured), because a run takes 10 minutes. So ponds that start full hold back almost nothing, and are not the reason for the high peaks. The first try leaked: a dam that crosses a 20 m square cannot hold, since a square has one water level; the ground in such a square is now filled to the pond's level (tests/test_ponds.py). What real reservoirs do before a storm (gates, a lower winter level) is still not in the model.

## Third judging, 02:50Z: NOT passed, far off
11 of 12 gauges, 51 storms, 25 usable. Within half to twice 24 %, hour near enough 72 %, middle of model / river 0.18. These are small storms (the rivers rose 1 to 5 mm), some with snow. The water is made too little and too little of it arrives.
The three judgings together, one sentence: in big storms (rivers up 5 mm or more) the highest flow is about right, in small ones it is far too low. As written before, the rivers go into the first version with these numbers beside them.

## Soil water under the ground: rule written 02:55Z, before any run
Why small storms are lost: soil water is put on top of the square it left, hours late, and in the runs 2 to 3 mm of water stays caught in the hollows of the lidar. Water that walks through the ground does not fill hollows on the hill: it comes out at the foot, at the brook. So its place was wrong, not only its hour.
Change: soil water comes out where the brook starts, as pipe water does (soil_under = 1), after 6 or 12 hours. Compared with the base (6 hours, on top).
Building runs, all seen before: Gates Brook, Nashoba Brook, Sevenmile, Sixmile (01163200) and Stillwater (01095220) in 8 storms, big and small (experiments/soil_on.json, soil_under6.json, soil_under12.json). Score: mean of |ln((model + e) / (river + e))| of the highest flow, e = 0.02 mm/h, plus hours apart / 12, at most 1. The best goes in if it beats the base by a tenth or more.
It also takes water off lawns and streets, so it must pass the road rule too: on the two building storms the mean of the two scores (length over 15 cm) may not fall by more than 1 point.
Result, 03:28Z: it stays out, as a switch. 35 usable runs: base 0.879, at the brook after 6 hours 0.829, after 12 hours 0.938. That is 6 % better, not the 10 % the rule asks. The base itself has a middle of model / river of 1.02 on these 35.

## Rivers that already flow, and files that go on after the rain: rule written 26 Dec 04:04Z, before the run
Found while asking why small storms come out far too low: (1) many storm files end a few hours after the rain, before the river peaks; the checks now go on for 24 hours (data/after). (2) The model's rivers were empty at the start; real ones carry 0.001 to 0.06 m3/s per km2, eighty times more in a wet April than in a dry July. `start: flowing` gives every brook the middle flow of all our gauges at the storm's first hour, for 24 hours before the storm and all through it. That is known in a live forecast too. Nothing is fitted. (3) On 25 Jan 2023 the snow rule (below 0.5 C at the ground) kept 35 mm of rain as snow while every river rose: frozen storms are shown apart from now on; the forecast's own rain-or-snow type is the way to mend it later.
Flowing goes into the base unless the score of the seven gauges (as before: error of the peak plus error of the hour) is more than 2 % worse with it, because a river that flows is simply right. Both runs have the 24 hours after. On the roads of Worcester, August 2021, it changes nothing (36.4 / 38.2 with and without).

## The ground can only carry so much: rule written 26 Dec 05:08Z, before any run
Why: on 11 September 2023 in Leominster the soil piece sheds up to 40 mm in one hour, and the six-hour delay held all of it back. Water walks through the ground at a few mm an hour at most (steep wet hillsides: 1 to 5); the rest runs off on top. In small and winter storms the soil sheds less than that, so nothing changes there.
Trial: soil water up to c mm an hour takes the slow way, the rest runs off at once; c = 2 and 4, no other value. Decided on the seven gauges (score as before, 24 hours after the storm): the better c goes in if it is not more than 5 % worse than the base there and the two building storms on the roads (mean of the similar-traffic and by-length scores) are better. If it is better on the gauges too, all the more.
Result of flowing rivers, 05:46Z: 35 usable runs at five of the seven gauges (the last two were stopped to free machines): 0.807 with, 0.872 without, 7 % better; small storms 1.05 against 1.26, big ones 0.71 both. Highest flow within half to twice in 74 %, middle of model / river 1.02. It is in.
06:58Z, the three smallest gauges, 23 usable runs: base without a limit 0.856, 2 mm an hour 0.961 (12 % worse, big storms too high: 1.79), 4 mm an hour 0.896 (5 % worse, 1.57). So 2 is out, and its runs on the bigger gauges were stopped to free machines. 4 waits for the other four gauges.
On the roads, both building storms whole, 2 mm an hour with culverts: 38.3 / 32.6 / 27.0 (all, similar traffic, by length), the first time the new model is not under the old one there (31.2 / 32.6 / 26.2). August 2021 41.8 / 36.4 / 36.4, September 2023 36.0 / 30.2 / 20.9.
The whole open run is started now with 4 mm an hour, to save hours. If the four gauges say no, it is thrown away without being scored.
07:12Z: on the five gauges that have both (35 usable runs, the same ones the 0.807 was read on) 4 mm an hour gives 0.850, 5.3 % worse, just over the 5 % allowed. The rule says seven gauges, and the run without a limit was never made at 01163200 and 01094500, so those two are run now (seen_nolimit.json). The number over all seven decides, once, whichever way it falls; the limit stays 5 %.

## Thin water creeps through woods: rule written 26 Dec 07:12Z, before any result
Why: the six-hour delay is a fixed number for something physical. Thin water on a forest floor meets leaves and roots and is slow by itself; a sheet of heavy water is not. So give open land the roughness of a forest floor (0.3; books give 0.2 to 0.8), falling to the present value at 30 % paved within 250 m, and see whether the delay is still needed.
First look, one gauge only (Sevenmile 01175670; 18 Dec 2023, 2 Jul 2023, Sep 2023): 0.3 with the delay and 0.3 without it, against the base. This look decides nothing but whether it is worth the seven gauges. Known danger: the same roughness holds in the brook squares in the woods, so rivers may slow down too much.
It goes in on the same rule as the limit above: seven gauges not more than 5 % worse than the best version there, and the two building storms better on the roads.
First look at Sevenmile, 07:24Z, one storm so far (18 Dec 2023): 0.3 with the delay peaks at 11.8 at hour 42, measured 9.5 at hour 42 (without it 15.7 at hour 42; the delay without a limit 10.4 at hour 47). Worth the seven gauges. Both ways run there now (seen_woods, seen_woods_only).
Decided, 08:59Z, on all seven gauges, 44 usable runs: 0.900 with 4 mm an hour, 0.856 without a limit, 5.1 % worse. The mark was 5 %. IT STAYS OUT, by a hair, and so be it: the mark was set before. It is not only the mark: at Leominster, the place the idea came from, the North Nashua in Sep 2023 peaks at 146 m3/s without the limit and 179 with it; 147 was measured. The base is without a limit again (experiments/under_rate4.yaml keeps the switch).
Forest-floor roughness stays out too: with the delay and the limit 0.938 against 0.890 on six gauges, 5.4 % worse than the best; so it is out. Without the delay it is NOT settled: 0.873 against 0.856 on the first three gauges, 2 % worse, 23 runs. (I first wrote that this one had failed too, from a look at two gauges, and stopped its runs; that was wrong.) Its last four gauges and Sep 2023 on the roads are run again now, without the three storms whose files changed since (rain or snow), and the rule decides it.
The two building storms with the base as it now is, whole, culverts in: Aug 2021 41.8 / 40.0 / 36.4, Sep 2023 34.9 / 24.4 / 17.4 (old model 20.0 / 21.8 / 16.4 and 38.4 / 39.5 / 32.6). So Sep 2023 stays below the old model on the two fair scores. What the limit would have given there (2 mm: 30.2 / 20.9) is the price of keeping the rivers right.
The marks of March 2010 had run with the limit of 2 mm; they are run again with this base.
The whole open run starts now with this base. If the leaves without the delay pass, it is thrown away unscored and run again; if not, it is the second road test. Ideas that come after this go into the second version.
Decided, 10:50Z: leaves in place of the delay GO IN, by the rule. Gauges: all seven, 38 usable runs (without the three storms whose files changed): 0.873 against 0.832, 4.9 % worse, 5 allowed. Roads, building storms: Sep 2023 33.7 / 30.2 / 19.8 against 34.9 / 24.4 / 17.4, Aug 2021 the same; both together 36.9 / 34.0 / 26.2 against 37.6 / 30.5 / 24.8, old model 31.2 / 32.6 / 26.2; mean of the two fair scores 30.1 against 27.6.
Plainly: neither difference can be told from luck (gauges -0.05 to +0.11). On these same 38 runs the 4 mm limit scores 0.876, 5.3 % worse, so the choice of runs did not decide between the two. It is close to the mark, and the reason I am glad of it is another: two numbers without a measurement behind them (6 hours, 30 % paved) make room for one from the books (0.3, forest floor).
Weak spot to keep in mind: big storms at the gauges are worse with it (0.80 against 0.70), small ones better (1.05 against 1.16).
What was the base is now experiments/delay.yaml. The whole open run of 09:00Z was stopped unscored with 4 of 41 parts done, and starts again. From here on nothing changes in the first version until the second road test is read.
On the leaves, added after the decision, which stands: the exact figure is 4.95 %. It leans on one gauge: without Sevenmile, where the idea was first looked at, leaves are 11 % worse on the other six; without any other single gauge 2 to 6 %. And the road half rests on one storm, Leominster 2023. So this piece is the first one to question when the second version is built.

## A gauge reads what passes the gauge: change of the reading, 26 Dec 23:50Z
Until now the river of a check was all the water that left the basin, also over its rim. Rain on the rim squares left at once and counted as river: 5 to 20 m3/s in the hardest hour below the dams, where little else moved. Now only what leaves within 150 m of the lowest square of the rim counts; the share that leaves elsewhere is printed (5 to 6 % on the Sevenmile). The ground and the water are not touched, and neither is what one basin hands to the next.
The judgings above were read the old way. They are read once more with the base of the second version (experiments/dams_storm.yaml), the same gauges and storms, the same three marks, all together: gauges_again. It is a correction of the reading on storms already seen, not new evidence.

## The outlines above the gauges were too rough, 27 Dec 01:57Z
Found while asking why 15 to 28 % of the water of the larger basins leaves over the rim: the outlines in usgs_basins.json have a point every 450 m. The straight lines between cut across slopes, and what falls inside but beyond the real ridge runs out of the model instead of to the river. Two outlines hold the wrong land altogether: the French at Webster (70 % of it) and Priest Brook (2.5 times too much); neither is among the twelve judged gauges, the French is one of the four below dams.
Change (places.gauge_land): 250 m of ground is kept around every outline, so the ridge lies inside; what falls outside the ridge runs away outwards and is not read at the gauge. The full outlines are asked from USGS (jobs/usgs_outlines.py); the service answered "bad gateway" tonight, so the rough ones stay with their belt.
Seen on the Sevenmile (23 km2, three storms): 7 to 8 % more water at the gauge, highest flow 14.1 to 15.1, 9.6 to 10.3, 10.2 to 11.3 m3/s, same hours. That river was already 1.5 times too high, so this is not a gain in the score, only a right reading. gauges_again runs with it. Earlier river readings have this error in them, of the other sign than the rain on the rim.

27 Dec 07:20Z. The finer USGS outlines arrived (data/gauge_outlines.json, 32 of 33 gauges, a point every 150 m instead of 450; the question with the cut at the gauge still fails on their side, so these are whole stream catchments). For all twelve gauges of gauges_again they lie wholly inside the old outline plus the belt of 250 m, and the other way round. So the belt was enough, and gauges_again, already running with old outline plus belt, is not started again. Later runs use the new outlines, with the same belt. Priest Brook (125 km2 against 50) and the French at Webster (156 against 223) stay wrong in both and stay out of every check.

29 Dec 18:05Z, all 36 parts in (gauges_again: 12 gauges, 183 runs, 134 usable), base of the second version, the river read at the gauge and the wide belt: highest flow within half to twice in 65 % (mark 70), hour near enough in 68 % (mark 70), middle of model / river 0.87 (mark 0.75 to 1.33, met). NOT PASSED, two marks missed by 5 and 2 points. Without the 17 runs with cold rain, which the marks do not allow for: 64 %, 72 %, 0.90. Of the 49 storms after which the river did not rise the model rose in 15. Seen in the table: many rivers come 3 to 9 hours late at the larger gauges, and small storms come out too low. This is a reading of storms already seen, and it changes nothing in the frozen ranking.

## Rivers braked by the engine itself: found and mended 29 Dec, marks written 19:58Z before any gauge was read with it
Found on the website's forecast of the storm of 28 December: 1,529 closed roads, 93 of the first 150 joined to a river, River Road in Uxbridge 4.1 m under. The Blackstone carried the right water there (31 m3/s before the storm, about 110 at the top; measured at Northbridge just above 29 and 90) but stood at 65.5 m, where the lidar saw 61.0 on an ordinary day and the gauge upstream rose 1.4 m.
A straight, even river 40 m wide against Manning's formula (tests/test_long_river.py) shows why. In line with the grid it carried 118 % of what it should, at 20 degrees to the grid 41 %, in bends 66 %, and with the speed limit of 3 m/s, which all our runs have, about a quarter.
1. The mixing of a flow with its neighbours (a fifth at every step, against ripples) brakes a river wherever it changes from one row of squares to the next, more so the shorter the step. Now the share is that of the square the water crosses in the step (Sridharan et al. 2021); thin water on steep ground keeps the fifth.
2. The speed limit counted a river that fills part of a square as faster than it is, and choked the way out of every basin, which is always empty. Now it holds the water's own speed, and the way out counts as full.
3. A limit of 3 m/s still costs a third to a half of a river; 5 costs none to a fifth. The runs take about 1.7 times as long (experiments/free_rivers.yaml).
4. Only the row of squares the river's path takes was smooth (0.04); the rest of a wide river had the roughness of a forest floor (0.3). Now all squares that a river fills are smooth (experiments/whole_rivers.yaml).
Together, on 10 km of the Blackstone with steady water: 60.9 m at 31 m3/s and 62.6 at 110 (was 62.1 and above 64.9).
The engine file itself changed for 1 and 2, so runs from now on differ from all runs before, whatever their experiment. The first version, its sealed runs and the frozen ranking were computed with the braked engine and stay as they are.
Check on the gauges (gauges_free): the twelve gauges of gauges_again, the first five storms at each. The same three marks as before (highest flow within half to twice in 70 %, hour near enough in 70 %, middle of model / river 0.75 to 1.33), read next to the same 60 runs of gauges_again. It stays in the website and goes into the second version if it meets the marks, or if none of the three is worse than in gauges_again on those runs. These storms have all been seen before; this is a check of a repair, not new evidence. What I expect, and would be wrong about if it fails: the larger rivers peak earlier.

30 Dec 02:25Z, all 12 parts in, read once (52 usable runs of 60, the same for both): NOT PASSED.
| | braked engine | repaired engine | mark |
|---|---|---|---|
| highest flow within half to twice | 77 % | 63 % | 70 % |
| hour near enough | 83 % | 85 % | 70 % |
| middle of model / river | 1.08 | 1.52 | 0.75 to 1.33 |
| water of the storm, model / river, middle | 0.89 | 1.07 | no mark, looked at afterwards |
Two of the three are worse, so by the rule above it does not go into the second version as it stands. The repair itself is right physics (Manning's formula, tests/test_long_river.py) and brings the right amount of water, but it takes away a brake that hid another fault: the land hands its water to the rivers too quickly. The storm water is right, the peak is half as high again. What could hold water back in reality and is missing or too weak in the model: ponds, swamps and mill dams, water that goes through the soil, dams. My expectation written before (larger rivers peak earlier) came true, and that they would then be right did not.
The website keeps the repaired engine, because a braked river stands too high for the water it carries (Blackstone, 61.0 m in the lidar, 62.1 braked and 60.9 repaired at the same flow), and says which rivers are too deep. On the forecast of 28 December, against gauges nobody had used: six rivers without a dam above, all within half to twice, five within a fifth, the Blackstone at Millbury 1.9 times.

## Soil water walks through the ground again: rule written 30 Dec 02:55Z, before any run with it
Why: the repaired rivers bring the right water of a storm (1.07) with a peak half as high again (1.52) and two hours early. On 26 Dec the six hours that soil water took were taken out for the leaves in the woods, by a hair (4.95 % worse, 5 allowed), and with an engine that braked the rivers. The brake did part of the holding back. With the brake gone the reason for that choice is gone too.
Change (experiments/stored.yaml): the repaired version plus runoff.store as it stood before, slow_h 6 and town 30, both numbers from 26 Dec, nothing fitted again. The leaves stay.
A sketch first, on the 52 runs already read, no water run: the model's flow at the gauge held back by a store of K hours, with a quick share of 0.3. K 6: within half to twice 73 %, hour 85 %, middle 1.17; K 0: 63, 85, 1.52. K 4 to 12 all meet the marks, so the exact number matters little. It says "worth running" and nothing more, since these runs showed the fault.
Judged on other storms at the same twelve gauges (experiments/gauges_stored.json): the first four of gauges_again after the five already used, less than a quarter of the rain cold, the river rose 1 mm or more. 44 runs, none read with the repaired engine. The same three marks: highest flow within half to twice in 70 %, hour near enough in 70 %, middle of model / river 0.75 to 1.33. If a gauge run fails it is run again; nothing is read before all are in.
All three met: it goes into the second version, and into the website's next storms. Then the two building storms on the roads are shown beside the old numbers; if the mean of the two fair scores falls by more than 3 points there, it is said and the coordinator decides. Not met: it stays out, and the look at the sealed storms waits.
Small known danger: in a cloudburst (Leominster, 11 Sep 2023, 40 mm shed in an hour) the ground cannot carry six hours' water away underneath, and streets would stay too dry. The building storms show that.

30 Dec 06:45Z, the storm of 28 December 2026 on measured rain (repaired rivers, no soil store), against gauges up to 7:50 PM on the 29th: six rivers with no dam above, all between 0.71 and 1.28 times the measured peak, middle 1.16; the Blackstone at Millbury 82 against 65 m3/s (113 on forecast rain). Behind dams two of five within half to twice. One storm, a wet and even one; it does not undo the check above.

30 Dec 07:25Z, all 44 runs in, read once: PASSED, the first time that a version meets all three marks at the twelve gauges.
| the same 44 runs, storms not read before with a repaired engine | braked engine (second version) | repaired, with the soil store | mark |
|---|---|---|---|
| highest flow within half to twice | 61 % | 77 % | 70 % |
| hour near enough | 59 % | 73 % | 70 % |
| middle of model / river | 0.85 | 0.98 | 0.75 to 1.33 |
So it goes in (experiments/stored.yaml), and into the website's next storms. What it does not say: the middle half of the runs still spreads from 0.62 to 1.51 times; 1 May 2023 is far too low at most gauges, as it always was; only storms that raised the river are in it, and none with cold rain; the gauges and storms are old friends of the earlier versions, only this version had not been read on them.

## Does the river stand at the right height? Rule written 30 Dec 07:45Z, before any height was read with a repaired engine
The gauge check above reads flow and its hour. The fault that started all this was height: a braked river stands too high for the water it carries. So the version that passed (experiments/stored.yaml) is read on heights too, before any sealed key is opened. The coordinator asked for it, and is right.
1. The 64 surveyed marks of March 2010 (rules/marks2010.md, same ten jobs, same reading): experiments/marks_stored.json. The second version, braked, has 0.81 m mean absolute, middle +0.27 m, 42 % within half a metre. PASSED if the mean absolute error is no more than 0.90 m, still below the old model (1.49) and doing nothing (2.46), and the middle lies within 0.35 m of zero either way. Better than 0.81 is hoped for and not asked: those marks were met by a braked river with too little water, two faults that cancel.
2. The rise at the river gauges in the storm of 28 December 2026, on measured rain (experiments/site_dec28d.json): highest water minus the water in the hour before the storm, measured gauge height against the model's level in the 20 m square within 100 m of the gauge that carries most water (checks/gauge_rise.py). Counted: gauges in our basins with hourly heights, no flood-control dam or big reservoir above, a measured rise of 0.3 m or more. PASSED if the mean absolute error is no more than 0.5 m and the middle of model / measured lies between 0.75 and 1.33. Shown beside it, not deciding: the same for the run without the soil store (site_dec28c), and the gauges behind dams.
If either fails, the sealed storms may still be computed, but no key is opened before the fault is understood and the coordinator has agreed.
Limits of that pass, added 30 Dec 10:25Z after a check by the coordinator, worked out again here: by storm the middle of model / river is 0.33 on 1 May 2023 (11 runs) and 1.30 over the other five storms (33 runs; 88 % within half to twice). So 0.98 is the middle of one storm far too low and five about 30 % too high, not a river that is right everywhere. And none of the six storms is a cloudburst as strong as 11 September 2023: the soil sheds 86 mm there in its hardest hour and square, 10 to 29 mm in these six, up to 56 mm in the sealed ones. What six hours in the ground do to streets in a cloudburst is not tested here; the two building storms on the roads have to show it.

## The two building storms on the roads with the soil store, read 30 Dec 14:05Z (tuning_stored, all 22 parts; checks/two_storms.py)
All roads / similar traffic / by length, in the top 3 %, 141 reported places (55 in August 2021, 86 in September 2023):
| | both storms | Aug 2021 | Sep 2023 (Leominster) |
|---|---|---|---|
| new model, second version | 36.2 / 33.3 / 25.5 | 41.8 / 40.0 / 36.4 | 32.6 / 29.1 / 18.6 |
| new model, mended rivers and soil store | 29.8 / 28.4 / 24.8 | 38.2 / 40.0 / 34.5 | 24.4 / 20.9 / 18.6 |
| list A before (new and old together) | 39.0 / 38.3 / 27.2 | 38.2 / 32.7 / 30.9 | 39.5 / 41.9 / 24.9 |
| list A with the soil store | 38.3 / 34.0 / 28.1 | 36.4 / 30.9 / 29.1 | 39.5 / 36.0 / 27.4 |
| old model | 31.2 / 32.6 / 26.2 | 20.0 / 21.8 / 16.4 | 38.4 / 39.5 / 32.6 |
| length x cars | 22.7 / 10.6 / 5.7 | 23.6 / 5.5 / 9.1 | 22.1 / 14.0 / 3.5 |
| cars (busiest roads) | 13.5 / 5.4 / 5.0 | 14.5 / 5.5 / 7.3 | 12.8 / 5.3 / 3.5 |
Mean of the two fair scores: new model alone 29.4 -> 26.6 (2.8 down), list A 32.8 -> 31.1 (1.7 down). The rule said: more than 3 down goes to the coordinator. So it does not, but only just.
What it means: in the cloudburst of September 2023 the streets do come out drier: 15 km of road with 15 cm or more, 31 before. The new model alone finds 7 fewer of the 86 places there on the all-roads score. Right rivers were bought with some of the street water. These two storms built the model, so this is no test of it; the open and the sealed storms are.

Read 30 Dec 15:32Z, the rise at the gauges on 28 December 2026 (site_dec28d, all 11 parts; checks/gauge_rise.py): PASSED. 14 gauges without a dam that rose 0.3 m or more: mean absolute error 0.32 m (mark 0.50), middle of model / measured 1.23 (mark 0.75 to 1.33). Four rise 0.5 m or more too high: Assabet at Maynard 1.43 for 0.54, Ware at Barre Plains 1.16 for 0.36 (below Barre Falls Dam), Sudbury at Saxonville 1.86 for 1.12, Charles at Medway 1.37 for 0.88. Behind flood dams the model is wrong as known: it lets through what the dams held back. The other half of the height check, the 64 marks of March 2010, is still running; the first 15 marks, one of the two storms: 0.83 m off on average, middle 0.51 m too low.
