# First full run of moving water: rules written 15:42Z, 25 Dec 2026, before any storm was run
What runs: every small basin (HUC12) that holds roads of an open or tuning storm, 50 basins, 41 storms. 20 m squares with the 2 m ground shape inside. In order:
  ground   lidar; mapped openings; hidden culverts; brook beds (0.25 km2)
  rain     1 km hourly, as it comes
  soil     rules/ground.md, second build, by soil group
  pipes    connected paving drains to where the pipes come out (the brook). Rate: the street's own number from the drains piece where a street is in the square (the tightest one), else the middle for its paved share; never above 100 mm/h
           Inside an hour the rain is not even. Its rate is taken as an exponential spread around the hour's mean p, so the part above a rate C is p x exp(-C / p). That part stays on the street. Assumption, not checked here
  sags     street sags of 10 cm or more drain at 30 l/s to the nearest lower ground
  water    flood/water.py, roughness 0.08
Not in it: water that comes down a river from a basin above (big rivers will be too low), the soak-in limit, snow on the ground, tides, blocked drains.
Road number handed to the scorer: the deepest water over the road's own 2 m points, ground as the lidar sees it (a bridge deck is not cut). One number, no second choice.
Scored once on the open storms, as look 16: headline and fair score, beside the old model, simple map, busy roads and chance. Then averaged with the old model as D5 was (look 17). No change to any setting after seeing it without a new line here.
What would make me drop it: the fair score not above chance (its range touching chance), because then moving water adds nothing at this detail.

15:54Z, trial on basin 6 (2 storms, not scored): a storm with 0.06 mm of rain showed 2 % of roads over 15 cm, because road points outside the basin were read against ground inside it. Fixed: only points inside the basin count, and dry ground gives 0. The full run starts after this.

16:24Z: the full run is started again with the speed cap of 3 m/s (rules/water.md), because without it 50 basins need about 6 hours. Nothing had been scored or looked at, except the trial basin.

16:29Z: the stopped run had left results for 6 basins without the cap; removed so the two are never mixed. The ten-piece version (flood/run.py) gives the same depths as the job script on the trial basin (within 0.2 mm).

17:48Z: the full run is stopped after 6 basins and started again. Nothing was scored or looked at. Found while trying two basins for the river chain: the lidar ground has bridges taken out, and road lines sit a few metres off, so in two basins 20 to 29 % of roads have a point 1 m or more below the road on both sides. Water in the brook below would have been read as water on the road.
Fix: a road's own height is mended along its line. A gap is bridged straight across when it is deeper than 12 % of half its width (looked at for widths of 10 to 62 m). No street goes down and up again at 12 %; underpasses are gentler and stay.
Also saved from now on: the depth at every road point, so that another way of reading the road does not need a new run. The number that is scored stays the same: the deepest point.
From here the ten-piece version (flood/run.py) does the runs, and the old job script is gone.

18:25Z: the run is started a third time, only to use the quicker time loop (rules/water.md, same answers). Nothing was scored or looked at. The settings are the same.

## Result, 20:26Z, 25 Dec 2026 (looks 16 and 17)
49 of 50 basins ran. One (010700050206) lies outside the 2021 lidar; with the other edges of the survey, 2 % of road-storms have no depth and count as dry, and 1 of the 90 spots with them.

| List | All roads | Similar traffic |
|---|---|---|
| A1 moving water | 20.0 % (11 to 30) | 18.9 % (10 to 29) |
| Average of A1 and old | 18.9 % (11 to 28) | 20.0 % (12 to 29) |
| Old model | 17.3 % (10 to 26) | 12.7 % (6 to 20) |
| Simple map | 10.0 % (5 to 16) | 10.4 % (4 to 17) |
| Busy roads | 34.4 % (25 to 46) | 6.4 % (3 to 11) |
| Chance | 6.4 % | 6.1 % |

By the rule above: kept. The fair score is three times chance and its range does not touch chance.
Against the old model: can't tell (all roads +2.7 points, -7.8 to +12.8; similar traffic +6.2, -0.8 to +13.9). So it has not beaten the old model yet.
On all roads the list of busy roads is still far ahead, because busy roads are reported more.
3.2 % of roads hold over 15 cm, 1.4 % over 30 cm. Nothing in the model was set with flood reports.

## Second road test, the whole first version: rule written 26 Dec 02:35Z, before the run
What changed since the first: water no longer held back at bends, river beds dug, rivers handed on from basin to basin, soil water over six hours, storm files that begin with the rain before the storm, and roads read as metres under more than 15 cm (chosen on the building storms). Smooth streets and ponds are in only if their own rules let them in.
Run: all 39 open storms, every basin with a road of the test and every basin above it (experiments/whole_open.json, 23 jobs).
Two looks, no more: 18, the model as it is; 19, the model's metres of wet road x the cars that use it, because a road test counts what people report. Both beside the old model, the simple map, busy roads and chance, all roads and similar traffic.
Better than the old model means that the range of the difference on one of the two scores is above 0 and the other score is not lower. Anything else is "can't tell" or "worse", and is reported in those words.
If look 18 is lower than the first test on both scores, the changes made the rivers better and the roads worse; then I look for why on the building storms before anything else.

