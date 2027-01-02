# Worcester's street-flood calls: is the new ranking worth going on with?
Written 2 Jan 2027 12:44Z, before any call was set against any list of roads. Seen before: the number of calls by type, by year and by day, how many stand on the 30 busiest days, and that the city gives a street point for most. This test decides whether the road taken since December (learned ranking on top of a water model) goes on.

## The calls
Worcester's own open list of calls to the city, 2015 to 2026 (project file worcester_calls.csv.gz; credit City of Worcester). The file with the calls of test storms stays shut. Counted: type "Flooding Condition on Street", not cancelled, with a point, in a wet spell: the largest 24 hours of rain at Worcester airport ending on the day of the call is 10 mm or more (the same bound as the which-storm test). On dry days such a call is mostly a burst main. Blocked drains, washouts, manholes and basins that don't take water are left out.
Road: the nearest piece of ours that carries the street's name, within 150 m of the point; if none does, the nearest piece within 30 m; else the call is left out. Counted twice: every call, and every place once (place = one piece of road, whatever the number of calls and years).

## What was used to make the ranking, and goes out
1. The weights were fitted on two sets: August 2021 and September 2023 (truth/tuning.json) and 51 official storms (truth/more.json). August 2021 is Worcester's own calls. All calls in the hours of those storms, a day more on each side, go out.
2. The 90 open spots decided one choice (the better place of two models) and hold reports of Worcester's city app. A call within a day of such a storm and on or within 150 m of a road that carries one of its spots goes out as the same event.
What can't be taken out: the drains, tunnels and sags of the water model were shaped by looking at the Worcester basin in August 2021, and the places that flooded then flood again. So the test is, if anything, kind to the ranking. Places that no earlier report of ours names are read apart.

## The lists
All roads of Worcester on the page's road list without footpaths; the first 3 % by number. The ranking is the frozen one with the water of the ten-year storm (list D: weights of 28 December, the version on the page), the same list as in the fire-call test. Beside it: the same without water (its own frozen weights), length x cars, busiest roads, longest roads, the water alone, the old model's ten-year water, chance.

## What decides
Hits of the ranking minus hits of length x cars, per 100, with the 95 % range from drawing whole storms again 10,000 times (days with calls that touch are one storm).
- WON: the range is above 0 for calls AND for places counted once.
- LOST: the range is below 0 for either, or the difference is 0 or less for both.
- CAN'T TELL: everything else.
Read once. WON is needed to go on with the ranking as the way to choose roads. LOST or CAN'T TELL after this many calls means that what the water adds is too small to build on, and another road is proposed the same day.

## Told beside it, not deciding
1. Ranking minus the same without water, by the same test: does the water help?
2. The same lists inside groups of roads of like traffic and like length (five groups by cars, each cut in four by length; the first 3 % of each), and the first roads up to 3 % of all road length, because people on busy, long roads call more.
3. 5 % and 10 % of the roads. Places no earlier report names. All wet calls of all three water types (street, basin not taking water, manhole). Calls on dry days as a control: the water should not help there.
4. What it can't show: one city, calls and not measured water, where and not when. Nothing yet about the other 76 towns.

## Counted 12:45Z, before any list was opened
750 calls "Flooding Condition on Street" in the file that may be used: 124 cancelled, 11 with no road of that name, 9 in a storm the weights were fitted on, 9 the same event as an open spot, 238 on dry days. Left: 359 calls on 265 places in 137 storms; the busiest storm has 35 of them, the busiest place 6. (The 1,009 in the project file's notes count the test storms too; those stay shut.) Worcester has 4,372 roads, 131 on a list of 3 %.
