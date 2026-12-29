# The second version: rules written 26 Dec 14:46Z, before any of it is built
The first version (tag in git: commit 5427796f0) is frozen as experiments/rivers.yaml and stays runnable. What it showed: heights right where they are measured (0.79 m on 64 marks), rivers about right in big storms and too low in small and spring ones, road list ahead of the old model but not beyond luck, and not beyond a list of long roads.

## First of all: what does the water add? Rule written 14:47Z, before any fit
The busiest roads, with no water at all, score 34.4 on all roads against 24.4 for the new model; length x cars 33.3; among similar traffic length x cars has 21.3 against 17.8. So the first question of the second version is not more water physics. It is: beside two plain facts of a road, how long it is and how many cars use it, does the water tell anything?
Ranking: every road gets a number s = a1 x log(length) + a2 x log(cars) + b x w. w = -log(place of the road in the water list, as a share of all roads; equal roads share the middle place). The chance that a report falls on a road is exp(s) over the sum of all roads of that storm. a1, a2, b are fitted by the most likely values on the reports of the building storms, with a weak pull to 0 (one unit on each, features in standard units). Nothing else is fitted.
Three rankings, no more: FACTS (b = 0), FACTS + NEW (w from the first version), FACTS + BOTH (w from the better of the two places, old and new model).
Read on the building storms crosswise: fitted on Aug 2021 and read on Sep 2023, and the other way round. Measures: the three scores, and the gain in log chance per report over FACTS, which uses every report and not only those near the top 3 %.
It goes on to the open spots if the gain is above 0 in both directions. The better of the two water rankings by mean gain goes, one only.
Open spots, one look, fitted on both building storms: the ranking with water against FACTS on the same spots. Water adds something if the range of the gain per report, over storms, is above 0; and on the roads if one of the two fair scores is above FACTS with its range above 0 and the other is not lower. If not, the plain words are: the water has not been shown to help pick roads, and Mo is told so that day.
Always shown beside it: busiest roads, longest roads, length x cars, old model, chance. Known bias: busy and long roads are reported more, so FACTS partly learns who reports and not what floods; the similar-traffic and by-length scores are there for that.
The building storms have official reports only, more than half of the open ones are from the public and crash records. So a fit there may not carry over; that is part of the test.

Read crosswise on the building storms, 14:48Z (all / similar traffic / by length, gain per report over FACTS):
| Ranking | Fitted Aug 2021, read Sep 2023 | Fitted Sep 2023, read Aug 2021 |
|---|---|---|
| FACTS | 17.4 / 20.9 / 7.0 | 23.6 / 10.9 / 14.5 |
| FACTS + NEW | 36.0 / 30.2 / 20.9, +0.11 | 38.2 / 23.6 / 25.5, +0.63 |
| FACTS + BOTH | 40.7 / 41.9 / 24.4, +0.44 | 36.4 / 27.3 / 23.6, +0.61 |
Above 0 in both directions for both. FACTS + BOTH has the larger mean gain (0.53 against 0.37) and goes to the open spots, alone. The other task on this project writes a learned ranking of its own with more road facts; this one stays small and asks one question.

Open spots, one look (20), 26 Dec 14:48Z: THE WATER HAS NOT BEEN SHOWN TO HELP PICK ROADS.
| List | All roads | Similar traffic | By length |
|---|---|---|---|
| FACTS (length and cars, fitted) | 35.6 | 20.2 | 14.9 |
| FACTS + BOTH (with water) | 28.9 | 21.1 | 16.7 |
| Busiest roads | 34.4 | 6.4 | 13.3 |
| Length x cars | 33.3 | 21.3 | 13.3 |
| Longest roads | 24.4 | 18.4 | 10.0 |
| New model alone | 24.4 | 17.8 | 15.6 |
| Old model | 17.3 | 12.7 | 9.1 |
With water against without: -6.7 (-20.0 to +5.9), +0.9 (-9.7 to +11.7), +1.8 (-7.6 to +11.6). Gain in log chance per report -0.09 (-0.30 to +0.12). By the rule written before: not shown to add anything. It is not shown to hurt either.
Afterwards, not planned: official reports (38) +0.03 (-0.30 to +0.42), public and crash records (52) -0.18 (-0.42 to +0.06).
What it means: on two big storms with 141 official reports the water doubles what plain facts catch; on 39 other storms with 90 mixed reports it adds nothing that can be seen. Either it only helps in big storms, or half of these reports are not about water that runs or gathers on a road. These spots cannot say which, and they have now been looked at 20 times.
So the next step is not more water physics but a better answer key: more storms with official, dated reports of water on the road, and the storms of 24 and 28 December, which nobody has seen. Physics work waits, except what the fresh storms need.