Added 26 Dec 03:40Z, still before the run. The other task on this project found that a list of simply the longest roads scores 24.4 % / 17.8 % on the 90 spots, and length x cars 35.6 % / 15.6 %. Metres of wet road favours long roads, so this has to be faced.
1. Both lists (baselines length, length_traffic) stand beside every score from now on.
2. A third score: take roads from the top of the list until they add up to 3 % of all road length. A list of long roads gains nothing there.
On the two building storms, all roads / similar traffic / by length: longest roads 19.9 / 17.0 / 6.4, length x cars 22.7 / 10.6 / 5.7, busy roads 13.5 / 5.4 / 5.0, chance about 6 on each; moving water of the first test (metres over 15 cm) 34.0 / 31.2 / 27.7, old model 31.2 / 32.6 / 26.2. So on those storms the water knows something that length does not.
For the second road test: the model must also be above both length lists on the similar-traffic score and on the by-length score. If it is not, the gain is road length, and I say so. "Better than the old model" is read on the similar-traffic and by-length scores; all roads is shown beside them.
Added 26 Dec 04:54Z, still before the run: since the rule was written the base also changed in four ways, each decided on the building storms and river gauges only (rules/squares.md, rules/rivers.md): no extra-deep city channels, pipes do not take standing water, soil water at once in towns, rivers that flow at the start. The run is cut into 41 jobs so that none is stopped by the time limit. Basins with fewer than 10 roads of the test and no spot are left out: 173 of 205,908 road-storms, which count as dry (one of them would have needed 53 basins).

## Old and new model together, a look on the building storms only, 26 Dec 09:31Z
Mo asked for several models combined. Every road takes the better of its two places in the lists (old model, new model). Building storms, all / similar traffic / by length: 39.0 / 34.8 / 29.2, against 37.6 / 30.5 / 24.8 for the new and 31.2 / 32.6 / 26.2 for the old model alone. The mean of the two places gives 35.5 / 31.2 / 25.5, the product 38.3 / 35.5 / 26.2. A gain of 1 to 4 points is less than these storms can tell from luck, and three ways were tried.
It is not in the first version and gets no look at the open spots now. It is a candidate for the second version, with its own rule before the look.

## Two wordings settled before look 18 is read, 26 Dec 12:42Z
1. Look 18, the model as it is, decides. Look 19 (x cars) is only shown.
2. "Above both length lists" means the number itself; the range is shown beside it. road_test prints the verdict by these rules.
3. How much the test can see: the range is some 7 to 8 points on either side, so a real gain under about 7 points will most likely read "can't tell". (Worked out by another check on this project, by swapping the first test's list and the old model at random by storm: a false win in 3.8 % of 400 tries.)
4. Results of the stopped runs (parts 2, 6, 11, 12) were lying in results/whole_open, and the scorer keeps the highest value it finds. They are taken out, and the open score now refuses to run when any of the 41 parts is missing.
5. Known hole: two basins of the upper Quinebaug (011000010101, 011000010102) lie outside the lidar, so the river below them gets nothing from above. Two of the 90 spots are in that basin, on the turnpike in Charlton, away from the river.

## Second road test, read once, 26 Dec 14:42Z: CAN'T TELL
All 41 parts, 90 spots, 39 storms. All roads / similar traffic / by length:
| List | All roads | Similar traffic | By length |
|---|---|---|---|
| New model (look 18, decides) | 24.4 | 17.8 | 15.6 |
| New model x cars (look 19, shown) | 28.9 | 17.8 | 16.7 |
| Old model | 17.3 | 12.7 | 9.1 |
| Longest roads, no water | 24.4 | 18.4 | 10.0 |
| Length x cars, no water | 33.3 | 21.3 | 13.3 |
| Busiest roads, no water | 34.4 | 6.4 | 13.3 |
| Chance | 6.8 | 6.9 | 6.5 |
Against the old model +7.1 (-2.5 to +17.0), +5.1 (-2.3 to +12.5), +6.4 (0.0 to +12.9). By the rule: CAN'T TELL from the old model, and NOT above the two lists of long roads among similar traffic. So the first version does not replace the old one, and a part of its place in the list may be road length.
Without the three storms whose files were made longer: 23.2 / 18.3 / 14.6 against 15.4 / 11.5 / 8.8 for the old model. The picture is the same.
Against the first test (20.0 / 18.9): all roads up, similar traffic one spot down. So the rule about "lower on both scores" does not apply.

Looked at afterwards, not planned, so these are ideas and not findings (14:45Z):
- Reports by officials, 38 spots: new 36.8 / 21.1 / 21.1, old 26.3 / 16.3 / 15.8, length x cars 50.0 / 18.9 / 15.8. Reports by the public and crash records, 52 spots: new 15.4 / 15.4 / 11.5, old 10.8 / 10.0 / 4.2, longest roads 25.0 / 23.1 / 5.8. The building storms had only official reports. A crash "in the rain" on a long highway may say little about water on it.
- Storms with 40 mm or more: new 25.0 / 20.5 / 13.6, old 12.7 / 14.1 / 7.3. Smaller storms: 23.9 / 15.2 / 17.4 and 21.7 / 11.3 / 10.9.
Nothing is changed because of these numbers, and the open spots get no further look until a second version has its own rule.

Checked 14:48Z, after the read: of 430 basin-storms in the 41 parts 404 are there. The missing 26 are the two upper Quinebaug basins outside the lidar, in 13 storms, known before. Nothing else is missing, so the numbers stand. road_test now refuses such holes too. One reported spot (31 May 2015, Sudbury Road in Concord) has no depth though its basin was run, and counts as dry; see roads that cross a basin edge, rules/second.md.
Of the lists that know nothing about water the busiest roads are ahead of the new model on all roads (34.4 against 24.4), and length x cars on all roads and among similar traffic (33.3 and 21.3). Both are named in every later road result.
