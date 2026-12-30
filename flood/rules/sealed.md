# The one look at the 23 sealed storms: rules, written 27 Dec 2026, before any of it
There is one learned ranking and one sealed look for the whole project. This task leads both; the task that keeps the live site has handed over its plan and key (docs/proto/rank/LEARN1_HANDOVER.md on main) and will not open these storms. Decision day: 7 January 2027. The look happens once, between 5 and 7 January.

## What is and is not still sealed
- truth/held23.json: 23 storms, 123 official and written spots. In this task it was opened once, 25 Dec 12:40Z, with the OLD model only, to check that the scorer gives the old published number (33 of 123). No new model, no weight, no fact and no rule here has ever been read on it (truth/openings.csv). On 27 Dec the names of its storms and the number of spots were listed for this file; no spot was looked at and nothing was scored.
- For the OLD model these storms are not sealed: its 26.8 % was read on them many times since autumn, and versions of it were kept or dropped by that number. So a comparison with the old model is, if anything, kind to the old one.
- The 38 locked storms (docs/proto/events/FROZEN_FINAL.json) stay locked after this look too.

## Before the look (nothing of it shows a score)
1. The ranking is frozen in one commit, named here: facts, weights, settings of the water model (experiments/edges.yaml unless the 90 open spots or the 1 m squares change it first), list of roads.
2. Rain, soil water and river start of the 23 storms are made by the same steps as for the other storms. Storms too new for AORC use radar.
3. The answer key is cleaned as the others were (truth/RULE.md, truth/RULE_MORE.md): is it water on a public road, and where? Two readers who see neither a map of the model nor a score. Dropped and moved spots are listed with the reason. Both keys are then scored: the old one of 123 spots, because 26.8 % and 32 % were said of it, and the clean one, which decides.
4. All 23 storms are run whole; a missing basin stops the scoring.
5. Footpaths (docs/proto/curbs/nonroad.json, 672 pieces) leave the list of roads for every ranking alike. The numbers with them are printed beside, as a correction and not as a gain.
6. The check is tried on the building storms and on random numbers first.

### Step 3 done, 27 Dec 14:15Z (truth/sealed_key.py, truth/sealed_read/, truth/held23_clean.json; only counts were shown, no place and no score)
137 reports of the 23 storms, two blind readers. They agree on water or not for all 137 and on the kind of place for 135. 133 say water on a public road.
Only 48 have an exact point of their own and 19 more a crossing that both readers found; 13 of those 19 had stood more than 150 m from it. The other 66 name a road and nothing more, and stood at its middle. So half of the old key of 123 spots, and of the 26.8 % read on it, rests on points that nobody reported.
The clean key: 56 points and 13 short streets for the lists, and 28 long roads or landmarks that count only against roads of like traffic and length, as in rules/second.md.
With 69 spots instead of 123 the lists can show less than was hoped: about what the 65 spots of the other task's key can. So a second measure stands beside question 2, with more places and less noise: all 97 places against 400 stand-ins each (same storm, like traffic, length and number of pieces), for the ranking's water, the fixed 10-year water, the old model and the simple map. WATER KNOWS WHERE if the mean share beaten has its range above 0.50, by spot and by storm.

## The lists, all on the same storms, roads and spots
A. The ranking: length, cars, water of the storm, drains, heaviest hour (rank.second).
B. The same ranking without the water: length, cars, drains, heaviest hour, its weights fitted again on the same two sets.
C. The water of the new model alone. D. The ranking with the water of one fixed 10-year storm in place of the storm's own. E. The old model. F. Both models together.
G. No water at all: busiest roads, longest roads, length times cars, length times log cars. H. Simple map. I. Chance.
Scores: top 3 % of all roads, top 3 % among similar traffic, top 3 % of the road length. Ranges: 95 %, storms drawn again 10,000 times.

