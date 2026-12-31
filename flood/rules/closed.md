# When the page may call a road closed

Written 31 Dec 2026, 10:41Z, before the run of ordinary rain exists and before any count with these rules.

Why: on 31 Dec Mo looked at the new map and said that the places it marks as closed make no sense. He is right. December 28 brought 67 mm in a day, a rain that comes about once a year. No such day closes 804 roads. Quinsigamond Avenue, Lamartine Street and Shrewsbury Street in Worcester are closed on the page before the storm has begun.

## Rule 1: ordinary rain (one rule for all 77 towns)
The model is run once with ordinary rain: 25 mm in 6 hours, the same everywhere, average soil, average rivers (prep/ordinary_storm.py). It falls several times a year, and roads don't close in it. So where the model puts 15 cm or more on a road in this rain, at any hour, the fault is the model's: a brook that really runs in a tunnel, a hollow whose drain is not known, a bridge that is missing from the ground, a road drawn in a river, water left from before.
- A piece of road counts as closed in a storm only where it is 30 cm deep over 6 m or more and stays under 15 cm in ordinary rain.
- A road whose deep pieces all fail this is 'not sure': drawn thin and gray, never counted, never in the list.
- The blue water of the page is drawn against the same measure: what stands there in ordinary rain is pale, like a pond.

## Rule 2: after the rain
Street drains empty a street within hours; the model lets low streets drain at a fixed small rate and has no drain in many hollows. So its hours of opening are not believed away from rivers: a piece that is not joined to a river counts as closed at most until 6 hours after the last hour with 1 mm or more. Beside rivers the hours stay as computed.

## Marks
1. Real floods must not vanish. September 2023 (Leominster) and the open storms with road reports: of the reported roads that the model closes, at most one in five may turn 'not sure'.
2. The rule must hit false closings, not all closings alike: the share that turns 'not sure' among closed roads without a report must be at least twice that among closed roads with one.
3. The biggest twenty closures left on December 28 are looked at by hand. If more than five of the twenty can't be true, the rule is not enough, and the page says so until the next one.

The sealed storms, their frozen ranking and the look of 5 to 7 January don't use any of this. It is a rule of the page.

## Added 31 Dec, 11:27Z, before the ordinary rain was read: footpaths are no roads
34 of the first 150 closed "roads" of December 28 are rail trails, towpaths and footpaths (data/footpaths.json, 672 pieces, already left out of the sealed scores). No car closes there. They leave the lists, the counts and the red; the map draws them as thin lines.

## First count, 31 Dec 12:52Z (results/closed_check.json)
September 2023: of 19 reported places that the model closes 1 turns 'not sure' (5 %), of 363 closed roads without a report 39 %. Marks 1 and 2 met. The other building storm, August 2021: 1 of 21, and 24 %. The 39 open storms: 5 of only 10 reported places (50 %), and 67 % of 2,712 closed roads without a report: marks 1 and 2 NOT met there. All together 14 % and 59 %, both met. In plain words: in cloudbursts the rule keeps the true floods and drops the false ones; in the smaller storms the model closes hardly any reported road (10 of 90), and half of those few were already wet in ordinary rain.
December 28: 804 closed roads on the page become 647, 82 of them 'not sure', the footpaths gone. Still far too many for a rain that comes about once a year.

## Rule 1b, written 12:58Z before it was counted
Looked at one by one, Martin Luther King Jr Boulevard in Worcester still closes: its deepest points stand in water in ordinary rain and are dropped, but the storm makes the same false pool larger, and the points beside it count. So: a stretch of 30 cm or more that runs on without a gap from points that stand in water in ordinary rain is the same water, and is 'not sure' as a whole. Same marks, counted for the same three groups. It stays only if mark 1 holds wherever it held before.
Counted 31 Dec 13:00Z: Rule 1b is NOT taken. September 2023 stays at 1 of 19, but August 2021 loses 10 of its 21 found places, the open storms 9 of 10, all together 40 %. It throws away true floods. What it teaches: the places that really flooded in August 2021 are often the ones where the model already holds water in ordinary rain. It has the right place and lets it flood far too easily. That is a fault of WHEN, and no rule on the page can mend it; the next version of the water has to (rules/when.md).
So the page keeps rules 1 and 2, and says plainly that it still marks more roads than really close.

