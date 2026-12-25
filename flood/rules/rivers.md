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
Deeper built channels in towns were an attempt to mend the same miss by another road. They are off in the base. Tried once more on the three building runs (experiments/natural.yaml is without): kept only if the Blackstone comes at least a tenth closer to its measured peak and the North Nashua does not get worse.

## Building runs after the mend, 23:50Z
| River | Measured | Natural beds | Built channels in towns |
|---|---|---|---|
| North Nashua near Leominster, Sep 2023 | 148 m3/s at hour 12, 27.8 mm | 191 at 13, 32.7 mm | 188 at 14, 32.7 mm |
| North Nashua at Fitchburg, Sep 2023 | 39 at 9, 15.9 mm | 89 at 11, 25.2 mm | 104 at 12, 25.5 mm |
| Blackstone at Millbury, Aug 2021 | 65 at 8, 12.4 mm | 34 at 13, 8.6 mm | 41 at 11, 8.5 mm |
By the rule, the built channels stay: the Blackstone comes 8 m3/s, 12 % of its measured peak, closer, and the North Nashua near Leominster is no worse. Fitchburg, which the rule did not name, gets worse (its city reservoirs are not in the model).
A looser limit on speed (6 in place of 3) now changes the Worcester basin by 2 %, so the limit stays at 3.
Known weak spots before judging: too much water from Fitchburg's reservoir land, and the Blackstone still too low and late. No more changes before the judging runs. They start now, once.