## What decides (clean key)
1. IS THE RANKING WORTH USING? YES if A is above the best list of G on all roads AND above the best list of G among similar traffic, each with the range of the difference above 0. "In front but not settled" if both differences are above 0 and a range is not. Else NO.
2. DOES THE WATER HELP? YES if A gains over B in log chance per report with the range above 0, and A is not below B on either fair score. This is the question of the whole project, and its answer is reported whatever question 1 says.
3. NEW OR OLD? A against E on the two fair scores, as in rules/flow.md: better, worse or can't tell.
4. Beside them: A on the old key of 123 spots against 26.8 % and against the 32 % that was agreed as a real gain.
5. Printed, not deciding: D (does the storm add anything to a fixed map?), C, F, Worcester and Fitchburg apart from the rest, May to October apart from the rest, how many of the roads on the list are flagged for nothing.
Power (before the cleaning), by the other task's count for about 90 spots: a true gain of 5 points shows about one time in four, 10 points about three times in four; with 123 spots a little better, after cleaning perhaps not. "Not settled" is therefore a likely answer, and it will be called that.

## What follows on 7 January
- 1 and 2 YES: the new ranking goes to the site (after a go-ahead for the switch), and the locked storms are kept for the paper.
- 2 YES, 1 not: the water is real but the list is not yet better than length times cars; work goes on the ranking, the site stays.
- 2 NO: the report opens with it. A flood model that adds nothing to length and cars is not what should be built further, and the plan is changed that day.

## What was taken over from the other task, and what was not
Taken: the no-water arm, the fixed 10-year map as a required comparison, footpaths out of the list, key cleaning by two blind readers, the best of all no-water lists as the bar.
Tried and left out: "flooded before" and boosted trees (rules/second.md). Not taken: a second key; its cleaned open key (65 spots) is scored beside the 90.

## The check is written and tried, 27 Dec 14:40Z (checks/sealed_look.py rehearse: the two building storms, not counted)
It runs all lists, the three questions and the second measure. Seen there, to be kept in mind and not a result: against 400 stand-ins per place the old model's water beats 0.790 of them and the new model's 0.733. Both storms were used to build both models. If the look at the 90 open spots favours both models together, the water in list A becomes the better place of the two models, before the freeze and by a rule written then.
Weights of list B (without water): length 1.32, cars 0.13, drains -0.59, heaviest hour 0.35 (data/rank_weights_dry.json).

## One model's water or the better place of two? Rule written 27 Dec 15:25Z, before the 90 open spots are read
On the building storms, beside length, cars, drains and heaviest hour, weights from one storm read on the other: the better place of the two models adds +0.167 per report over the new model alone (0.064 to 0.279), in both storms. The old model beside the new one, as a sixth fact, adds nothing (-0.039). Both models were built on these storms.
So on the 90 open spots one more number is read, by the second version's look: the ranking with the better place in list A minus the ranking with the new model's place, weights as they are. If it is above 0, list A takes the better place of the two models; if not, it keeps the new model alone. Either way this is the last choice before the freeze that uses the 90 spots.
(The old model has to run on every storm for that. It does for the 23, and it does for every live forecast.)

### Read 27 Dec 19:49Z on the 90 open spots
+0.003 per report (-0.082 to 0.095). It is above 0, so by the rule LIST A TAKES THE BETTER PLACE OF THE TWO MODELS. The rule had no margin and the number is as good as nothing: on the cleaned 65 spots it is -0.066, and in the plain lists the new model alone stands before the two together on all three scores. The rule is kept because it was written first. The same ranking with the new model only is printed beside it as list a, does not decide, and is named in the report.
Nothing else in the ranking may use the 90 spots from now on. The 1 m squares (rules/finest.md) are judged on the building storms and may still change the water before the freeze.
Files of the 23 storms made 27 Dec 19:49Z: soil and paved water of every storm (data/storms). No map and no score of them exists yet.
List of runs: experiments/sealed_runs.json (prep/job_list.py), 53 jobs, 314 basin-storms, every basin that holds a ranked road and all above it. River start: gauges at the first hour of each file (August 2026 still waits for its day at the gauges). The runs start after the storm of 28 December.