## What may go in, and what decides
Nothing below is decided on the 90 open spots. Each has its own measurement:
| Idea | Decided on | Goes in if |
|---|---|---|
| Both models together (each road takes the better of its two places) | the two building storms, already read: 39.0 / 34.8 / 29.2 with the first soil delay | read again with the frozen first version, and the mean of the two fair scores is above both models alone |
| Flood-control dams hold a set release | river gauges below dams, storms not used to set the release | highest flow within half to twice in 70 % of the usable runs there, and the seven gauges change by less than 1 % |
| New pipe maps | towns hidden from the fit, as in rules/drains.md | the size check still passes, and the building storms are not worse |
| Winter and spring water | the 10 rivers over 11 years, a rule of its own; not the two ways already tried | a rule of its own |
| Roads that cross a basin edge are read in every basin they touch | building storms (found by another check on this project: 5.5 % of the roads have a fifth of their length unread, 10 of the 89 open spots touch one) | metres read within 5 % of the road, and the mean of the two fair scores falls by no more than 1 point |
| Leaves in the woods | the seven gauges with all storms, once more | they stay unless worse than experiments/delay.yaml by more than 5 % on all storms with the new files |

## How the second version is judged
1. Open spots: one look, by the same rule as the second road test (better than the old model on the two fair scores, above both lists of long roads).
2. Fresh storms, which no model has seen: see below.
3. The 23 held-out storms once, near the end. The 38 locked storms stay locked.

## Fresh storms: the first version against the old one
The storms of 24 and 28 December 2026 came after everything in the first version was fixed or are still to come. They are run with it as it stands, on measured rain (radar), and with nothing changed.
- Compared with the old model on the same measured rain, both lists of long roads, and chance. Same three scores, same way of reading a report as flood/truth/RULE.md, reports read by two readers before any list is opened.
- Few reports are expected (one storm of this size gave 1 to 10), so these storms are added to a running total and not judged alone.
- The task that owns the live forecast keeps its own storm test. This one changes nothing there and only reads its rain and its reports.

Read 14:46Z: both models together on the building storms, with the frozen first version: 39.7 / 38.3 / 28.4, new alone 36.9 / 34.0 / 26.2, old alone 31.2 / 32.6 / 26.2. Mean of the two fair scores 33.4 against 30.1 and 29.4. It goes in. Still no proof: two storms, both used to build.

Storm of 24 December 2026, started 15:08Z, before any report of it was read. Rain: gauge-corrected radar (MRMS), 40 hours from 24 Dec 10Z, 77 mm on average, no snow by HRRR. Soil: 60 days of the same radar before it, air temperature from HRRR, sunlight from the same days of 2023. Rivers at the start: day before, 30 gauges. All basins with lidar but one, the Merrimack main stem (251 roads), which would need 53 basins above it; its roads are left out of the count of roads. (prep/fresh_storm.py)

## All the land, and every metre of a road: rule written 26 Dec 17:10Z, before any run
Why: 2,210 district roads had no water at all, and basins that reach over the district line ran with part of their land missing (truth/RULE_PLANS.md, "A hole found on the way"). Older MassGIS lidar fills the west (on three tiles where both exist it lies 3 to 6 cm lower than the 2021 survey, 9 cm typical difference), more 2021 tiles fill the east. Land in New Hampshire, Connecticut and Rhode Island stays empty.
This is not an idea to be scored: a road without land under it cannot be right. It goes in unless something breaks: experiments/whole.yaml must keep the marks of 2010 under 1.0 m, and the building storms may not lose more than 2 points in the mean of the two fair scores; if they do, the cause is looked for first.
Roads across a basin edge (experiments/edges.yaml): one road in fifteen touches two basins and was read in one only. Now each basin reads its own part and the metres are added. By the rule above: metres read within 5 % of the road's length, and the mean of the two fair scores on the building storms falls by no more than 1 point. Both readings come from the same run.
Runs: the 10-year storm, August 2021, September 2023, every basin. The towns' lists (open half) are then read once more, as look 2, with the 14 spots that were missing.

Read 19:26Z (run 51980220161, 74 basins; only 010900030203, wholly in Rhode Island, has no land): BOTH GO IN.
- 52,416 of 52,698 roads now have a depth, 50,150 before. In the district 99.0 % of the roads are read over their whole length (5 % or 6 m).
- Building storms: first version 36.9 / 34.0 / 26.2; all land, each road in its own basin 36.9 / 34.0 / 26.2 (corr 0.996, 1,338 roads of the list newly wet or dry); every basin 36.2 / 33.3 / 25.5. The mean of the two fair scores falls by 0.7, one was allowed.
- The marks of March 2010 still run (marks_land).
The base of the second version is experiments/edges.yaml.

## Note, 26 Dec: the new pipe maps
The towns found in the third search (Sudbury, Ayer, Boylston, Blackstone and others) show where pipes lie and not how big they are. The drains piece works from sizes, so they change nothing in it now. They stay on the list for the day sizes come.

## Winter and spring water: closed, 26 Dec
A wet share of land fitted together with the soil: stays out on 605 unseen storms of 2007 to 2013 and on the storm of 24 December 2026 (rules/ground.md). No fifth way without a measurement of how wet the ground is.

## The department's own list of flood places, 26 Dec
36 places without dates, each against 400 roads with the same traffic and length: both models together beat 65 % of them (54 to 76), the new one alone 65 %, the old one 61 %, chance is 50 % (truth/RULE_STATE.md). First pass of a rule on "does the water tell anything beside traffic and length".

