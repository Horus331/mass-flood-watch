# When: does the model know which storm floods a road?

Written 31 Dec 2026, 11:52Z, before anything below was computed.

The sealed look said: the storm's own water ranks the roads no better than the fixed water of a ten-year storm. That look compares roads within a storm. This is the other question, asked directly: the same road, storm against storm.

## The score
For every placed report of the 39 open storms (90 places) and of the two building storms: the share of the other storms in which that road held less water than in the storm that flooded it (ties count half). 50 of 100 is a coin. It needs no other road, so length and traffic can't help. The storms all brought heavy rain somewhere, so 100 is out of reach.
The same score for three lists that need no model: the heaviest hour of rain at the road, the heaviest 24 hours, and the whole storm's rain.

## Marks
1. The model knows WHEN if its score is above the best of the three rain lists, and the 95 % range of the difference (whole storms drawn again) is above 0.
2. Level with rain: the difference lies within 3 points and its range holds 0. Then the page may use the model for where and the rain for when, and says so.
3. Worse: the model hides what the rain alone would tell.

## What is tried against it
The water that the model puts on a road in ordinary rain (rules/closed.md) says nothing about a storm. So: points that hold 15 cm or more in ordinary rain are left out, and the road's water is what the other points hold. Same score, same marks. It is computed once, with the ordinary rain as it was run, no number is chosen by the result. The open reports have been read 23 times before; this counts as looks 24 and 25 and proves nothing by itself: what passes goes into the next sealed test.

## Result, 31 Dec 11:58Z (look 24)
A first run gave the model 80 of 100 and was wrong: each storm was computed only where its rain or its reports were, and a road that was not computed counted as dry. Now a storm is a comparison for a road only if the road was computed in it, for every list alike (18 other storms in the middle).
Open storms, 89 places: model water 57.8, whole storm's rain 56.3, heaviest 24 hours 56.0, heaviest hour 51.3. Model minus the best rain list +1.5 (-9.4 to +11.9). Mark 2: LEVEL WITH RAIN. Both are close to a coin. The two building storms: 96.6 against 99.8, both storms far above the others in everything.
So for WHEN, the model adds nothing to the rain yet, as the sealed look said. The try without ordinary water follows once that run is in.

