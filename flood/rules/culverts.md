# Brooks under roads: rules and results

Written 26 Dec 05:13Z, before any score.
Why: of the spots in Leominster (11 Sep 2023) that the new model misses and the old one catches, 16 of 16 are on a road with a mapped brook crossing (13 % of all roads have one, 38 % of roads as long). The model cut every crossing open, so any flow passed under the road. Real openings are small: the middle one surveyed in District 3 is 1 m wide.
What: `crossings: overtop` (pieces/steps.py). The flow of the brook comes from the moving water: what the square hands on in its highest hour, the smaller of the two sides of the road. The opening carries an orifice's flow with the water up to the lowest point of the road within 60 m (0.6 A sqrt(2 g (H - D/2)), a weir when not covered). The rest runs over the road like over a wide low dam (1.6 h^1.5 per metre along the road's own profile), and every road point under that level is wet.
Sizes: about 1,570 of the 9,393 crossings in District 3 are surveyed (NAACC, UMass, Marlborough). For the others the usual size: opening in m2 = 0.80 x km2 of land ^ 0.49, from 833 surveyed crossings (r 0.63; on a held-out half the middle is 0.97 of the truth and 59 % are within a factor of two). Bridges without a size, and unmeasured crossings with more than 10 km2 of land above, are taken as big enough. Nothing here is fitted to flood reports.
Left out on purpose: the water that a small opening holds back upstream (the old model tried that and ponded far too much, 22.4 against 23.5 %), and blocked or washed-out culverts.
It goes into the base if the mean of the similar-traffic and by-length scores over the two building storms goes up. If it goes down, it stays out as a switch.
Later check: the six crossings in District 3 for which USGS published surveyed hydraulic models (docs/proto/culverts/USGS_XING30.md).

## First look on two basins, 26 Dec 05:26Z
Leominster, 11 Sep 2023 (basin 010700040103, the rest of the storm from the run before): 42 of its roads have a brook more than 15 cm over them, and 35 % of the ones in the test were reported. No other group comes close: 25 % of roads with 60 m or more of water in the street, 3 % of dry roads.
| all / similar traffic / by length | Leominster, Sep 2023 | Worcester, Aug 2021 |
|---|---|---|
| every crossing open | 26.7 / 24.4 / 22.1 | 40.0 / 38.2 / 32.7 |
| water over the road, counted in metres | 27.9 / 25.6 / 20.9 | 40.0 / 38.2 / 32.7 |
| the same, and 60 m more for each brook over the road | 36.0 / 30.2 / 29.1 | 38.2 / 38.2 / 32.7 |
| 120 or 300 m more | 36.0 / 29.1 / 25.6 | 38.2 / 38.2 / 32.7 |
In Worcester none of the 18 roads with a brook over them was reported (about 1 would be by chance), and the score does not change.
A brook over the road counted only as a few wet metres, though the water there is fast and closes the road, so it gets 60 m more, the length of road the step looks at on each side. Chosen among three values on these two storms: that is a choice made on road reports, and is counted as such.
By the rule the piece goes in: mean of the two fair scores 29.4 before, 32.6 after.
(Times in these rule files on 26 Dec were first written by feel, up to five hours too late; at 05:35Z they were set to the time of the commit that holds them.)

06:06Z, two faults seen in the list of overtopped crossings, not in the scores. (1) In the middle of Worcester brooks run in buried channels; the lidar shows no bed beside the road, so the opening got almost no head. Now a pipe has at least 30 cm of cover above it. (2) Where the size is not surveyed, the land above was sometimes read in the wrong square (3 m3/s from 0.02 km2). Now the land above is at least the flow divided by 10 m3/s per km2, which is 36 mm in an hour with all of it running off.
Overtopped by more than 15 cm: Leominster 42 -> 29 crossings (37 % of these roads reported), Worcester 24 -> 8. Scores with 60 m more: 36.0 / 31.4 / 29.1 and 38.2 / 38.2 / 32.7.
Both building storms whole, with the ground carrying 2 mm an hour (since left out, rules/rivers.md), all / similar traffic / by length: new model 38.3 / 32.6 / 27.0, old model 31.2 / 32.6 / 26.2, longest roads 19.9 / 17.0 / 6.4. Against the old model none of the three differences can be told from luck; against the longest and the busiest roads all three can.

## A bridge taken for a small culvert: found 30 Dec 2026, a switch for the next version
Seven roads closed on 28 December only because of the culvert step, and all seven cross a river on a big bridge (Boulder Drive and Laurel Street in Fitchburg, one each in Grafton, Northbridge, Townsend, Uxbridge and Framingham). The list of crossings holds two records there: the bridge, and a second one without a size, which gets the usual culvert for the land above and sends a whole river over the road. In District 3 200 of 9,393 records are such seconds, within 100 m of a mapped bridge.
Switch: crossings.overtop {bridges: 100} passes them over (steps.second_records, with its test). It is OFF in every experiment, and the sealed runs go without it, because their version is frozen. The page leaves the false water out by itself (site/heights.at_bridge).
Before it goes into a version: on the two building storms the roads that change are only roads within 100 m of a mapped bridge, and none of them has a flood report that names water over the bridge.
