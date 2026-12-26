# Roads that towns say flood again and again: rule written 26 Dec 2026, before the list was put on the map and before any model was read on it
Why: 90 mixed reports cannot say whether water helps to pick roads, and older big storms gave only 41 named roads (work of today, RULE_BIG.md). Towns write their own lists of roads that flood repeatedly, in hazard and climate plans. They are written by people who close and pump those roads, not by whoever drives past, so busy roads have less of a head start. Dataset D85, held since 13 Dec and never used to score anything.
List: 296 rows collected on 13 Dec and about 270 more read on 26 Dec, by readers who saw no model result.

## What counts
- A public road the plan names as a place that floods. Left out: rows of 13 Dec marked "other"; rows the reader marked weak, doubtful or a single event; and rows whose town is not in District 3.
- Placed: the road is found by name in that town. With a crossing street that it really meets (within 100 m): its pieces within 150 m of the meeting point. Without one: the whole road, if it is 1.5 km or shorter in that town. Longer roads with no place on them are kept apart ("long road") and shown on their own.
- A place named only by a brook or a bridge is NOT put at the model's own culvert there, because that would hand the new model its answer. It counts as a road without a place.
- Two rows that share a road piece are one spot.

## Two halves
Towns are ordered by their number of spots; of each two in a row, one goes to the open half and one to the sealed half, by a fixed draw. The sealed half is opened once for a version that has earned it on the open half. Every reading is counted, as before.

## Rain
These places have no date. Both models get the same storm of the same rarity everywhere: NOAA Atlas 14, 10 years, 24 hours, alternating blocks, then 12 dry hours. The old model ran it on 18 Dec (docs/proto/design/roads_10yr.csv). The new one runs it as the frozen first version, soil and rivers as on an average day of the year.

## Reading
Each town is ranked inside itself, because towns differ in how carefully they list. Three scores as before: top 3 % of the town's roads, top 3 % among similar traffic, and by road length. Shown for: new model, old model, both, longest roads, busiest roads, length x cars, the simple map, chance.
The question: beside length and cars, does the water add anything? As in rules/second.md: FACTS, FACTS + NEW, FACTS + BOTH; the chance that a spot is a given road of its town. Weights are fitted on the other towns of the open half (one town left out at a time). FACTS + BOTH is the one that decides, because it was chosen before.
The water adds something if the range of the gain per spot, drawn over towns, is above 0, and one of the two fair scores is above FACTS with its range above 0 and the other is not lower. Then, and only then, the sealed half is read once, with weights from the open half, by the same rule.
Beside it, not deciding: FACTS + MAP (the simple map: no rain, no moving water). If the map does as well as the moving water, that is said too.

## Fair to say from the start
- Some of these places have been mended since the plan was written. That lowers every model alike.
- Towns look at flood maps when they write plans, so a map of river land has a head start here.
- Roads with no name in our road file (26 %) cannot be placed.
- "Floods often" is not the same question as "floods in this storm". It tells whether the model knows WHERE. WHEN is for the dated storms.

## After placing, before any model was read (15:41Z)
Numbered roads carried only their number (Route 12, not Main Street). The street names of the state road inventory were added (jobs/street_names.py), so fewer rows were lost. 12,953 pieces still have no name in either file. Then the towns were divided.
567 rows, 507 kept. 219 spots in 50 towns of District 3 (open half 118 in 25 towns, sealed half 101 in 25), 84 of them at a crossing street, the rest a whole short road. 105 long roads are kept apart.
A short road is short by definition, so a list of long roads is held back here. The weights for length are fitted on these spots, which takes care of it in the question; the crossing spots, which have no limit on length, are also shown alone.
Maynard alone holds nearly a quarter of the open half. The reading is therefore also shown without Maynard; if the answer changes sign without it, the plain words are "it hangs on one town".
The test was tried on made-up models only: random numbers read "not shown", and random numbers with a third of the spots planted on top read "adds something". On this list the busiest roads score 5.9 % where chance is 4.7 %, and the longest roads 12.7 %: it does not favour busy roads as the public reports do.
The dry run also showed the simple map (13 % on all roads, on an earlier division of the towns). No water run was read.

