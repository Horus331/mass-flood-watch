# Flood heights of March 2010: rules written 17:35Z, 25 Dec 2026, before the new model ran any 2010 hour
Marks: 67 high-water marks surveyed by USGS (Zarriello and Bent 2010, doi 10.3133/ofr20101315), Sudbury 33, Nashua 16, Assabet 13, Charles 3, Otter 2, heights in NAVD88.
Storms: 12 to 18 March and 28 March to 3 April 2010, 132 hours each, AORC rain, soil from 60 days before, snow by the model's own simple rule.
Model: experiments/rivers.yaml, that is the base with rivers coming in from the basins above. 26 basins in 5 river systems, each after the ones above it. No setting is changed for this.
At each mark: the highest level of the two storms among squares within 60 m that held 10 cm of water or more. If none did, the mark is counted as dry and shown.
Shown: middle and mean error (model minus mark), mean absolute error, share within 0.5 m, by river, and the same for the old model (62 marks: mean error -1.23 m, mean absolute error 1.49 m, 21 % within 0.5 m; it had no river water from above) and for a do-nothing guess, the lowest lidar ground within 60 m.
Passed if the mean absolute error is below 1.0 m and below both of those.
Known limits: flood-control dams and reservoirs are cut open where a brook line passes, so they hold back nothing; water already in the river before the storm is only what the lidar surface shows; 20 m squares.

19:40Z, a fault found on the first river (Sudbury, storm of 12 to 18 March), 3 of its 4 basins done; the run was stopped. Water handed on got less on the way down (25.6 then 12.7 m3/s) and left the second basin at the very point where it came in: the river fell out again over the shared border, 300 m beside its entry.
Fix: along the border with a basin above, the edge is closed. Checked without any mark: 20 m3/s put in at the top of 010700050102 with no rain now runs 4.5 km down and leaves at the other end, all of it after about 30 hours (the reservoirs fill first).
I had seen the first 25 rows of marks when I stopped (levels mostly within 1 m, more too high than too low). No setting was changed because of them. All ten jobs run again from the start.
Marks without a surveyed height (three have none in the USGS table: USKNG, ARMDS1 and one with no name) do not count, as in the old test.

## First full reading, 21:52Z (8 of 10 jobs; the last two, on the Nashua, were stopped because the rivers are being mended)
60 of the 64 marks with a height. Highest level of the two storms, model minus mark:
| | Marks | Middle | Mean absolute | Within 0.5 m |
|---|---|---|---|---|
| New model | 59 | +0.43 m | 0.91 m | 31 % |
| Old model, same marks | 59 | -1.06 m | 1.44 m | 22 % |
| Do nothing (lowest lidar ground) | 59 | -1.89 m | 1.95 m | 5 % |
Inside the marks set before (under 1.0 m, under both others). Not called passed: rivers were then too rough and too shallow (rules/rivers.md), which also makes levels too high, as seen. It runs again, whole, with the mended rivers, and that reading counts.

## The first whole version, read 14:45Z 26 Dec with 9 of 10 parts
64 of 64 marks with a height, none dry. For 15 of them the second storm (28 March to 3 April) is still running, which can only raise the level there.
| | Marks | Middle | Mean absolute | Within 0.5 m |
|---|---|---|---|---|
| New model | 64 | +0.24 m | 0.79 m | 44 % |
| Old model, same marks | 64 | -1.08 m | 1.49 m | 22 % |
| Do nothing | 64 | -2.40 m | 2.46 m | 2 % |
By river, mean absolute: Sudbury 0.72, Nashua 0.84, Assabet 0.87, Charles 0.86, Otter 1.05. Inside the marks set before (under 1.0 m, under both others). The old model had no river water from above, which is much of its error. PASSED if the last part does not change it.

## Final, 15:15Z 26 Dec: all 10 parts are in
Nothing changed: 0.79 m on 64 marks (old model 1.49, do nothing 2.46), 44 % within 0.5 m, middle +0.24 m. PASSED.