## FROZEN, 28 Dec 05:20Z
Everything that could still change the ranking has been read: the 90 open spots (better place of two models: yes, by the rule) and the 1 m squares (out). List A is now: experiments/edges.yaml, 20 m squares; rank.second with the better place of the new and the old model; weights data/rank_weights.json (length 1.009, cars 0.138, water 0.48, drains -0.404, heaviest hour 0.279); list B data/rank_weights_dry.json. The commit that adds this paragraph is the frozen one. Until the look only faults that stop a run may be mended, and each is written here.
The runs of the 23 storms begin here now, on this computer and not on GitHub, which belongs to the live forecast until the storm of 28 December is over. The largest river systems go first.
28 Dec 12:25Z, checks only, the frozen ranking is untouched: a lost file of roads now stops the scoring (it would have counted as dry roads), tested, and the earlier runs all pass it. August 2026 has no river start yet and cannot run without one: the river piece stops with an error, it does not start empty. Its three jobs (4, 19, 20) wait for the gauge day.
29 Dec 10:20Z: river start of August 2026 measured (day before, 2 Aug), its three jobs run on GitHub. The other 50 jobs are in.

## The three questions for the new model alone: rule written 29 Dec 12:05Z, no key opened, no sealed run scored
Why: list A takes the better place of the new and the old model, and the old model was chosen by its number on these same 23 storms. So a YES of list A may come from the old model. The ranking stays frozen and list A still decides whether the ranking is used.
checks/sealed_look.py now answers the same three questions a second time, for list a (the same facts and weights, the new model's water only). How the two are read together:
- Question 1 (use the ranking?): list A decides, as written before. List a is printed beside it.
- Question 2 (does the water help?): "THE NEW MODEL'S WATER HELPS" is said only if list a says YES by the same test (gain over B with its range above 0, and not below B on either fair score). If A says YES and a does not, the report says: "the two models together help; it is not shown that the new one does", and the old model stays in every run that is made for the site.
- Question 2 NO: only if A is not YES. Then a is not needed, and what follows is as written above (the plan is changed that day). If a says YES and A does not, that is reported as "not settled", not as a YES: it was not the list that was frozen to decide.
- Question 3 (new or old?): the answer that is told is list a's. List A holds the old model and cannot be compared with it fairly. The comparison is kind to the old model on these storms, so "can't tell" does not mean that they are equal.
- Both answers are told, whatever they are, in the same sentence.
Two readings of one key raise the chance of a lucky YES a little; that is why neither can turn a NO of the other into a YES.

## Faults found after the freeze, written 29 Dec 14:50Z, no key opened, no sealed run scored
Both were seen on the storm of September 2023 in Leominster (a building storm) while the website was made. The 23 runs and the frozen ranking stay as they are; the look is read with these two in mind, and they are told beside its answer.
1. A wall at the line to the basin above. Along the border with a basin above, the model closes the whole edge, not only where the river comes in. A highway cut that crosses the line then holds a pool that is not there. In that basin 169 roads close, and with the edge open wherever the ground beyond lies lower (experiments/open_edge.yaml, website only) 161: Route 2 (2 roads, 1.0 m deep), two of its ramps, Merriam Avenue and three small ones reopen, and none is added. Two of them stood high in the ranking.
2. Long bridges read at river level. The laser ground has no bridges. The model closes the gap only where it is narrow and steep, so a highway high above a wide river counts as 2 to 4 m under water (I-190, the Leominster Connector and Nashua Street over the North Nashua). For the website the bridge is put back (site/heights.py).
These two make false closings on wide, busy roads, in all storms alike. If the answer is NO or "not settled", this is the first thing to mend; it is not a reason to read the keys a second time.
3. The low end of a steep street is lifted (found by an hourly check, 29 Dec 15:00Z, confirmed here). terrain.deck closes gaps with a window that is cut off at the end of a road, so a street steeper than 12 % that ends downhill gets its last metres raised, by up to a few metres. Such a street can flood and be read as dry. In three basins that is 213 of 4,275 roads, about 1.7 km. This one can move a score either way: it hides true floodings as well as false ones.
For the website both 2 and 3 are put right after the run, when the roads are read (site/heights.py); the water itself does not change. On the checked basin the new reading repeats the run's own on 99.7 % of the points when it is given the run's heights.
4. Four towns left out of a town list (29 Dec 16:20Z). MassDOT counts 77 towns to District 3; docs/data.json had 73 until today, without Acton, Ayer, Medfield and Millbury. The new model does not use that list for its runs: the four towns' 2,454 roads (773 km) are in the road list, in the basins that are run and in the frozen ranking. Only two things left them out: the website's town list (put right in site/base.py) and the key made from the towns' own hazard plans (truth/plans.py), which therefore holds no spot from them. That key stays as it was read.
5. Pools in low city streets empty too slowly (29 Dec 17:00Z, seen on the website's run of September 2023, nine of eleven river systems). A hollow on a street drains at 30 l/s whatever its size. Of 270 roads that close on 11 and 12 September, 65 (49 in Worcester) already hold 30 cm or more on Monday 11 AM, 18 hours after Sunday's rain and before the storm; 56 more are still closed a day after it. 52 of the 65 do have lower ground within 400 m, so the outlet is not what is missing: the rate is. In the sealed runs this can close a road by an earlier rain, and it favours big flat hollows in cities. For the next version, with a test written first: a drain that grows with the hollow (number of catch basins, trunk pipe). Nothing is changed now; the website says that opening times are rough.

## A drain that fits the hollow (fault 5): marks written 29 Dec 20:05Z, before the piece was run
The change (pipes.to_brook, sag_trunk): a hollow on a street keeps its 30 l/s to the nearest lower ground, and gets in addition the pipe that a street hollow is designed with: one sized to the paved land that drains to it. Its room in an hour = joined paved land above the hollow x (the drains piece's own capacity of that land, mm/h, less what the inlets higher up already send down in that hour). It comes out where the land's pipes come out, at the brook, and stops while the water there stands higher. No new number: the capacity, the joined share and the way to the brook are those the model already has.
Why ordinary rain is the check: those pipes are designed for the rain of 2 to 10 years (25 mm in an hour and more). In rain of 5 to 10 mm an hour a street hollow that is not beside a river should hardly fill, and it should be empty a few hours after.
Checked with the repaired rivers (experiments/free_rivers.yaml with and without the piece) on two basins: Worcester (Mill Brook, all of downtown) and Leominster. Ordinary rain, seen storms: 17 October 2022 and 6 March 2025 (27 and 31 mm, worst hour 7 and 8 mm in Worcester). Great rain: August 2021 in Worcester, September 2023 in Leominster. Counted are roads with 30 cm or more in water that is not joined to a river or brook (a square that holds 50 cm or more in the quiet hour, or a brook's own square).
Marks, all four:
1. Ordinary rain: such roads fall to a third or less of what they are without the piece, both storms and both basins together.
2. Emptying: 12 hours after the last hour with 1 mm or more, at most one in ten of the roads at the top of the storm still holds 30 cm. Where a storm's file ends earlier, its last hour is taken.
3. Great rain still floods: in the two great storms at least half of such roads remain at the top of the storm. (If the pipes take everything even then, the piece is too strong.)
4. The river leaving each basin keeps its highest flow within 10 % and its hour within 1.
No flood report is read for this and none decides. If a mark is missed the piece stays a switch and the fault stays on the list; no second form of it is tried on these storms before the sealed runs start.
Result, 29 Dec 20:40Z: FAILED on mark 1, and the other runs were stopped, because nothing they could show would change that. Worcester, 6 March 2025 (31 mm, worst hour 8 mm): 179 roads away from the brooks close without the piece, 169 with it; 12 hours after the rain 93 stand in both. The river does not change (38.0 and 38.1 m3/s). The piece stays a switch (experiments/sag_trunks.yaml), off, and is not in the sealed runs. No flood report was read.
What it did show: fault 5 was named wrongly. Of these 169 roads, 64 % stand in water that is joined to a brook, most of them in one sheet of 3.3 km2 through downtown Worcester. Mill Brook and its side brooks run there in tunnels under the city; the model has no tunnels, digs them an open bed at the surface, and they spill into streets that lie lower than that bed (Martin Luther King Jr Boulevard, Bridge Street, Quinsigamond Avenue). Of the other 60 roads only one in eight stands in a hollow that has a drain at all: the rest stand in closed hollows without any way out (between Shrewsbury Street and East Park Terrace 355 squares, 14 hectares).
Fault 5, as it now stands: (a) brooks that run in tunnels under a city are run at the surface; (b) closed hollows whose lowest ground is not on a road have no way out. Both stay open for the next version and both make false closings in cities, Worcester first, in ordinary rain as well.

## Tunnels where a city's own map shows them (fault 5a): marks written 29 Dec 20:50Z, before the piece was built
The change (openings.culverts_and_beds, tunnels): where a town's drainage map shows a brook in a tunnel, or a pipe 60 inches wide or more, a bed of the tunnel's own width is cut along the mapped line, as deep as the tunnel lies: its floor is its height plus 0.6 m of cover below the street, or lower where the line between its two open ends says so. The brook then runs there and not in a natural bed at the surface, and reaches the street only when the tunnel is over-full. The road keeps its own height. Sizes and lines come from the maps we hold (Worcester, Fitchburg, Leominster, Marlborough, Framingham and the smaller towns with sizes); nothing is guessed for towns without a map.
Checked on the Worcester basin (010900030102) with the repaired rivers, with and without, on two ordinary storms not used for the pipe under the hollow: 7 October 2023 and 14 March 2025 (28 and 33 mm, worst hour 6 mm), and on August 2021 (75 mm, worst hour 31).
1. Ordinary rain: roads with 30 cm or more in water that is not in a river's own open bed fall to half or less, both storms together. (Half, not a third: the closed hollows of fault 5b are still there.)
2. Of the roads within 300 m of the mapped Mill Brook tunnel (Worcester's culvert line from Salisbury Pond to the river), at most a quarter as many close in the two ordinary storms as without.
3. August 2021: at least a third of the roads that close without tunnels still close with them.
4. The river leaving the basin: highest flow within 25 % and hour within 3 (a tunnel is quicker than a flooded street, so more change than for a pipe is right).
No flood report is read for this. If all four are met it goes into the sealed runs together with the river repair, if the coordinator agrees, because it adds a map the first version did not have.
Result, 29 Dec 21:08Z: tunnels alone are NOT ENOUGH. 7 October 2023: 55 roads away from open beds close without them, 43 with them; near Mill Brook 18 and 9 (the marks were half and a quarter). The river: 8.5 and 9.7 m3/s, same hour. The other storms were stopped. What is left stands in closed hollows inside the city that have no drain at all, because their lowest spot is a car park or a yard and not a road (fault 5b): one of them, between Shrewsbury Street and East Park Terrace, holds 12 of the 43 roads and has the tunnel 120 m away.

## City drains as one package: marks written 29 Dec 21:08Z, before it was built
Three pieces together (experiments/city_drains.yaml): the mapped tunnels; a drain in every closed hollow where more than 30 per cent within 250 m is paved, not only where the lowest spot is on a road (a pond that the lidar sees keeps its water); and the pipe under a hollow as large as its paved land asks for. The first and the third failed alone, on other storms than the ones used now. So this is a third try at one fault, and its marks are harder where the reason for it is strongest.
Checked on the Worcester basin with the repaired rivers, with and without the package, on two ordinary storms not used so far: 11 April 2024 and 15 May 2025 (45 and 31 mm, worst hour 9 and 6 mm), and on August 2021 (75 mm, worst hour 31). Same way of counting as for the tunnels.
1. Ordinary rain: roads with 30 cm or more in water away from open beds fall to a third or less, both storms together.
2. Near the Mill Brook tunnel (300 m) to a quarter or less, both storms together.
3. Emptying: 12 hours after the last hour with 1 mm or more, at most one in ten of the roads at the top still holds 30 cm.
4. August 2021 still floods: at least a third of such roads remain.
5. The river leaving the basin: highest flow within 25 %, hour within 3.
No flood report is read. If it passes, it is offered for the sealed runs beside the river repair and the coordinator decides, because it adds a map. If it fails, fault 5 stays as it is for this version and the sealed runs go without it.
Result, 29 Dec 21:28Z: FAILED. 15 May 2025: 72 roads without the package and 49 with it (the mark was a third or less), near Mill Brook 26 and 15 (a quarter), twelve hours after the rain 43 and 31 roads still hold 30 cm (one in ten). April 2024 can no longer turn that, so the other two storms were stopped. The package stays a switch that is off. Fault 5 stays in this version as it is written above, and the sealed runs go without tunnels, city hollows and larger sag pipes. Three tries at it are over; the next one belongs to a new version.

## The sealed storms are NOT computed again (30 Dec 02:25Z)
The condition was that the repaired rivers pass the gauge check by the marks written before. They failed (rules/rivers.md). So the first 53 parts stay the one official result, as frozen, unread, with the known faults listed above and this one more: rivers that cross the grid or bend are braked and stand too high for their water. No key was opened and no report of these storms was read. The look of 5 to 7 January is not delayed.
City drains on the forecast of 28 December, Worcester basin, after they had failed their marks: 362 roads close without them, 282 with the tunnels, 240 with the whole package. Still off.

## Look now or wait: rule written 30 Dec 02:35Z, before the open storms were computed with the repaired rivers
The river repair failed its gauge check, so both kinds of river are known to be wrong: the braked ones (first 53 parts) stand too high for the water they carry, the repaired ones carry about 1.5 times too much at the peak. There is one look. It should not be spent on a list that a mended river would change.
So the 39 open storms are computed again with the repaired rivers (experiments/open_mended.json). The two runs span the fault: the right river lies somewhere between them. Same frozen weights, same rain, drains and heaviest hour. Checked by checks/river_swap.py:
1. LISTS, no report read. The share of the ranking's top 3 % (list A) that stays on the list when the rivers are swapped, mean over the storms, on all three scores.
2. SCORES, one look for each run at the open spots, old and new side by side: the ranking, water alone, busiest roads, length x cars, and the gain by water per report.
LOOK with the first run, 5 to 7 January, if list A keeps 90 % or more on all three scores AND the gain per report moves by less than 0.05 either way. (With 69 spots a change of ten points in the list is about the smallest that the look could see.) The answer then holds for the ranking whatever the river does, and the report says that river depths themselves are not judged by it.
Else WAIT: the look is moved until rivers pass their gauge check, the sealed storms are then computed again once with that version, and the first 53 parts are kept beside it.
Whatever comes out, faults 5a and 5b (city brooks in tunnels, closed hollows) are not covered by this and are named in the report.
A yardstick, printed beside it and not deciding: how much of the list stays between the first version (whole_open) and the second (second_open).
Yardstick, read 30 Dec 02:40Z before the new runs started: from the first version to the second, list A keeps 95.5 / 94.7 / 94.0 %, the list with the new model alone 91.8 / 91.5 / 88.6 %, water alone 89.7 / 91.1 / 87.8 %. List A holds the old model's water too, which steadies it. So the list with the new model alone is printed under the same mark: if A meets it and the other does not, the look may go ahead, but its reading "new model only" is reported as not settled.
Changed 30 Dec 02:55Z, before any of these runs gave a result: the open storms wait for the gauge check of the soil store (rules/rivers.md, "Soil water walks through the ground again"). If it passes, "the repaired rivers" above means that version, the best river we have, and the sealed storms can be computed again with it before the look; if it fails, the repaired version of 29 Dec is used for this check and the rule above stands as written.