Second reader (15:50Z), 50 rows drawn at random, reading the plans without the first reader's words: 49 say the road floods, 1 only calls it a trouble spot for drainage. No crossing street was contradicted. In about 10 of the 50 the words are loose: a named flood-prone area, or buildings that flood beside the road. Two places may have been mended since.

## The reading, 16:55Z 26 Dec (look 1): NOT SHOWN by the rule, though every score at the top of the list goes up
104 spots in 22 towns. 14 of the 118 (Brookfield, North Brookfield, Southbridge) fall in a part of the district where our lidar has a hole, see below.
| List | All roads | Similar traffic | By length |
|---|---|---|---|
| FACTS (length and cars, fitted) | 12.5 | 12.3 | 1.9 |
| FACTS + BOTH (with water), the one that decides | 22.1 | 20.2 | 8.7 |
| FACTS + NEW | 18.3 | 17.3 | 7.7 |
| FACTS + OLD | 18.3 | 16.3 | 8.7 |
| FACTS + MAP | 11.5 | 13.5 | 3.8 |
| New model alone | 18.3 | 15.4 | 11.5 |
| Old model alone | 15.4 | 18.3 | 5.8 |
| Longest / busiest / length x cars | 14.4 / 6.7 / 9.6 | 12.1 / 8.3 / 14.6 | 1.0 / 1.0 / 0.0 |
| Chance | 4.8 | | |
FACTS + BOTH against FACTS: +9.6 (+3.4 to +18.3), +7.9 (+3.5 to +12.6), +6.7 (+1.2 to +16.1): above luck on all three. But the gain in chance per spot, which counts every spot and not only the top 3 %, is +0.016 (-0.074 to +0.136). The rule asked for both, so: not shown. The sealed half stays shut.
Without Maynard (28 spots, a list of names with no reason given) the gain is +0.081 (+0.002 to +0.153): the answer hangs on one town.
The simple map adds nothing here.

Looked at afterwards on this open half, to learn, not to decide: a spot against 60 roads of the same length in its town (0.50 = chance): brook flow over culvert capacity 0.57, old model 0.55, new model 0.55, metres under 15 cm 0.53, street dips 0.48, drains 0.51. So the brooks under the roads carry most of what the water knows; dips and drains carry nothing here. All of it is weak.

## A hole found on the way
2,210 of the district's 48,350 roads have no water at all: Sturbridge, Southbridge, Brookfield, North and East Brookfield, part of Oakham and Hubbardston. The 2021 lidar stops at 72 degrees west. It was written before as "two basins outside the lidar"; it is more than that. Also, the list of lidar tiles was drawn along the district line, so basins that reach over it to the east were run with part of their land missing. Older MassGIS lidar (2015, 2013-14) covers the west, and the 2021 survey itself covers the east. Both go into the second version.

Tried 17:25Z (look 2, open half): the brooks alone (flow over what the culvert carries) as a list of their own beside length and cars. Towns: 18.3 / 18.3 / 8.7, gain -0.001. Building storms read crosswise: worse than FACTS in both directions (-0.12 and -0.14). Left out: overtopped brooks stay one part of the new model's number, not a list of their own.

## With all the land, 19:27Z 26 Dec (look 3, open half): the same answer with all 118 spots
| List | All roads | Similar traffic | By length |
|---|---|---|---|
| FACTS | 11.9 | 10.7 | 0.8 |
| FACTS + BOTH | 22.0 | 20.3 | 6.8 |
| FACTS + NEW | 19.5 | 21.2 | 6.8 |
| New model alone | 19.5 | 17.8 | 11.0 |
| Old model alone | 14.4 | 16.9 | 5.1 |
| Longest / busiest / length x cars | 12.7 / 5.9 / 8.5 | 10.7 / 6.9 / 12.9 | 0.8 / 0.8 / 0.0 |
FACTS + BOTH against FACTS: +10.2 (+4.6 to +17.3), +9.7 (+6.0 to +14.0), +5.9 (+1.0 to +13.7); gain per spot +0.029 (-0.065 to +0.147), without Maynard +0.091 (+0.011 to +0.166). Not shown, by the same rule. The sealed half stays shut.
