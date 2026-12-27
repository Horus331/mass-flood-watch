# More official flood reports: rule written before the reading and before any run on these storms (27 Dec 2026, 00:12Z)
Why: the open key holds 38 official places, too few to tell water from chance. The project's report file (docs/proto/events/reports.csv.gz) holds more, in storms no model of ours has run on. (Said plainly: I had skimmed the texts to see what they hold before writing this; no model has been near these storms.)

## Which reports
- Sources: National Weather Service storm reports, NOAA Storm Events, dated news and town records. No city-app reports, no crash records.
- Storms: role "new" or "new, available for testing" in docs/proto/events/storms.csv, from 1 Jan 2002 on (hourly radar rain; before that the rain grid is coarse). None of the 38 locked storms, none of the 23 held-out, none of the two building storms, none already in the open key (raw or clean).
- All storms that pass are taken. None is chosen or dropped by the size of its rain, by its place, or by any model.
- A weather report counts only when its type is FLOOD, FLASH FLOOD or HEAVY RAIN (the same as the shared key's rule).

## What a reader answers (two readers who do not see each other's answers, no model output, no score, no map but the road network)
For each place on a road that the text names: yes, damage, no or unclear, by RULE.md (yes = the words say water stood on, flowed over or had just washed out a PUBLIC road). Basements, a stream out of its banks with no road named as wet, trees, snow: no. "Closed due to flooding" is yes.
For each yes, the place, from the text alone:
- crossing: two named roads, by proto/rank/place_tool.py (limit 150 m).
- street: only one road is named and nothing along it. The point stays empty.
- stretch: "from A to B": the two crossings.
- landmark: a named thing that is not a road. The point stays empty and the thing is written down.
The same place in several reports of one storm is one place. A place outside the road network's towns is left out.

## What enters the key
- point: both readers say yes and place it within 150 m of each other: the mean of the two, tied to roads within 30 m, places within 150 m of each other joined, as in the shared key.
- street: both say yes and name the same road and town, no point, and the road is at most 1.0 km long in that town. All its pieces count as the place. Kept apart as its own kind; every result is given with and without this kind.
- a longer road with no point, a landmark, or two readers who differ: out, listed.
Mark for the reading: the two agree on yes / not yes for at least 90 % of the places both list.

Added 27 Dec 00:25Z, after the reading and before any run on these storms, because it uses more of the reports:
- road: both say yes and name the same road and town, but it is longer than 1.0 km or the spot is a landmark. All pieces of that road in that town are the place. This kind is used ONLY where each place is set against stand-ins of the same number of pieces, length and traffic (as in RULE_STATE.md), never in a "found among the top 3 %" score, which a long road would win by its length.
- A stretch from A to B is one place with the pieces at both ends.

## How it will be used
- One look, with everything written before it: the ranking, its weights (fitted on the two building storms only) and the lists without water. The rules of the look go into rules/second.md before the runs are read.
- The roads that are ranked in a storm: every road of the basins that hold a place of that storm, plus the basins that drain into them within the district.
- This is the extension of the shared key (docs/proto/rank/learn1_key), offered to the learned ranking as it stands. A storm used for fitting there is then marked, so that no result is called a test on storms it was fitted on.