## The flood-control dams: details, written 26 Dec 20:16Z, before any run with them
Eight dams of the Army Corps stand on the district's rivers (data/flood_dams.json). Found on the way: at Barre Falls the model did not even take the Ware River through the dam; it left the pool by a low saddle beside it, so the river ran in the wrong valley. And a strip of ground in Sturbridge was still blank (49 roads, East Brimfield Lake among it), because two older surveys cover the same tile and only the newer, half empty one was listed. Both are on the list now.
Change (openings: flood_dams): the crest stands as the lidar saw it, the outlet is a pipe from the pool to the river below that lets out no more than the dam ever does. That most is the flow the gauge below passed in only 1 hour of 1,000 from 2014 to 2021, per km2: 0.110 to 0.144 at four gauges. The three dams without such a gauge get the middle, 0.128. Nothing else is set. Real operators close the gates before a peak downstream and empty the pool after it; that is not in it.
The pools hold 6 to 20 m over their floor before they spill in the model.
Runs: the Ware below Barre Falls (01172500), the Quinebaug below East Brimfield (01123360) and below Westville (01123600) in the seven wettest storms of 2022 to 2025 we have without much snow (18 Dec 2023, 9 Jan 2024, 22 Dec 2022, 1 May 2023, 6 Mar 2024, 2 Jul 2023, Sep 2023); the French at Webster (01125000), which has no data from 2022 to 2024, in five storms of 2025. Same runs without the dams beside them.
By the rule above: highest flow within half to twice in 70 % of the usable runs (river up 1 mm or more). The other half of the rule, the seven gauges, holds by itself: no Corps dam stands above them, and the step does nothing there.
Not settled: at Birch Hill the model's pool can stand only 6.5 m deep; above 254.5 m it runs off through a low valley 350 m north of the dam, open in the lidar. Whether a gate or dike closes it is not known here. No gauge judges this dam, so it goes in with this limit written down.