## City drains, tried again because the tunnels had a wall in them (written 31 Dec 11:58Z, before the mended run gave a result)
The package of 29 Dec (rules/sealed.md: tunnels, a drain in every closed hollow of a city, a pipe as large as the hollow's paved land asks for) failed its marks. Looked at today in ordinary rain, the water stood 2.4 to 3.4 m higher on one side of a square's corner than on the other, inside the same tunnel: the mapped line was cut into the 2 m ground as single cells that touched only at their corners, and the flow passes sides, not corners. So every tunnel was dammed in several places (Shrewsbury Street, Quinsigamond Avenue, West Boylston Drive). Mended in terrain.tunnels, test_tunnels.py fails without the mend. No accepted version used tunnels, so no result changes.
The same five marks as on 29 Dec, on the Worcester basin, now with the soil store (stored_alone against city_next): the ordinary rain of rules/closed.md and 11 April 2024 (45 mm), and August 2021 for mark 4.
1. Ordinary rain: roads with 30 cm or more away from open beds fall to a third or less, both together.
2. Within 300 m of the Mill Brook tunnel to a quarter or less.
3. Twelve hours after the last hour with 1 mm, at most one in ten of the roads at the top still holds 30 cm. (The ordinary rain is followed for 7 hours after its end only; there the mark is one in five.)
4. August 2021: at least a third of such roads remain.
5. The river leaving the basin: highest flow within 25 %, hour within 3.
If it passes, the whole District is computed with it for the next version, and the gauges and heights are checked again before anything reaches the page.

## Walls across the brooks (found 31 Dec 12:08Z, in the version that passed too)
The passage from square to square is read strip by strip, from the lowest spot of one side to the lowest of the other. Where a strip holds a second low spot beside the bed, the bank between them counts as a wall across a bed that is open. In the version that passed (stored): Worcester basin 113 of 8,724 brook steps have such a wall of 0.3 m or more, 50 of 1 m or more, the highest 3.5 m; basin 010700050201 56 and 8. Each is a dam that no one built: the brook backs up behind it and stands in the street, in ordinary rain as well. It explains water that stands before the rain and never leaves.
Mend: grid.fine_inside open_beds (terrain.open_beds, test_open_beds.py). Tried in ordinary rain on the Worcester basin alone and together with the city drains (drains now run as far as 1,500 m where nothing lower lies within 400 m). Marks as above. If roads closed by ordinary rain fall to a third or less, the version is computed for the 12 gauges first (rules/rivers.md, same marks), because a brook without dams sends its water down faster.

First reading, 31 Dec 12:25Z, ordinary rain on the Worcester basin, roads with 30 cm or more / 15 cm or more / still 15 cm seven hours after the rain: the version that passed 102 / 172 / 102; package with the walls in the tunnels 58 / 117 / 74; tunnels without walls 48 / 102 / 60; walls across brooks opened and nothing else 93 / 160 / 81; everything together 33 / 84 / 38. So the walls alone were not the main cause; the tunnels, the drains and the walls together are. Mark 1 is met on this storm (a third is 34). April 2024 and August 2021 are running.

## The gauges once more (written 31 Dec 12:34Z, before the runs start)
experiments/next.yaml, the same 44 runs at the same twelve gauges as the version that passed (77 %, 73 %, 0.98). The same three marks: highest flow within half to twice in 70 %, hour near enough in 70 %, middle of model / river 0.75 to 1.33. Nothing is read before all are in. Not met: the version stays out of the page and of any list. Met: the District is computed with it.

Second reading, 31 Dec 13:15Z, Worcester basin. Roads with 30 cm or more away from rivers, without the mends and with them / within 300 m of the main tunnels: 11 April 2024 136 and 48 / 108 and 24; ordinary rain 101 and 33 / 79 and 17; August 2021 255 and 141 / 193 and 95.
1. Ordinary storms, both together: 81 of 237, 34.2 %. Mark a third: NOT met, by two roads. 2. Near the tunnel 41 of 187, 22 %: met. 3. Emptying: six hours after the ordinary rain 30 % still hold 30 cm (mark one in five): NOT met; seven hours after August 2021 21 %. 4. August 2021 keeps 55 %: met. 5. The river: April 27.6 and 34.1 m3/s (+24 %), 2 hours earlier: met; ordinary rain 10.8 and 21.8, August 2021 37.4 and 65.0: NOT met. The water that stood in the streets now reaches the river. Which of the two rivers is right only a gauge can say.
So by its marks the package is NOT passed as it stands, though it takes away two of three false closures. The gauge runs decide whether the higher river is the true one.

## People near the water: the rain observers' own answers (written 31 Dec 14:20Z, before any answer was set against the model)
2,084 daily answers of CoCoRaHS volunteers to the question about flooding where they live: none, minor, unusual, severe. Only storms open for building (the 39 open ones and the two building storms); the file with the test storms stays shut. An observer counts when there are both storms with a yes (minor or more) and storms with 'none' from the same person: people are never compared with each other, and a blank is no answer. Several answers of one person in one storm count as one, yes if any is yes. The answer speaks of the surroundings, so the measure is fixed as: the share of the computed roads with their middle within 1 km that hold 15 cm or more at any hour of the storm; at least 5 such roads.
Score: over all pairs of a yes storm and a none storm of the same person, how often the yes storm has the higher value (ties half); each person's pairs count together as the number of that person's yes answers. 50 is a coin. Beside it the rain at the place: heaviest hour, heaviest 24 hours, whole storm.
Marks: 1. the model's water helps to say WHEN if it is above the heaviest 24 hours of rain and the 95 % range of the difference (persons drawn again) is above 0. 2. Range holds 0: level; then the page takes WHEN from the 24-hour rain, because it is the simpler one. 3. Below: the same. Second list, told but not deciding: the same water without roads that hold 15 cm in ordinary rain.
Read once, 31 Dec 14:03Z (results/observers.json): TOO FEW to say anything. Only 5 persons have both a storm with flooding and one without among the 41 computed storms with five computed roads near them (7 yes, 10 none). Model water 36, heaviest 24 hours 14, heaviest hour 54, a coin 50, with ranges from 0 to 60: noise. The many answers lie on days that the model never computed. No mark is met or missed. What would answer it: the model run on every wet day at a few observers' places, not only on known flood storms; that is a new set of runs with its own rule.

## Fire calls: an answer key nobody has used (written 31 Dec 14:08Z, before any call was set against a list)
Fire departments' own records of street water, 2014 to 2025, private (FEMA's terms), 95 calls outside the sealed, locked and frozen storms. Dates are checked here once more against the windows of those storms. They can't say WHEN: one call per place, and most of their storms were never computed. They can say WHERE, for a ranking that is fixed: list D (the ten-year water) for a storm that is the same everywhere, frozen since before they were collected.
Counted: calls marked believable; one place = one road and one day. Hit: the road is among the first 3 % of all District roads without footpaths. Beside it the same ranking without water, length x cars, the busiest roads, and chance (length). Two readings: all places, and only roads that no earlier report of ours names.
Marks: the water helps if the ranking has more hits than without water and the 95 % range of the difference (days drawn again) is above 0; the ranking beats the traffic list by the same measure. Few places, so 'not settled' is the likely answer; it is told as such. Only totals leave this computer, never a street.