## Mark 3, looked at by hand 31 Dec 13:03Z: NOT met
The twenty longest closures left in the first 150 of December 28, one picture each. At least eight can't be true in a once-a-year rain: Shrewsbury Street in Worcester (twice), Glennie Street, Route 9 under Edgell Road in Framingham (131 cm), Water Street in South Natick (182 cm among houses), MacPherson Road in Ayer (281 cm), Walker Road in Shirley (179 cm), Champeaux Road by East Brimfield Lake. Six are tracks through river meadows that do go under, where nobody reports a closure. So rules 1 and 2 are not enough and the page has to say so.

## Rule 3: a second witness (written 13:05Z, before it was counted)
The water alone closes too many roads. The ranking that passed the sealed look knows which roads tend to flood. So a road is red, 'likely closed', and counted, only where both agree: the water closes it by rules 1 and 2, and the road is among the first 3 % of the frozen ranking (list D, the ten-year water, so that the storm's own false water can't vote twice). A road that the water closes and the ranking does not have is 'possible': drawn light, listed apart, not counted.
Marks, on the same three groups (September 2023, August 2021, the open storms): (1) of the reported places that rules 1 and 2 leave closed at least four in five stay; (2) among closed roads without a report the share that goes is at least twice that among reported ones; (3) of the eight false ones above at least half go. If (1) fails the rule is not taken.
Counted 31 Dec 13:06Z: rule 3 is taken. Of the reported places that rules 1 and 2 leave closed 39 of 43 stay (September 2023 18 of 18, August 2021 17 of 20, the open storms 4 of 5); of 1,279 closed roads without a report 52 % go. Marks 1 and 2 met. Mark 3 is NOT met: the eight false closings above all stay, because they were picked from the top of the same ranking. December 28: 246 roads instead of 804. (Two of the three groups were used to fit the ranking, so their part is kind to it.)
So the red roads are fewer and better founded, and some of the largest are still false. The page says that the model floods roads too easily.

## What the red misses (31 Dec 14:00Z, found by the hourly check, counted again here)
"39 of 43 stay" counts only the reports that the water had already found. Of ALL 231 reported places in these 41 storms red holds 39 (17 %): September 2023 18 of 86, August 2021 17 of 55, the 39 smaller storms 4 of 90, and in 6 of those nothing is red at all. The ranking alone, cut in each storm to the same number of roads, holds 33. So the page says beside the red: no red does not mean no flood. Wherever 39 of 43 is quoted, 39 of 231 stands beside it.

## Rule 4, a trial for the next version: red by ranking and rain (written 14:02Z, before it was counted)
The water of the model does not know which storm floods a road (rules/when.md); the rain does as well. So the ranking picks the road, and the rain says how many: a road is red when its place in the frozen ranking (list D), as a share of all roads of the District, is at most c x q^4. q = heaviest 24 hours of rain at the road over the local 2-year 24-hour depth of NOAA Atlas 14. The power 4 is not fitted: in Atlas 14 here depth grows with about the fourth root of the years between storms, so q^4 grows like the rarity of the rain, and closures are taken to grow with it. c is set so that the 41 storms together have as many red roads as rule 3. The model's depth is shown, but has no vote.
Marks: (1) on the 39 open storms more reported places than rule 3 (4 of 90); (2) on the two building storms at least 35 of 141; (3) December 28 not above 246 red roads. All three, or it is not taken. This is one more look at open spots that were read 24 times, so a pass proves nothing by itself; the proof is the next storm or the frozen 38.
Counted once, 31 Dec 14:06Z (results/red_by_rain_4.json, look 25): rule 4 is NOT taken. With the same total of 655 red roads it holds 53 of 141 reported places on the two building storms (rule 3: 35, mark 2 met) and gives December 28 only 71 red roads (246, mark 3 met), but on the 39 smaller storms it finds 2 of 90 (rule 3: 4, mark 1 NOT met), and 14 of them have no red at all. No other power is tried on these storms: that would be choosing by the answer. What it does show: one day of rain against the local two-year day gives a far more sensible number of roads for a small storm like December 28; what floods single roads in small storms is in neither list.