Second try, written 26 Dec 21:07Z, with one of the runs read (Barre Falls, 18 Dec 2023, on this machine; the river's highest storm flow 8.0 m3/s at hour 89, the model with the dam 19.7 at hour 40, without it 21.5 at hour 61) and none of the others: the most a dam ever lets out is what it lets out while it empties its pool, days after the rain. During the rain the gates are nearly shut. The gauges of 2014 to 2021 show it: in 45 storms of 40 mm or more the flow below Barre Falls went from 0.008 to 0.017 m3/s per km2 in the first day, and was highest near hour 70; the free river beside it doubled in 12 hours. So `flood_dams: storm`: the outlet lets out the middle of the highest flows in the first 60 hours of those storms: 0.030, 0.031, 0.042 and 0.060 m3/s per km2 at the four gauges, 0.0365 at the three dams without one.
Same runs, same mark (70 % within half to twice). Both tries are read together; the first passes or fails on its own, and the second is said to be the second. If both pass, the second goes in only if its middle error of the highest flow is smaller.

Marks of March 2010 with all the land (run 51991437035, read 22:46Z): 0.81 m on the same 64 marks, first version 0.79, old model 1.49. Under 1.0, so nothing broke. "All the land" is closed: in.

Dams, first try, read 22:46Z: NOT PASSED. 11 usable runs of 25: highest flow within half to twice in 55 % (mark 70), the same with and without dams, hour right in 27 %, about 30 hours too early. A limit that a dam reaches only while it empties its pool is hardly ever met, so the dams changed nothing on the Quinebaug and the French, and only a little at Barre Falls (in one storm 12 mm came down where 1.5 were measured, 22 without the dam).

Dams, second try, read 23:32Z: PASSED on its mark, as the second try. Highest flow within half to twice in 73 % (8 of 11 usable runs; without dams 55 %), middle of model / river 1.20 (was 1.32). Of the 14 runs where the river below the dam did not rise, the model now rose in none; before it rose in 5. Eleven runs are few, and one run more or less moves the share by 9 points. The hour is still wrong (27 %): a real dam lets its water go two to four days later, which no piece here does. `flood_dams: storm` goes in, the other setting stays out.
Seen in these runs: part of the "highest flow" is water that falls on the very rim of a basin and leaves there at once, 5 to 20 m3/s in the hardest hour on 140 to 160 km2. A real gauge gets that water later. It makes every small river peak in our checks a bit too high and too early. To be mended in the reading, not in the ground, before the rivers are judged again.

## The base with dams: rule written 23:34Z, before the run
experiments/dams_storm.yaml with the last strip of Sturbridge filled: design storm and both building storms, every basin (second_dams). It stays the base unless the mean of the two fair scores on the building storms falls more than 1 point below edges.yaml (33.3 / 25.5). Then the open storms are run with it, and the second version (both models together) gets its one look on the 90 open spots by "How the second version is judged". The list of the department and the towns' open half are not read again for this.
The open storms start before the building storms are read (23:40Z), to save hours; their scores are not opened unless the base passes.

## Two mistakes, found by another check on this project, taken over 26 Dec 23:58Z
1. The map of paving and soil (data/land20.npz) stops at 206 km east, about Framingham, and beyond it every square got the value of the last column. 7,699 roads (all of Natick and Wayland, much of Framingham, Franklin, Medway, Sudbury, Westford, Acton) had the wrong paving and the wrong soil. 7 of the 90 open spots and 11 of the 118 town places lie there. The two runs under way (second_dams, second_open_a) are stopped unread. The map is made again to 232 km east and 844 to 956 km north, and a square outside any map now stops the run instead of borrowing a neighbour.
2. The dams were called "in" from a reading that counted rain on the rim as river. The 73 % is withdrawn until the same runs are read at the gauge (outlet_m 150), with and without dams, by the same mark. Both numbers will stand here.
The readings already made with the faulty east stay as they are in the log and are marked: road test 2 (7 of 90 spots), the towns' lists (11 of 118), the department's list (6 of 36: without them both models together read 67 %, by the other check).

## The new key of official reports: rule of its one look, written 27 Dec 00:26Z, before any run on these storms
Key: truth/more.json (RULE_MORE.md): 51 storms of 2005 to 2024, 131 official places, all water on a public road by two readers. Neither the old nor the new model has been looked at on it. Its median place had 48 mm of rain in its storm and 16 mm in the worst hour, by the rain grid; seven places had under 10 mm (two of them none at all: the date in the town's plan must be wrong). They stay in.
Runs: experiments/edges.yaml with the mended land, hours from truth/more_windows.json, the basins that hold a place and all above them (lists more_a, more_b). If the dams pass at the gauge, more_b runs with dams_storm.yaml, else with edges.yaml; more_a has no dam and starts now.
The old model has never run on these storms and is not part of this look. So this look asks what the water tells, not which model is better.

1. Does the water tell anything beside traffic and length? (decides) All 131 places. The place's number = the largest of its pieces in the new model, that storm. It is set against 400 stand-ins from the roads ranked in the same storm, with traffic, length and number of pieces alike, exactly as in RULE_STATE.md. Measure: the mean share of stand-ins that the place beats, ties half. YES if the range (95 %, 10,000 draws) is above 0.50 both when places are drawn by spot (places that share a road in several storms are one spot) and when they are drawn by storm.
2. Does the storm's own rain tell anything beside the fixed map of where water gathers? The same places and stand-ins, read in the 10-year design storm of the same model. YES if (this storm minus design storm) has its range above 0, both ways of drawing.
3. Does it help the list? Only points and short streets (RULE_MORE.md). Ranking FACTS (length and cars) against FACTS + NEW, weights fitted on the two building storms as in "First of all", nothing refitted. YES if the gain in log chance per report has its range, over storms, above 0. Shown: the share found among the top 3 % for both, all / similar traffic / by length, beside busiest roads, longest roads, length x cars, simple map, chance.
Before the look the test itself is tried on random numbers in place of the model: the mean must lie within 0.47 and 0.53 over 12 sets, and no more than one of them may say YES.
Not settled by it, whatever comes out: reports come from where people live and drive, and weather service reports lean to deep water that stops cars. Anything read later on this key counts as another look and is numbered.
Details fixed 27 Dec 00:38Z, on random numbers and the lists without water only, before any run was read (checks/more_look.py): a crossing is set against other crossings (all pieces within 30 m of a road's end) and a road against stretches of other roads with as many pieces around a random point; traffic is that of the busiest piece. Where fewer than 100 stand-ins fit, the match is loosened in steps (traffic from 5 to 40 per cent of the roads, at last length within 1.6 and pieces within a fifth); a place with fewer than 15 stays out. 125 of the 131 places are left, 88 spots.
Tried: 12 sets of random numbers mean 0.50, none says YES. 150 more: false YES in 1 per cent for question 1, 1 per cent for question 2. Length check 0.55 (0.48 to 0.62), cars 0.47: the places' longest piece is still a little longer than their stand-ins', a small head start for every water list; so the simple map is read beside it. Weakest gain it can show: a mean of about 0.56.
Known before the look, no water in it: on the 53 points and short streets length x cars finds 53 / 28 / 8 per cent, busiest roads 31 / 7 / 8, longest roads 30 / 16 / 6. Weather service reports sit on big roads.
How the base runs are cut, 27 Dec 01:09Z: second_free (18 jobs, basins with no flood-control dam above them) starts now, because the dam piece does nothing there and either base gives the same water; second_corps (15 jobs) and more_b wait for the reading at the gauge and take the base it decides. The two lists together stand in for second_dams.

## The dams read at the gauge, 27 Dec 01:43Z: THEY STAY OUT
The same 25 runs, now counting only what leaves within 150 m of the gauge (checks/dams_read.py), 11 usable:
| | Without dams | With dams (storm setting) | Mark |
|---|---|---|---|
| Highest storm flow within half to twice of the river | 55 % (6 of 11) | 27 % (3 of 11) | 70 % |
| Middle of model / river | 0.71 | 0.40 | |
| Storm water in all, model / river | 0.66 | 0.18 | |
| River did not rise, model did | 1 of 14 | 0 of 14 | |
So the 73 % was the rain on the rim, as the other check said. The real dams let the water go two to four days later and the river below does rise; a dam that nearly shuts keeps it for good. No third try. The base of the second version stays experiments/edges.yaml; second_corps and more_b run with it.
Seen here, for the list of faults: (1) without the dam piece the Ware at Barre Falls still leaves its pool by the saddle beside the dam: 99 % of the water of that basin goes out elsewhere, so the river is in the wrong valley for some kilometres below; (2) on these larger basins 15 to 28 % of the water leaves over the rim away from the gauge, against 5 % on the small ones; part of the reason why these rivers read low. Both are to be looked at with gauges_again, not on roads.

## The base on the mended land, read 27 Dec 05:58Z
Building storms, all three lists of rules as before: new model 36.2 / 33.3 / 25.5, exactly as before the paving map was mended (both storms' reports lie west of the fault); both models together 39.0 / 38.3 / 27.2; old model 31.2 / 32.6 / 26.2. Within the rule, so experiments/edges.yaml on the mended land is the second version's model. 52,470 roads have water in the three storms (54 more than before, the last strip in Sturbridge). Against the run before, 2 % of the roads change by more than 5 m in the design storm.
The basin wholly in Rhode Island (010900030203) has no ground and is expected missing, as before.
The 39 open storms are run now with it (second_open, 41 jobs), for the one look on the 90 spots by "How the second version is judged".

## THE LOOK ON THE NEW KEY, 27 Dec 06:35Z (look 1): THE WATER TELLS SOMETHING, AND IT HELPS THE LIST
| Against stand-ins with the same traffic and length (chance 0.50) | Mean | Range by spot | Range by storm |
|---|---|---|---|
| 1. New model, the storm itself (decides): YES | 0.662 | 0.589 to 0.729 | 0.598 to 0.719 |
| New model, one fixed 10-year storm | 0.683 | 0.611 to 0.749 | 0.620 to 0.739 |
| Simple map, no rain | 0.545 | 0.464 to 0.629 | 0.496 to 0.593 |
| Check: length / cars | 0.550 / 0.471 | | |
| 2. The storm minus the 10-year storm: NO | -0.021 | -0.064 to 0.020 | -0.062 to 0.021 |
Crossings 0.67 (38), short streets 0.67 (12), long roads and landmarks 0.66 (75). A third of the places beat nine in ten of their stand-ins.
| 3. Found in the top 3 % (53 points and short streets, 29 storms) | All | Similar traffic | By length |
|---|---|---|---|
| FACTS (length and cars) | 35.8 | 18.9 | 9.4 |
| FACTS + NEW (with water, weights from the two building storms) | 47.2 | 45.3 | 30.2 |
| New model alone | 45.3 | 41.5 | 37.7 |
| Busiest roads / length x cars / longest roads | 30.6 / 52.8 / 30.2 | 6.8 / 28.3 / 15.8 | 7.9 / 7.5 / 5.7 |
| Simple map / random | 17.4 / 11.3 | 7.9 / 13.2 | 15.5 / 9.4 |
Gain in log chance per report +0.453 (+0.097 to +0.782): YES.
In plain words: on 51 storms the model had never seen, the water picks out the reported roads among roads with the same traffic and length, two times in three where luck gives one in two, and it more than doubles a list of length and cars on both fair scores. On all roads together, length x cars alone still finds a little more (52.8 against 47.2).
And: WHICH storm it is adds nothing that can be seen; a fixed map of a 10-year storm does as well. The model knows where water gathers, not yet when. (The roads ranked are only those of the basins that hold a report, so where in the district the rain fell is not tested here.)
Checked afterwards, same numbers, no new list: every spot counted once 0.628 (0.568 to 0.686); only the 99 places on roads that were not reported in the two building storms 0.615 (0.546 to 0.682), the 26 that were 0.841, so part of the 0.66 is places the model was built around; Worcester 0.813 (41), everywhere else 0.589 (0.516 to 0.659). Gain of the list by spot +0.453 (+0.025 to +0.892). With every spot once the list reads 37 / 36 / 18 against 25 / 15 / 8 for length and cars, and the fixed 10-year storm alone 50 / 34 / 33. The YES stands in each of these, smaller.

## Look 2 on the new key: new model against old, rule written 27 Dec 06:37Z, before it is read
The old model never ran on these storms, but its 10-year storm is in hand (the one read against the towns' lists and the department's). So the two are compared as maps of where water gathers: both read in their own 10-year storm, same places, same stand-ins. The old run does not reach the east (all of Wayland, parts of Medway, Sudbury, Westford): a place or stand-in with a road the old run does not cover is left out for both.
NEW BETTER if new minus old has its range above 0 by spot and by storm; OLD BETTER if below; else NOT SETTLED. Shown beside it: both together (each road the better of its two places). Nothing is tuned on it.
First reading of look 2, 06:39Z, thrown away as wrong and not used: the old run's file lists only roads that got wet (6,289), and I took every road missing from it as not covered, so 14 places were left. A road is now covered when its middle lies in one of the 26 squares the old run computed; a covered road missing from the file is dry, as it was read before.

## Look 2 read, 27 Dec 06:42Z: NEW AGAINST OLD NOT SETTLED, they are level
99 places the old run covers, each model in its own 10-year storm: new 0.672 (0.587 to 0.747), old 0.683 (0.606 to 0.753), both together 0.673. New minus old -0.011 (-0.069 to 0.048 by spot, -0.063 to 0.039 by storm). As maps of where water gathers on roads the two are equally good, and putting them together adds nothing here.
So on this key the rebuild has not made the map of roads better. What it has over the old one so far is water at the right height (0.81 m against 1.49 m on the marks of 2010) and rivers, not a better list.
What both show is the same thing: where, not when. The next question for the second version is therefore WHEN: does the water of a storm tell in which storm a known spot floods, better than the rain at that spot does?

## WHEN: does the water of a storm tell in which storm a known spot floods? Rule written 27 Dec 06:40Z, before any of it is read
Places: the new key (truth/more.json), all kinds, as on look 1. Comparison: the same place in every other storm that was run over the same basins with the second version (more_a, more_b, second_open, the two building storms) and in which neither key reports that place. A place with fewer than 5 such storms stays out. Number of a place in a storm: metres under water, the largest of its pieces, as before.
Measure: the share of the other storms in which the place had less water than in its own storm, ties half (0.50 = no idea).
The bar is not 0.50, because every storm with much rain beats one with little. The bar is the rain itself at that place, three plain numbers from the same rain grid: the most in one hour, the most in three hours, the total. Whichever of the three has the highest mean is the bar.
WATER KNOWS WHEN if water minus that rain has its range (95 %, places drawn by spot, and by storm) above 0. RAIN IS BETTER if below 0. Else NOT SETTLED, and then the plain rain is the simpler answer for "when".
Beside it: model water per rain group, and both ranks averaged (water and the best rain). Counted as look 3 on the new key. No setting of the model is chosen from it.
The storms compared are nearly all storms in which something flooded somewhere in the district, so this is harder than telling a flood day from an ordinary one. That easier question is for later.

## The one look of the second version on the 90 open spots: how it is read (written 27 Dec 07:10Z, run second_open under way, unread)
checks/second_look.py. Tried on the building storms: it gives the known 39.0 / 38.3 / 27.2.
DECIDES: both models together against the old model and the two lists of long roads, by point 1 of "How the second version is judged". Nothing else in the table can turn that answer round.
In the same table, declared now and not deciding: the new model alone, the new model in one fixed 10-year storm, busiest roads, length times cars, longest roads, simple map, FACTS, FACTS + NEW (weights from the two building storms). These 90 spots have been looked at about 20 times, so a gain here is weaker evidence than one on the new key.
The same table is printed for the key that the learned ranking uses (34 storms, 65 spots, docs/proto/rank/learn1_key), for that work to read. It overlaps with the 90 spots and is not a second proof.
Seen on the building storms in the rehearsal: the storm's own water beats the fixed 10-year map there by 15, 14 and 11 points (36.2 / 33.3 / 25.5 against 21.3 / 19.1 / 14.2). Both storms were very local, and they built the model. On the 51 official storms, where most places come from long wide rain, the storm added nothing.
Added before the look: two more lists that do not decide, FACTS and FACTS + NEW with weights from the 53 official points and short streets of truth/more.json instead of the two building storms. From here on that key has also been used to fit weights, so a list with those weights may not be judged on it.
Weights (length, cars, water): from the two building storms 0.93, 0.11, 0.54; from the 51 official storms 0.82, 0.26, 0.59. Two sets with no storm in common, one mostly town and city reports and one only official, give nearly the same ranking. Read on the building storms, the official weights give 36.9 / 31.2 / 21.3 with water and 22.0 / 15.6 / 7.1 without; length times cars gives 22.7 / 10.6 / 5.7. (The water model was built on those storms, the weights were not.)

## Which road facts belong beside the water? Rule written 27 Dec, before any is tried
The ranking has three weights now: length, cars, water of the storm. Eight more facts are tried, one at a time beside those three:
1. water of the model in the fixed 10-year storm (place in the list); 2. old model, 10-year storm (place); 3. simple map (place); 4. heaviest hour of the storm at the road (place); 5. the road has a dip that fills (yes or no); 6. the road crosses a mapped brook (yes or no); 7. what its drains carry (log of mm an hour); 8. it is a numbered road (yes or no: more often reported).
Two sets with no storm in common: the two building storms (141 spots) and the 53 official points and short streets of 51 storms. Weights are fitted on one and read on the other, both ways, so no fact is judged where it was fitted. The 90 open spots, the held-out and the locked storms are not used.
Measure: gain in log chance per report over the three weights. A fact GOES IN if the gain is above 0 in both directions and the range of all 194 spots together (95 %, spots drawn within their set; the 53 by storm) is above 0. Then all facts that went in are fitted together, and one that no longer helps (same test, left out one at a time) goes out again. The control is a random fact, 200 times: how often does chance pass this rule?
What comes out is the ranking of the second version ONLY after the look on the 90 spots is read with the three weights, and it is then judged on the 23 held-out storms, not on the 90.

### Read 27 Dec 07:29Z (checks/facts.py)
| Beside length, cars and the storm's water: gain per report | read on the building storms | read on the official ones | together (range) | |
|---|---|---|---|---|
| (water itself, beside length and cars) | +0.370 | +0.453 | +0.393 (0.241 to 0.544) | |
| What the drains carry | +0.088 | +0.073 | +0.084 (0.029 to 0.141) | GOES IN |
| Heaviest hour of rain at the road | +0.058 | +0.010 | +0.045 (0.009 to 0.082) | GOES IN |
| Old model, 10-year storm | +0.015 | 0.000 | +0.011 (-0.015 to 0.037) | out |
| Simple map | +0.004 | +0.005 | +0.004 (-0.008 to 0.016) | out |
| Crosses a brook | -0.004 | +0.012 | 0.000 (-0.027 to 0.027) | out |
| Has a dip | -0.012 | +0.012 | -0.005 (-0.035 to 0.025) | out |
| Water in the fixed 10-year storm | -0.222 | -0.208 | -0.218 (-0.269 to -0.165) | out |
| Numbered road | -0.407 | -0.123 | -0.329 (-0.421 to -0.239) | out |
Both that went in stay when taken together: +0.131 (0.061 to 0.201). Of 60 random facts none passes.
The weights are the same from either set, with the sign physics asks for: drains -0.41 and -0.40 (weaker drains, more reports), heaviest hour +0.30 and +0.23. They are not chosen, they come out of two sets with no storm in common.
What this says about the water: fitted on one set and read on the other, both ways, the water adds +0.393 to length and cars. It is the clearest sign so far, with one reserve: the water model was built on the two building storms.
Limits. (1) In the top 3 % the change is small and mixed: building storms 36.9 / 31.2 / 21.3 to 42.6 / 31.9 / 26.2, official 47.2 / 45.3 / 30.2 to 45.3 / 41.5 / 32.1 (one spot is 1.9 points there). (2) The drains number is nearly the same thing as paved ground: beside the paved share it adds nothing (+0.005). Read it as "paved street with weak drains", not as proof of the pipe data. The paved share alone did not pass the rule. (3) The fixed 10-year storm tells opposite things in the two sets: official places flood where water always gathers, the reports of the two local storms where the rain fell. That is the WHEN question again.
The ranking of the second version: length, cars, water, drains, heaviest hour (data/rank_weights.json, fitted on both sets). It is judged on the 23 held-out storms, once.

## A real forecast: the storm of 28 December 2026, before it comes. Written 27 Dec 08:12Z, before the run
The first time the new model says which roads before the rain falls. Nothing of it is published; the live site stays as it is.
Rain: HRRR of 27 Dec 06Z (3 km, hourly, 48 hours, one forecast and no mean of several): 66 mm on average, up to 106, most between 15Z on the 28th and 03Z on the 29th, no snow. Before it 60 days of radar. (prep/forecast_storm.py)
Model: the second version as it stands (edges.yaml on the mended land). List: length, cars, water, drains and heaviest hour with the weights of data/rank_weights.json; beside it water alone. Both lists are committed before the storm starts (about 06Z on the 28th at the earliest, heavy rain from 15Z).
Afterwards, when the reports are read by two readers as for every storm: the three scores of this list, of the old model's live list issued nearest to the same hour, of busiest roads, length times cars and longest roads. The same model is also run on the measured radar rain, so that a miss can be laid on the rain forecast or on the model. A storm of this size gives a handful of reports: it goes into the running total of fresh storms and is not judged alone.
The frozen first version is run on the measured rain as the older rule says.
27 Dec 08:25Z. My runs (14 machines) kept the live forecast waiting on the day before a storm: 18 of its 26 flood jobs were in the queue. The river check (gauges_again) is stopped and the open run (second_open) is stopped as soon as its oldest parts are in; finished parts are kept, unread. Both go on after the live forecast has its machines.

Frozen 27 Dec 10:57Z in commit a581a739f, results/fc2026122706/order.csv: all 52,470 roads in order, about 19 hours before the first rain in the forecast. Beside it, for later: the old model's whole-district trial on the same HRRR cycle, commit e9e1baf6b, docs/site/data/forecast_d3/roads.json (152 roads at 0.5 or more). Of those 152, 39 % stand in the top 3 % of the new list and 55 % in its top 10 %. So the two lists differ much, and this storm can tell a little about which is right.
Size of the storm in the model: 45 % of the water that the 10-year storm puts on the same roads; 1.7 % of roads have 60 m or more under water, against 0.6 % on 24 December. The top 3 % is always 3 %: being on the list means "among the first", not "will flood". Winter reserve: on 24 December the model made a third too much river water.

## A ninth fact: did this road flood before? Rule written 27 Dec 13:33Z, before it is tried here
The other task found it strong on the old labels (PAST1: +13 to +26 points in the top 3 %), but not shown outside Worcester and Fitchburg. It is tried here the same way as the other eight, beside the five that are in: 1 if the road holds a reported spot in an EARLIER storm of any key that is not sealed (open.json, tuning.json, points and short streets of more.json), else 0. Never the same storm and never a later one. Same measure, same pass mark.
It says nothing about water. If it goes in, every table shows the ranking with and without it, because a list that remembers old reports is useful to a road crew but is no proof of the model.
Read: stays OUT. Gain -0.651 on the building storms, -0.056 on the official ones, together -0.488 (-0.567 to -0.404): of the 141 building spots only 8 had an earlier report, of the 53 official ones 13, and the two sets give opposite weights (3.3 and -0.3). Beside length, cars and "flooded before", the water still adds +0.354 (0.227 to 0.480).

## Trees instead of weights? Rule written before it is tried
The other task's plan for the learned ranking was boosted trees (LEARN1_PREREG.md: every road a row, 1 in 50 of the roads without a report, storms kept apart, grid fixed: depth 3 or 5, step 0.05 or 0.1, 100 or 300 trees, leaf 20 or 100). They get the same five facts as the weights, are fitted on one set and read on the other, both ways; the grid is settled inside the fitting set by leaving storms out. Trees go in only if their gain in log chance per report over the weights is above 0 both ways and the range is above 0. Else the five weights stay, because a person can read them.
Read 27 Dec 13:43Z: trees stay OUT. Minus the weights: -0.644 on the building storms, -0.141 on the official ones, together -0.507 (-0.653 to -0.362). In the top 3 %: 28.4 / 26.2 / 19.9 against 42.6 / 31.9 / 26.2, and 43.4 / 50.6 / 24.5 against 45.3 / 41.5 / 32.1. With 194 spots, five weights that a person can read do better.

## THE ONE LOOK OF THE SECOND VERSION, 27 Dec 19:49Z (look 22 on the 90 spots): CAN'T TELL FROM THE OLD MODEL, NOT ABOVE THE LISTS OF LONG ROADS
All 430 basin-storms are in. results/second_look.json. Found in the top 3 %:
| 39 storms, 90 spots | All roads | Similar traffic | By length |
|---|---|---|---|
| Both models together (decides) | 18.9 | 14.0 | 14.4 |
| New model alone | 22.2 | 17.8 | 15.6 |
| Old model alone | 17.3 | 12.7 | 9.1 |
| New model, one fixed 10-year storm | 14.4 | 11.1 | 10.0 |
| Busiest roads / length x cars / longest | 34.4 / 33.3 / 24.4 | 6.4 / 21.3 / 18.4 | 13.3 / 13.3 / 10.0 |
| FACTS (length and cars) | 35.6 | 20.2 | 14.9 |
| FACTS + NEW | 28.9 | 23.3 | 14.4 |
| Simple map / chance | 10.0 / 6.3 | 10.4 / 5.9 | 7.8 / 6.3 |
Both against old: +1.6 (-6.4 to 9.0), +1.3 (-5.7 to 8.3), +5.3 (-1.0 to 11.3). Water beside length and cars: -0.045 per report (-0.221 to 0.142).
In plain words: the second version is not better than the first on these spots (24.4 / 17.8 / 15.6), putting the two models together did not help here, and on these 90 spots the water adds nothing that can be seen to two plain facts. The gain of both together on the building storms did not carry over.
The key of the other task (34 storms, 65 spots, cleaned for place; overlaps, no second proof): both 21.5 / 16.9 / 21.5, new 24.6 / 23.1 / 21.5, old 13.2 / 11.1 / 6.5, FACTS 29.2 / 18.5 / 9.8, FACTS + NEW 32.3 / 30.8 / 18.5, length x cars 30.8 / 21.5 / 9.2. Water beside length and cars +0.127 (-0.142 to 0.412). There the new model stands clearly before the old one, and the water points the right way without being settled.
Better place of two models in the full ranking: +0.003 (-0.082 to 0.095) on the 90, -0.066 on the 65. See rules/sealed.md.

## WHEN, read 27 Dec 19:50Z (look 3 on the new key): NOT SETTLED, SO PLAIN RAIN IS THE SIMPLER ANSWER
114 places with 5 other storms or more (23 in the middle). Share of the other storms in which the place had less than in its own:
| | Mean | By spot | By storm |
|---|---|---|---|
| Water of the model | 0.677 | 0.622 to 0.731 | 0.574 to 0.763 |
| Most rain in 1 hour (the bar) | 0.710 | 0.657 to 0.759 | 0.629 to 0.778 |
| Most in 3 hours / total | 0.707 / 0.637 | | |
| Water minus the bar | -0.033 | -0.078 to 0.012 | -0.102 to 0.023 |
| Mean of water and rain | 0.694 | 0.644 to 0.739 | 0.607 to 0.765 |
The model does know something about when (0.68 where luck gives 0.50), but the heaviest hour of rain at the spot, with no model at all, knows it at least as well. The heaviest hour is already in the ranking.

## The storm of 28 December 2026 on measured rain: written 29 Dec 10:25Z, before its rain file is made and before any of its reports is read
Rain: gauge-corrected radar (MRMS), 30 hours from 28 Dec 08Z, when the first rain fell, to 29 Dec 13Z, with the 60 days of radar before it, temperature from HRRR, sunlight of the same days of 2023, rain or snow by HRRR. The storm came later than the forecast said: about 65 mm by 29 Dec 09Z on the average of the box.
Two runs, nothing changed in either: the frozen first version (experiments/rivers.yaml, list fresh_dec_a) for the running total of fresh storms, and the second version (experiments/edges.yaml, list fresh_dec_b), to say of each miss of the saved forecast whether the rain forecast or the model was wrong.
Lists compared when the reports are read (two readers, no list open): the saved forecast (results/fc2026122706/order.csv), the ranking on measured rain with the better place of both models if the old model's run on measured rain exists, else the new one, the old model's list saved before the rain, busiest roads, length times cars, longest roads, and the ranking without water. Three scores. Few reports are expected, so it goes into the running total.
