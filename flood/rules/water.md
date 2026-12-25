# Water engine: checks (25 Dec 2026)
Marks from the design: water in = water out within 1 %; made-up cases with known answers (flood/tests/test_water.py). Small-stream gauges and 2010 flood marks: not run yet.
1. Made-up cases: still lake, steady rain on slopes of 0.2 to 15 % (depth within 10 % of Manning's formula), a 2 m road bank, a dip with and without a drain, no rain. All pass. Water lost: under one part in a billion.
2. Same grid as LISFLOOD-FP 8.2 (3 x 3 km of Leominster, 40 mm in one hour, flat 10 m squares): wet over 10 cm in both 8,150 squares, ours only 380, LISFLOOD only 175; middle difference 1 cm.
3. Does the 2 m shape inside 10 m squares help? 1.2 x 1.2 km, LISFLOOD-FP at 2 m is the reference (15 minutes on 4 cores). Water over 15 cm: ours finds 87 % with 13 % false, overlap 0.77. LISFLOOD on plain 10 m squares, one depth per square, finds 66 % with 34 % false, overlap 0.50. (Its water level laid on the 2 m ground gives 92 % found and 75 % false; that is an unfair way to read it, so it is not used.)
Limits: check 3 is one place and one rain, with no soil loss and no drains; the reference is another model, not a measurement. On smooth slopes water arrives earlier than in reality, because a square's water gathers at its low side. On slopes over about 10 % with smooth ground, speed is capped (flow no faster than waves).
Our engine is about 5 times slower than LISFLOOD-FP on the same grid (96 s against 20 s).

## Crossings check: rule written 15:54Z, before looking
Mark from the design: 95 % of crossings let water through. Counted on whole basins (Tatnuck Brook in Worcester, Still River in the Nashua valley): mapped road and rail crossings with 0.25 km2 or more of land above them. A crossing lets water through if, after all openings are cut, the ground within 30 m of it can fill to at most 0.3 m before spilling on. The same count on the raw lidar is shown beside it.
Result, 15:57Z: passed. 219 crossings in the two basins, 97 % let water through in each. Raw lidar 21 and 24 %; mapped openings alone 84 and 54 %; with hidden culverts 92 and 76 %. The last step (brook beds) opens the way by construction, so this says the water is not blocked, not that each culvert has the right size.

## Speed cap tried, 16:17Z: not used
A few edges in a thousand set the time step for all. Holding every signal under 4, 3 or 2 m/s makes a run 2 to 4 times faster, but on Gates Brook the level then differs by up to 12, 14 and 29 cm in 99 of 100 wet squares (middle 0.3 to 0.6 cm) and the outflow by up to 12 %. That is too much to take without its own check. It stays as an option (fast=), off.

## Speed cap again, 16:22Z: against the reference instead of against ourselves
Same 1.2 km of Leominster, 2 m LISFLOOD-FP as the reference, one rain. 10 m squares, found / false over 10 cm: no cap 0.84 / 0.09, cap 4 m/s 0.82 / 0.08, cap 3 0.82 / 0.08, cap 2 0.82 / 0.08; over 30 cm 0.91 / 0.16, 0.91 / 0.14, 0.91 / 0.14, 0.90 / 0.15. Typical depth error 2.8 to 3.1 cm for all. So the capped runs are different, not worse.
20 m squares, for all caps: 0.70 / 0.15 and 0.82 / 0.25, typical error 7.4 to 7.6 cm. So 20 m is clearly coarser than 10 m, and the cap costs nothing there either.
Rule before use in the full run: Gates Brook, Sep 2023 and Sep 2015, cap 3: peak within 10 % of the run without a cap, and the same hour or one beside it.
Result, 16:24Z: Sep 2023 highest outflow 1.09 against 0.99 m3/s (+9.8 %), Sep 2015 1.77 against 1.61 (+9.4 %), same hours, same volume within 1.5 %. Just inside the mark. (With the river's line taken off, Sep 2015 is +10.3 %; the gauge says 1.50, between the two.) Cap 3 is used from now on in the full runs; the stream checks go on without it.

18:25Z, 25 Dec: the time loop is now in C (flood/water.c), because numba is missing on Turing and the big basins took over an hour. Same equations. Checked against the numba version before the swap: on a real basin (010700040204, 47 km2, the 8 hours around the worst hour of September 2023) the highest water differs by 1 mm at most over 117,305 squares and the outflow is the same to 3 decimals; the made-up cases all still pass. 59 s became 19 s on the same machine.

## Bends, 23:15Z
A fault in our engine: smoothing the flow along its own direction held water back wherever a brook turns. Mended, with a test (rules/rivers.md, "Water held back at bends"). The same 1.2 km of Leominster against LISFLOOD-FP at 2 m, 10 m squares, no cap, found / false: over 10 cm 0.82 / 0.08 (was 0.84 / 0.09), over 30 cm 0.91 / 0.14 (was 0.91 / 0.16). Open streets were hardly touched.
