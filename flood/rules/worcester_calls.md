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

## Read once, 2 Jan 2027 12:47Z (results/worcester_calls.json): WON by the mark, and not because of the water
| of 100, first 3 % of Worcester's roads | 359 calls | 265 places once |
|---|---|---|
| new ranking | 22.3 | 17.7 |
| the same without water | 20.9 | 17.4 |
| water alone | 16.2 | 12.8 |
| longest roads | 15.5 | 14.5 |
| length x cars | 14.5 | 13.2 |
| old model | 14.5 | 12.8 |
| busiest roads | 3.6 | 4.2 |
| chance by number 3.0; calls spread evenly along the roads would give the new ranking 11.0 and length x cars 12.3 | | |
Ranking minus length x cars: calls +7.8 (3.0 to 12.4), places +4.5 (1.8 to 8.5). Both above 0, so by the mark WON.
Ranking minus the same without water: +1.4 (-2.6 to 5.5) and +0.4 (-2.2 to 3.6). The water is NOT shown to help. 47 places against 46.
Like traffic and length: +7.0 (3.9 to 10.2) and +3.0 (1.9 to 6.5) over length x cars; over the same without water +2.2 (0.0 to 4.9) and +0.4.
How firm is it, looked at after the reading: (1) the range for places comes from drawing storms, as written; with the places themselves drawn it is -0.4 to +9.4, so places once is thin. (2) Against the longest roads, a better plain list here than length x cars, the lead is +6.8 (2.0 to 11.6) for calls and +3.3 (-2.0 to 8.6) for places. (3) 2015 to 2020 +10.3, 2021 to 2026 +4.1. (4) Places no earlier report names: +4.5 (-0.8 to 10.2). (5) On dry days, where no rain flood can be, the lead is +4.6: a part of it says which streets make people call and not which ones rain floods. (6) Length and drains alone, two facts and no model, find 20.9 and 17.4, as much as the ranking without water.
What it can't show: one city, calls and not measured water, where and not when; nothing about the other 76 towns.
What follows: the learned list stays as the way to choose roads, since it beats the traffic list by the mark written first. The model's water has now failed to add to it on the fire calls and here, and added 6 of 100 on the sealed storms with a range that the look called enough. It is not a reason to close a road by itself. Proposed to Mo: the list says where, the rain of 24 hours says when, the water is drawn as information; work on the water only where known floods stay dry, and this key is from now on a seen one.
