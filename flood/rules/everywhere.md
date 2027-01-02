# Fine water over a whole area: rules written 1 January 2027, 12:24Z, before any run
Mo, 1 January: the water has to show over the whole map, on 3 m squares if they are better, not only around the streets that we already say are closed.
He is right about a fault in the design: the fine run on the page (2 m, with buildings) is made only where the 20 m run closes a street. A street that the 20 m run keeps dry is never looked at closely, so the fine run can't find a place that the 20 m run misses.

## What was done before, and what is new
On 27 and 28 December (rules/finest.md, one_metre_squares.png) 1 m squares ran on 2,509 tiles along the first tenth of the roads OF THE 20 m RUN, in the three wettest hours, with the street's own water only. They saw far more water along the streets, and did not tell better which roads people report (34 of 55 and 44 of 86 spots lay on a tile at all). That result stands and is not repeated.
New here: (1) a whole rectangle, every square in it, no tile chosen by the 20 m run; (2) water from above comes in over the rim, so brooks and rivers run too; (3) buildings are walls; (4) the whole storm, not three hours; (5) the key of 1 January, water told apart from damage; (6) MassDOT's repeat places.

## Areas
Rectangles of 6 x 6 km on the 20 m grid, each put where most places of its own storm and MassDOT's places fall, found from the places alone: Worcester, basin 010900030102, corner 264400 4679800 (35 of the basin's 37 water places of August 2021 and all 5 repeat places); Leominster and Fitchburg, basin 010700040103, corner 270000 4707400, for September 2023 the same way (7 of the 9 water places and both repeat places), as the second area. A road counts to an area when half of its points or more lie in it.
Storms: August 2021 and the 10-year storm in Worcester, September 2023 and the 10-year storm in Leominster. Same rain, same losses, same drains as the page's version. Three ways on the same ground: the town run (20 m with the 2 m heights inside), 3 m squares, 2 m squares.

## What is read
Water on a road as on the page: deepest at a point, never deeper than its level stands above the road; squares with their middle within 4.5 m of the point, for 2 m and 3 m alike. A road closes at 30 cm.
1. Places with water on the road (August, September) whose road has 15 cm, and 30 cm; roads closed with no report of any kind.
2. The same at equal numbers of roads: each way names as many roads as the town run closes, longest under 15 cm first (the order used in every road score). Places won and lost against the town run.
3. Repeat places with 15 cm in the 10-year storm, of those in the area, within 120 m of the pin (the whole street where the list gives no spot).
4. 3 m against 2 m: order of the roads, found, false, as in finest.md.
5. Time per km2 and storm hour.

## Marks
- FINDS MORE: at equal numbers of roads, over both areas, more places won than lost with a one-sided sign test under 5 %. FINDS FEWER: the same the other way. Anything else: can't tell, and it is said that way: it looks better, it isn't shown to find more.
- REPEAT PLACES: more of them wet than in the town run, and not simply because every road gets wetter: the share of all roads of the area over 15 cm is told beside it.
- 3 m IS ENOUGH when against 2 m the order of the roads is 0.90 or more, 80 % or more of the wet points are found and 20 % or less are false, in both areas and both storms. Then 3 m is taken, because it costs about a third. Otherwise 2 m.
- GOOD FOR THE MAP, whatever the first mark says, when it does not find fewer, no repeat place is lost, the water adds up to 1 %, and in ordinary rain it closes no more roads than the town run does in the same area. The last is tried only when the others hold.
Both areas and storms helped to build the model, so nothing here is proof of skill in a new storm.

## A quicker and truer engine for the fine squares: 12:56Z, before any run of the trial was read
flood/steps.c: the same equations as plain.c, but every block of 31 x 31 squares takes steps as long as its own water allows (1, 2, 4 or 8 times the shortest). Measured on 2.4 x 2.4 km of Worcester, 3 m squares, 30 mm an hour for half an hour on wet ground, against plain.c with steps a third as long (.15):
| Engine, length of a step | mean difference | 99.9 % of squares within | same squares over 15 cm | over 30 cm |
|---|---|---|---|---|
| plain.c, .5 (the street views of the page) | 1.15 mm | 23 cm | 98.0 % | 96.7 % |
| plain.c, .7 | 3.0 mm | 48 cm | 95.8 % | 89.8 % |
| steps.c, .5 | 0.40 mm | 1.3 cm | 98.8 % | 99.0 % |
| steps.c, .7 | 0.44 mm | 1.4 cm | 98.7 % | 98.9 % |
| steps.c, .9 | 4.2 mm | 72 cm | 91.2 % | 82.6 % |
So steps.c at .7 is nearer to the truth than what the page uses, and about twice as quick. The trial runs with it. Found beside it: the street views of today's page hold short-lived peaks that are not water (up to 2 m on one square in a thousand, 3 % of the squares over 30 cm); the next page gets the new engine.
In the same piece of Worcester with the real storm (2.4 x 2.4 km, hours 3 to 6) the new engine took 22 s where the old took 58 s, and 65 roads close, not 73: 8 closings were such peaks. First run of the trial stopped before it reached the fine squares, and started again with the new engine.

## Three gaps of the fine run mended, 13:45Z, before any score of the trial was read
The street views of the page lie around one street, and what they leave out comes in over their rim. Over a whole area it has to be put in: (1) what street drains and pipes take comes out again where their brook starts, ten minutes later, and a drain stands still while the water at its end is higher; (2) the rivers from the basins above and the quiet flow of the brooks come in where the town run has them; (3) at the line of a basin, water leaves as in the town run. Water that the town run puts on a whole 20 m square where a brook starts goes into the lowest 60 m2 of it here. A rehearsal without them (Worcester, August 2021, hours files without the basin above) was looked at for the picture and the program only.
The fine part of the first trial run was stopped; its town runs are used again.
By mistake two files of that stopped run were scored at 14:12Z before the new ones came (August 2021 and ordinary rain in Worcester, 3 m, without brooks, drains and rivers put in): 24 against 22 of 35 water places at equal numbers of roads, 3 won and 1 lost; repeat places in ordinary rain unchanged but Flagg Street. They are written over by the new run. Nothing in the program or the marks was changed after it.

## A live forecast at fine squares: a stored map moved by the live run (written 1 Jan 2027 14:28Z, before any fine map of two storms was there to compare)
Cost first: on GitHub's machines (4 cores) 3 m squares take about 2.1 s for a km2 and an hour of storm. All of District 3 (4,445 km2) for a storm of 24 hours is about 62 machine hours, 4 to 5 hours on 14 machines; a forecast of 48 hours twice that. Good enough for a past storm, too slow for a live forecast that is made again every few hours.
The nearest thing that still covers every street of every town by one rule: the fine squares are computed once for a storm of fixed size (the 10-year storm), and kept. Live, the town run (20 m) is made as today; in every town square its highest level is set against its own level in the stored storm, and the stored fine water is moved up or down by that difference: depth = stored fine depth + (town level live - town level stored), never below 0. Where the town square is dry live, the fine water is dry. No street is chosen, nothing is left out.
Tried on: August 2021 in Worcester and September 2023 in Leominster, each told from the 10-year storm of the same area, against the fine run of that storm itself. Ordinary rain the same, as the hard case.
GOOD ENOUGH: at the road points, for 15 cm and for 30 cm, 80 % or more of the wet points found and 20 % or less false, in both areas (the marks of finest.md). Shown beside it: the same numbers for the town run as it is, which the page shows today. If it beats the town run but misses the marks, it is offered as that: better than today, not as good as the fine run.
Also tried for the replay of a past storm: the hours between, from the deepest fine water and the town run's own rise and fall (the same rule with the storm's own town run), against the fine run's own hours.

## First of the two areas read, 1 Jan 2027 15:20Z: Worcester, 3 m, August 2021 and ordinary rain
| Worcester, 1,903 roads | town run, 20 m | 3 m |
|---|---|---|
| roads with 15 cm / closed | 365 / 212 | 418 / 245 |
| water places with 15 cm, of 35 | 25 | 27 |
| among the first 212 roads | 22 | 24 (3 won, 1 lost: can't tell) |
| closed with no report | 185 | 218 |
| ground over 2 cm / 15 cm / 30 cm | 9.1 / 6.4 / 3.7 % | 12.7 / 7.4 / 4.4 % |
| ordinary rain: closed | 85 | 94 |
Ordinary rain in Leominster closes 0 and 1 roads, so the low streets of downtown Worcester are a fault of that place in the town run (its tunnels are open brooks in this version; version C covers them), and finer squares don't mend it: the last mark (no more closed roads in ordinary rain) is missed there, 94 against 85.
Cost again: the big storm took 64 minutes for 36 km2 and 31 hours, 3.4 s for a km2 and an hour, not 2.1 as in light rain. A 24-hour storm for the District: 60 to 100 machine hours, 5 to 7 hours on 14 machines.

## The limit on speed (found by the hourly check, tried 1 Jan 2027 15:27Z)
The fine squares ran with nothing faster than 3 m/s, as the street views do; the town run has 5. On a made-up steep brook the hourly check found 2.14 m of water with 3 m/s where 1.46 m belong. In 2.4 x 2.4 km of downtown Worcester (August 2021, hours 3 to 8) the wet ground stays the same (8.88 and 8.90 % over 30 cm) and deep water falls by 14 cm or more on a tenth of its squares, but 92 roads close, not 102 (town run 85): more than half of what the fine run closed beyond the town run there came from the limit.
Decided before any score with 5: the fine run gets the town run's 5 m/s, because the two must be the same water, whatever the places say. Worcester (August 2021, ordinary rain) and Leominster (September 2023) run again with it, and the marks are read on those; the 24 against 22 with 3 m/s is told beside them.

## Ponds and lakes (seen in the picture, 15:28Z)
The straight line down the middle of Coes Pond is the brook's bed, cut 61 cm deep into the flat lake surface of the laser map so that the brook runs on; the change to paler blue is the 15 cm step on water that lies 5 to 20 cm above that surface. No seam, no start level. But a pond is not a flood: mapped lakes and ponds get one flat grey-blue of their own on every map; water beyond their shore is drawn as water.

## Looked at beside the marks, 1 Jan 2027 15:34Z (1.8 x 1.8 km of downtown Worcester, August 2021, hours 4 to 7, 5 m/s; decides nothing)
Against 2 m squares, road points: 3 m squares find 97 % of those over 15 cm and 99 % of those over 30 cm, with 7 and 8 % false; the town run 80 and 77 %, with 10 and 8 % false. Taking the lowest ground instead of the mean where a brook's bed is cut makes 3 m worse (87 and 84 %), so the mean stays.
Downtown Worcester in ordinary rain is a fault of the version, not of the squares: in its basin 103 roads close in the version of the page, 40 in next.yaml with the tunnels and city drains (rules above in when.md, 1 January 01:58Z), at the price of 14 reported places closed in place of 19, which at equal numbers of roads is no loss. So no District map at 3 m is built on the page's version: it waits for version C to be read, and is built on C if C passes.
The stored map for the live forecast is set to zero where the town run is dry; what share of the places that the town run misses it still finds is given beside its marks (the hourly check found 39 % on the first files).

## Second try for the live forecast: a ladder of stored maps (proposed by the hourly check, written 1 Jan 2027 15:56Z, before any file with 5 m/s was there)
One stored map goes to zero where the town run is dry, so it can't find what the town run misses (39 % of it on the first files). Beside it: fine maps of two storms of fixed size are kept (the ordinary 25 mm and the 10-year storm; a bigger one later), and every square is read between them by the most rain in three hours on end over its basin. Where the town run is wet live and in both maps its level still moves the water. Beyond the larger storm the larger map is used as it is, and it is said.
Tried on August 2021 in Worcester first, then September 2023 in Leominster. GOOD ENOUGH: 80 % found and 20 % false at 15 and 30 cm at the road points in both areas, at least 60 % of what the town run misses at 15 cm, and no more false closed roads than the one stored map has.

## What the 35 places can and can't show (the hourly check's counts on the files with 3 m/s, noted 15:58Z)
The roads that the town run closes in ordinary rain (85) hold 16 of the 35 reported places; the 127 it closes only in August 2021 hold 5. So those closings are wrong as warnings of an ordinary rain, and they do mark streets that flood. Decided: a road that is wet in ordinary rain never counts as a warning, and it may be shown as a known low street; the order of the roads is given with and without them beside mark (4) of version C, and decides nothing there.
With 3 won and 1 lost in Worcester and seven places in Leominster the first mark can hardly say FINDS MORE: it would need about 7 to 1. My forecast for 5 m/s is CAN'T TELL as well. 3 m is then taken for how the water lies on the street, and it is said that way; to show that it finds more would take some 200 places with water.

## How pieces meet (written 1 Jan 2027 16:00Z, before the test)
The whole District can't be one rectangle: every basin is cut into rectangles, and each gets what crosses its rim from the town run. Near the rim the town run's water is not the fine water. Tested downtown in Worcester (August 2021, hours 4 to 7): a rectangle against one that reaches 900 m further on that side; the squares over 15 cm are compared by their distance from the rim that is cut. The pieces overlap by twice the distance from which on 95 % of the squares over 15 cm are the same (found in both, of those in either), and at least 120 m; each square is taken from the piece whose rim is further away.
READ, 1 Jan 2027 16:02Z: of the squares over 15 cm the same are 92 % within 30 m of the cut rim, 97 % at 30 to 60 m, 95 % at 60 to 120 m, 97 % at 120 to 180 m, 98 % from 180 to 600 m and 100 % beyond; the depths differ by 1 cm or less on average. So from 120 m on the line can't be seen, and the rectangles reach 180 m beyond their cores (flood/site/rects.py: 65 basins, 387 rectangles of 6 km at most, 4,443 km2 of the District, 5,213 km2 to compute). One rim in one storm; the pictures are looked at along more lines before the page gets them.

## Worcester, August 2021, with the town run's limit of 5 m/s: READ 1 Jan 2027 17:05Z (run 53158894337; found first by the hourly check)
24 of the 35 places with water among the first 212 roads against 22 of the town run, 3 won and 1 lost, as with 3 m/s: CAN'T TELL. 233 closed roads, not 245 (town run 212); 205 closed without a report, not 218 (185); 29.7 km over 15 cm, not 30.4. So over the whole square the low limit explains 12 of the 33 extra closings, about a third, not over half as in the small piece downtown.
Cost: 74 minutes for 31 hours and 28.8 km2 of open ground (36 km2 with roofs and land outside): 4 s per km2 of land and storm hour. The District (5,219 km2 to compute) then takes some 10 hours on 14 machines for a storm of 24 hours, NOT 5 to 7 as told at 15:20Z with the low limit. If only the heavy hours are run fine, about half of that.

## The check of the stored maps was wrong in three ways: mended 1 Jan 2027 17:05Z, before any file with 5 m/s was read with it
1. It took the deepest of the 3 x 3 squares around a road point, so that brooks and ponds beside a road counted as water on it. The marks (80 % found, 20 % false, 60 % of what the town run misses, no more false closings) now go by the rule of the page, everywhere.on_roads: squares with their middle within 4.5 m, never deeper than the water stands above the road, culverts that run over from the live town run, a road closed with one point of 30 cm. The height of the ground beside every road point is kept once for an area (results/everywhere_roads). The old numbers are printed beside them as "beside roads". (The look at 3 m against 2 m squares of 15:34Z used the rule of the page already.)
2. The ladder had no dry rung: any small rain brought the whole map of ordinary rain. Now it starts with dry ground at 0 mm, and a test holds it to no water without rain (tests/test_ladder.py).
3. One number of rain for a whole basin hid the storm (33 to 144 mm in Leominster's in September 2023). Now every square is read by the rain that fell on it, between the middles of the rain cells.
The two storms first chosen say little about reading BETWEEN two maps: August 2021 in Worcester has the same rain as the 10-year storm, September 2023 in Leominster lies beyond it. Added before any run: September 2021 in Worcester (about 43 mm in three hours) and August 2021 in Leominster (about 36), and a larger map, the storm of 500 years (128 mm in three hours, 263 in a day; prep/design_storm.py 500). The marks stay as they were and are asked of all four storms. No report of a flood is used here, only water against water.

## Joined basins and the rectangles (17:05Z)
Version C computes six groups of basins as one. The rectangles are now cut from the same groups (the "join" of the run's own list): 58 basins, 370 rectangles, the same 5,219 km2; cut one by one, a river on the border of two basins would leave the land there again.
The mended reading was tried on the files with 3 m/s: applied to a fine run itself it gives the page's own depth at 99.97 % of the road points (within 4 cm). It decides nothing there.

## The trial with 5 m/s, both areas: READ 1 Jan 2027 17:55Z (run 53158894337; the hourly check has the same numbers)
| | town run, 20 m | 3 m squares |
|---|---|---|
| Worcester, Aug 2021: of 35 places with water, among the first 212 roads | 22 | 24 |
| Leominster, Sep 2023: of 7 places with water, among the first 45 roads | 5 | 7 |
| closed roads, Worcester / Leominster | 212 / 45 | 233 / 71 |
| of them without a report | 185 / 34 | 205 / 50 |
| ordinary rain, Worcester, closed | 85 | 95 |
| 10-year storm, closed, Worcester / Leominster | 357 / 18 | 453 / 27 |
Mark FINDS MORE: 5 won, 1 lost, 10.9 %: CAN'T TELL. Mark GOOD FOR THE MAP: fails on ordinary rain (95 against 85), which is the version's fault downtown; it is asked again on version C's water. Repeat places: none lost; May Street and Pleasant/Adams Streets get wetter (14 to 24 and 8 to 18 cm in the 10-year storm), South Street and Route 12 stay dry. Whether 3 m is enough waits for the 2 m run.

## Ladders by other measures, written 1 Jan 2027 17:56Z, before the September 2021, August 2021 (Leominster) and 500-year runs exist
Found by the hourly check on August 2021 in Worcester: in the square that storm and the 10-year storm have the same most rain in three hours (64 mm) and not at all the same rain in a day (76 and 124 mm), so the ladder by three hours gives far too much water there (half of what it calls wet is dry). Two more ways are tried beside it and named now:
- ladder by 24 hours: the same, with the most rain in 24 hours on end (or the whole storm where it is shorter);
- ladder by the town run (STAGE): the weight between two maps is where the live town run's mean depth over 300 m x 300 m lies between those of the two maps (0 to 1); where the two differ by less than 0.5 cm the rain of 24 hours decides.
Marks unchanged: at the road points 80 % found and 20 % false at 15 and at 30 cm, 60 % of what the town run misses, no more false closings than the one stored map. August 2021 and ordinary rain in Worcester, and September 2023 from the 10-year storm in Leominster, have been seen with these ways: they count for nothing. Judged ONLY on September 2021 in Worcester and August 2021 in Leominster, and on September 2023 in Leominster once the 500-year map is there (seen before without it; said beside it). If several ways pass, the one with the fewest false closings; if none passes, the live forecast stays on the town run and that is told.

## Only the heavy hours on fine squares (written 1 Jan 2027 18:10Z, before the test)
The storms of the page last 31, 55 and 54 hours: run fine in full they take some 800 machine hours, over two days on 14 machines. site/fine_run.py runs fine from the hour before the first 1 mm to three hours after the last 2.5 mm over each rectangle; afterwards the last fine water is moved by the town run's own rise, and where the town run gets wet later its level counts. By the plan that is 75, 212 and 146 machine hours for August 2021, September 2023 and 28 December, some 31 hours in all on 14 machines.
GOOD ENOUGH when against the run of all hours 98 % of the squares over 15 cm and of the road points over 30 cm are found with 2 % false or less. Tried on 2.4 x 1.5 km of Worcester in August 2021, where a brook goes on rising after the rain is weak elsewhere; then on one rectangle with a large river before the whole District.
READ, 18:12Z, Worcester: 9 of 31 hours run fine, the rest by the town run. Squares over 15 cm found 99.6 %, false 1.6 %; road points over 30 cm found 99.6 %, false 0.0 %; the same 25 closed roads; the hour in which a square reaches 15 cm the same at 99.4 %, the hour it leaves within one hour at 84 %. PASSED here, in an eighth of the time (63 s against 507, with twice the cores). The rectangle with a large river is still to be tried, in the first parts of the District run.

## Heavy hours only, the hardest case (written 1 Jan 2027 19:01Z, before the run)
Worcester was an easy piece. The hourly check set the last fine hour beside the flow of version C at the end of every basin: on 28 December the river tops later in 37 of 57 basins, in 13 of them the flow then stands under 75 % of its top; the lower Blackstone in August 2021 stands at 18 %. There the fine map is mostly the town run's rise put on top. So two rivers are tried, all hours against heavy hours, by the marks as they stand (98 % found, 2 % false, squares over 15 cm and road points over 30 cm): the Blackstone with 010900030103 and 05 in August 2021 and the Assabet's lower part 010700050104 on 28 December, each in the rectangle where most of the town run's water tops after the fine hours. Both must pass. If one fails, the fine run goes on until the town run's water has topped in the rectangle, and where that costs too much those squares are shown as 20 m water and named so.

## The ladders on a storm nobody had read, first of three: Leominster, August 2021, READ 1 Jan 2027 19:04Z (run 53176265928; from ordinary rain and the 10-year storm)
Little water: 180 road points over 15 cm, 12 over 30 cm, 2 closed roads; the town run finds 11 % and 0 %.
| | found / false, 15 cm | found / false, 30 cm | of what the town run misses | false closed |
|---|---|---|---|---|
| one stored map moved | 0.33 / 0.53 | 0.08 / 0.95 | 0.25 | 5 |
| ladder, 3 hours of rain | 0.94 / 0.42 | 1.00 / 0.67 | 0.94 | 3 |
| ladder, 24 hours of rain | 0.94 / 0.35 | 1.00 / 0.70 | 0.94 | 3 |
| ladder by the town run | 0.75 / 0.09 | 1.00 / 0.33 | 0.73 | 2 |
Marks 0.80 / 0.20 and 0.60: NONE passes here. The ladder by the town run comes nearest (0.05 short at 15 cm; at 30 cm twelve points say little). September 2021 in Worcester and September 2023 with the 500-year map are still to be read.
READ, the Blackstone, August 2021, 1 Jan 2027 19:50Z (run 53184404674, 8.7 km2, 10 of 31 hours fine): NOT PASSED. Squares over 15 cm found 84 %, false 6 %; road points over 30 cm found 70 %, false 0 %; two of four closed roads; nine in ten wet squares only within 93 cm. So "heavy hours only" is out for rivers, whatever the Assabet says, and what stood at 18:12Z for Worcester holds for places without a big river.
As written at 19:01Z the fine run now goes on until the town run's water has topped in the rectangle (fine_run.until): the first hour, not before the heavy ones end, from which on all but 2 % of its squares over 15 cm have come within 5 cm of their deepest. In Worcester that adds no hour or one or two. The same two rivers are tried again with the same marks before anything else. What it costs is counted from the hours files (fine_run windows) before the District is started; the hourly check's estimate is 95 and 193 machine hours for August 2021 and 28 December, where the heavy hours alone gave 64 and 135 on the same count.

## Worcester, September 2021, READ 1 Jan 2027 19:51Z: no ladder passes, and the storm is an easy one
Road points found / false at 15 cm, at 30 cm, share of what the town run misses, false closings (442 roads closed by the fine run, the town run finds 335): one stored map moved 0.88 / 0.03, 0.93 / 0.02, 0.64, 11; ladder by 3 hours of rain 0.87 / 0.04, 0.87 / 0.02, 0.60, 14; by 24 hours 0.98 / 0.07, 0.97 / 0.03, 0.94, 19; by the town run 0.95 / 0.06, 0.95 / 0.03, 0.84, 19. All ladders miss the last mark alone (no more false closings than the one map, 11); it stays as it was set.
It is no evidence for reading between maps (the hourly check): that storm brought 111 mm in a day, the 10-year storm 124, and the 10-year map untouched gives 1.00 / 0.15 and 1.00 / 0.09 there and finds 0.99 of what the town run misses. That row, the nearest map as it is, is printed from now on beside the others.
So two storms from the middle are added, named before they run: July 2021 in Worcester (74 mm in a day, 49 in three hours) and 18 December 2023 in Leominster (90 and 29). July 2021 and September 2021 belong to the 23 storms of the sealed look: nothing but the water of two runs is compared, no report of theirs is opened. The marks stay. Until a way passes on all the storms named here, the live forecast shows the town run.

## The Blackstone, second try: READ 1 Jan 2027 20:55Z (run 53190697871, fine hours 1 to 21, until the town run has topped): NOT PASSED
Squares over 15 cm found 95.6 %, false 1.0 %; over 30 cm 94.1 % and 0.6 %; road points over 30 cm 100 % and 0 %, the same four closed roads. The roads are right, the wide water beside them ends about one step (3 to 6 cm) low: the fine river tops a little after the town run's. 98 % are asked, so it fails.
Third rule (from the hourly check): the run goes on until the fine water itself has topped, to the first hour in which fewer than 2 % of its squares over 15 cm have risen by 1 cm or more. The trial now compares tenths of a centimetre and not the steps of the page (3 and 6 cm). Marks unchanged. The rectangle of the Blackstone has been read twice and only guides now; judged on two nobody has read: the second and the third of the same basin by how much water tops late (3,563 and 1,673 squares), and on the lower Assabet on 28 December. All three must pass.

## 3 m against 2 m, Worcester, August 2021: READ 1 Jan 2027 20:57Z (run 53158894337, 174 min against 74)
Order of the roads 0.92, wet points found 92 %, false 8 %: meets "3 m IS ENOUGH" (0.90, 80 %, 20 %) in this cell, one of four. 2 m finds 24 of the 35 places with water, as 3 m does (3 won, 1 lost against the town run), and closes 230 roads (3 m 233).

## Ponds that only 3 m makes (found by the hourly check, looked up on the ground 20:58Z, before any run)
In blocks of 60 m the mean depth differs by over 10 cm in 112 of 10,000; in 95 of them 3 m holds more, up to 1.3 m. Looked up on the ground: in 92 of the 95 the water has to rise at least 10 cm higher to leave on 3 m squares than on 2 m (1.0 m in the middle; the I-290 ramps at Route 122A 1.28, Wade Street 1.63). In the whole square the hollows hold 755,000 m3 on 3 m ground and 562,000 on 2 m. Cause: the mean over 3 m shuts ways out that are one square of 2 m wide, such as a dug brook bed, a cut, or a gap between roofs.
Mend (site/passages.py): where water would stand on 3 m and not on 2 m, its way out is followed on the 2 m ground, and every 3 m square on it is lowered to the level at which water leaves through it there, never deeper; a roof on the way is opened. On the ground of Worcester 4 % of the squares or fewer are touched, mostly by 1 to 24 cm, and the blocks with over 10 cm more hollow than on 2 m fall from 136 to 0. (This is not the "lowest ground in brook beds" of 15:34Z, which lowered everything.)
Marks, written before the runs: in Worcester, August 2021, the blocks over 10 cm against 2 m fall from 112 to 50 or fewer, road points found 92 % or more and false 8 % or less, and ordinary rain closes no more than 95 roads. Judged on Leominster, where nobody has read 2 m: September 2023 and the 10-year storm must meet "3 m IS ENOUGH", and there the mended 3 m may have no more blocks over 10 cm against 2 m than the old 3 m has. If it holds, every fine run from now on has it, and the stored maps of the ladders are made again with it.
Until then the ramps of I-290 at Route 122A and Wade Street are doubtful on every 3 m picture, the one sent at 15:20Z among them.

## Leominster, September 2023, with the 500-year map: READ 1 Jan 2027 21:58Z
The check had a trap (found by the hourly check): the "one stored map" was whichever stood last in the ladder, so with the 500-year map in it every ladder would have been measured against a far wetter map (122 false closings in Worcester in place of 11). It is now always the 10-year map, and a test holds it there.
Road points found / false at 15 cm, at 30 cm, share of what the town run misses, false closings (7 for the one map): ladder by the town run 0.88 / 0.13, 0.87 / 0.21, 0.81, 9; by 24 hours of rain 0.72 / 0.13, 0.77 / 0.27, 0.55, 8; by 3 hours 0.99 / 0.36, 0.97 / 0.54, 0.99, 42; the town run alone 0.39 / 0.12, 0.50 / 0.21, 0, 4. Of 86 closed roads the ladder by the town run finds 78, the town run 57.
NOT PASSED: the ladder by the town run misses two marks by a hair (20.7 % false where 20 are allowed, 9 closings against 7), the others by more. Three storms read, none passed; the ladder by the town run is the steadiest in all three. No further ways are added. All maps here have the false ponds of 3 m; if the mend passes, the maps and the storms are made again with it, and the ladder by the town run alone goes on, by the same marks, on storms named before.

## The narrow ways out, first piece: Worcester in ordinary rain, READ 21:58Z
88 closed roads (95 allowed, 95 before, town run 85): this mark is met. The others wait.

## The narrow ways out, all first pieces: READ 1 Jan 2027 22:56Z (everywhere_ways, 3 m; the hourly check found the same)
Worcester, August 2021, against 2 m: places (60 m blocks) where 3 m stands more than 10 cm higher: 95 before, 11 now (50 allowed) MET; road points with 15 cm found .92 to .93, false .08 to .02. Worcester, ordinary rain: 88 closed roads (95 allowed) MET. Leominster, September 2023: 70 closed, 7 of 7 places with water closed; its 2 m runs are still out, so 3 M IS ENOUGH waits for them.
Reported places with water among as many roads as the town run closes: Worcester 23 of 35 (town run 22), Leominster 7 of 7 (5): won 4, lost 1, 18.8 %: CAN'T TELL. The fine squares are not shown to find more real floods.
Beside it, closed roads that nobody reported: Worcester 197 against 185, Leominster 50 against 34.

## The ground beside the roads (22:56Z)
Files made with the ways out kept open were being read against the old ground. Now one function gives the ground to both (everywhere.ground), the mended ground lies in results/everywhere_roads_ways, every file says which ground it has, and the check stops where they differ.
Marks: wet points within 4 cm at 99.5 % or more: .9985, .9990, .9983, .9967 MET (old ground: .884, .866, .942, .931). Closed roads within 5 % or 5 roads: 248 against 244 and 36 against 31 met; 106 against 98 and 92 against 84 NOT MET. Cause looked up: 15 of the 16 extra roads in those two have 29 cm in the run and read 30 or 31, because the small files keep depths in steps of 3 cm. From now on the small files keep whole centimetres too (top_cm) and the check uses them; files from before stay usable, with up to 9 % too many closed roads in every stored map read from them, the same for each map.

## Heavy hours, third rule (go on until the fine water has topped): Blackstone places 2 and 3, READ 22:56Z
Place 2: squares with 15 cm .999 found, .0004 false; 11 of 11 closed roads. Place 3: .997 and .002; 3 of 3. Both PASS. The hardest case (Assabet, 28 December) is still running. Its first-rule run (only the heavy hours) has road points .57 found, .34 false: FAIL, and is kept as ..._heavy_only.json. The second rule's Assabet run was stopped: that rule is out already.

## The ladders on the last two storms: READ 1 Jan 2027 23:52Z (run 53190795889, old maps with the false ponds; the hourly check has the same numbers)
Worcester, July 2021: the town-run ladder meets all marks, the first storm where it does: .94/.13 at 15 cm, .95/.13 at 30 cm, .80 of what the town run misses, 368 of 393 closed roads with 33 false ones (the one 10-year map 381 with 38, the town run alone 309). The 3 h ladder passes there too. Leominster, December 2023: none passes; town-run ladder .75/.22, .67/.19, .64, 21 of 24 closed roads with 6 false (4 allowed), town run alone .31/.30 and .23/.36.
By the rule (every named storm) no way passes, and the live forecast stays on the town run.

## A middle storm in the ladder, written 1 Jan 2027 23:52Z and settled 2 Jan 2027 00:53Z, before any such run (lead and three objections from the hourly check)
Between 25 mm and the 10-year storm the ladder reads a straight line, and hollows fill early and then rise slowly, so it reads too little water in middling storms. Every storm read so far is seen, so whatever they show about it proves nothing. (A rehearsal by the hourly check with real storms as the middle map: Worcester better in both storms, Leominster August 2021 worse on false water, .09 to .27, Leominster September 2023 unchanged, since it lies above the 10-year map.)
**Which storm.** The steps of the ladder go by the town run's water and not by rain, and 78 mm probably lies near the top: in the squares the town run holds 1.35 cm on average in ordinary rain, 6.21 in July 2021 (73 mm) and 8.24 in the 10-year storm (Worcester), .48, 4.14 (December 2023, 90 mm) and 5.55 in Leominster. So first the town run alone, which is cheap, for three storms in the shape of design10 (mid50, mid65, mid78: 50, 65 and 78 mm in 24 hours, mean of the two areas). The ONE that gets fine maps is the one whose mean town depth, as a share of the way from ordinary25 to design10 and averaged over the two areas, lies nearest one half.
(Made exact 2 Jan 01:58Z, no fine map made: the numbers above are the town run's water over the fine ground, top20, which is what the ladder's steps go by. The first program measured over the lowest ground of each 20 m square, which is another thing: 4.85 cm for Worcester in ordinary rain instead of 1.30. Both are printed now; fine_cm on the mended ground decides.)
**When.** The fine maps only after the 2 m runs of Leominster have judged the mended ground, and not if they fail it. Ladder by the town run alone: ordinary25, the middle storm, design10, design500, all on the mended ground.
**Marks,** as for the ladders above: found .80 or more and false .20 or less at 15 and at 30 cm, .60 of the points that the town run misses, false closings no more than the one 10-year map's. With fewer than 50 points over 30 cm in the fine run, the marks at 30 cm are printed and not judged.
**Storms that no ladder has read:** ev20240109 (69 and 66 mm) and ev20240306 (47 and 48 mm, the lower stretch), each in Worcester and in Leominster, and sep2018 in Leominster (85 mm; a sealed storm: water against water only, its flood reports stay shut). Beside each stands the nearest map as it is, and where that alone meets the marks the storm shows nothing about reading between maps and doesn't count. All that count have to pass, at least three of the five, among them one in each area.
**What a pass opens.** The ladder for the live forecast only between ordinary25 and design10, by the town run's water. Above design10 the forecast keeps the town run until the step to design500 has a test of its own. This replaces the sentence of 19:51Z that a way must pass on all storms named there: September 2023 in Leominster is among them, lies above design10, and no middle map can change it. The old named storms are made again on the mended ground and reported beside it.
If one that counts fails, the ladder is closed for the live forecast and is not tried in another shape.

## Leominster, the 10-year storm, mended 3 m against 2 m: READ 2 Jan 2027 01:55Z (run 53199008675, 217 min against 71; the hourly check found the same)
Order of the roads .888 (0.90 asked), road points with 15 cm found .81, false .05: "3 m IS ENOUGH" NOT MET in this cell, and the rule asks for all four. The old 3 m ground: .861, .81, .07. Blocks of 60 m off by more than 10 cm: 244 on the old ground, 143 on the mended one, so the mend itself holds. Closed roads 31 at 2 m, 28 at 3 m, 26 the same; the town run 20, 15 the same.
Where it comes from: most of the missed points have 15 to 17 cm at 2 m and about 13 at 3 m. I looked for a better way to read 3 m water at the road (letting it stand 1 to 8 cm deeper in a gutter below the square's mean): order .89 at best, no help. No number is moved to 14 cm either: that would be a reading made to fit.
What follows. The mark stays failed: 3 m is NOT shown to be as good as 2 m, and nobody is told so. What 2 m costs: 2.3 times as long in Worcester, 3.1 in Leominster, so about 23 to 31 hours for a storm of 24 hours in all 77 towns in place of 10. Mo asked for 3 m; he hears both and chooses. The narrow ways out stay open in every 3 m run, since the mended ground is nearer to 2 m in every number, in both areas.
For the middle storm (written before September 2023 at 2 m is read): the sentence "not if they fail it" stands. With this cell failed, the fine maps of the middle storm are NOT made on 3 m; the town runs that choose the storm are finished and kept, and the ladder waits for a choice between 3 m and 2 m.

## Heavy hours, third rule, the Assabet on 28 December: READ 2 Jan 2027 01:55Z (run 53199008684)
Squares .998 and 1.000 found, road points over 15 cm .995, 7 of 7 closed roads; road points over 30 cm .972 of 107 where .98 was asked, three points short: NOT MET. All three places had to pass, so the third rule is out for storms like this one, and it saves nothing there (hours 4 to 54 of 54, 7,334 s against 7,662). No fourth rule. Long wet storms run all their hours. In short summer storms on the page (August 2021, where it passed in two places nobody had read) it may be used.

## The time for the page's three storms (2 Jan 2027, 02:00Z)
The 10 hours told to Mo are for a storm of 24 hours. His page's storms last 31, 55 and 54: in all hours some 800 machine hours, about 57 hours on 14 machines. The cut to heavy hours is out for the two long ones. Told to him the same day, before any answer.

## Leominster, September 2023, mended 3 m against 2 m: READ 2 Jan 2027 02:53Z (run 53199008675; the hourly check has the same numbers)
Order of the roads .93, road points with 15 cm found .84, false .06: MET in this cell. Closed roads 69 at 2 m, 70 at 3 m. Of the four cells: Leominster in this storm met, Leominster in the 10-year storm missed (.888), Worcester in August 2021 met, Worcester in the 10-year storm still running. The rule asks for all, so "3 m IS ENOUGH" stays NOT MET, whatever the last one says.
Reported places with water among as many roads as the town run closes: 2 m 24 of 35 in Worcester (old ground, but 2 m has no ground to mend) and 6 of 7 in Leominster, 3 m 23 and 7: 30 each of 42. So no gain is seen from 2 m in real floods; 42 places are too few to call them equal.
If 2 m is chosen all the same: the piece of Leominster took 294 minutes for 36 km2 and 55 hours, and a machine may run 358. The long storms then need rectangles of half the size (rects, side) before any hours are promised.

## Which middle storm (2 Jan 2027, 02:55Z, no fine map made)
Share of the way from ordinary rain to the 10-year storm by the town run's water over the fine ground (fine_cm; design10 for now from top20 of the mended 3 m files, 7.89 and 5.34 cm): Worcester mid50 .12, mid65 .22, mid78 .37; Leominster .05, .12, .25. The mean of mid78 is .31, the nearest to one half, but far from it. A fourth candidate, mid95, is added now, before any fine map, and the two design10 runs are measured with the same program; the rule stays (the one nearest one half by the mean of both areas).

## Worcester, the 10-year storm, mended 3 m against 2 m: READ 2 Jan 2027 03:55Z (run 53199008675, 267 min against 63; the hourly check found the same)
Order of the roads .96, road points found .91, false .03: MET. So three of the four cells are met and Leominster in the 10-year storm is missed (.888): "3 m IS ENOUGH" stays NOT MET. 2 m costs 2.3 to 4.2 times as long.
Where the two differ most (from the hourly check, on the page's version, whose city brooks run in open trenches): 601 road points have 30 cm in one and under 10 cm in the other, 97 % of them within 75 m of water 2 m deep or more: the I-290 ramps and Southbridge Street against McKeon Road across the river, and the Mill Brook line at Foster, Front, Franklin and Grafton Streets. Its guess, a bed one square wide that carries less on 2 m squares, I looked up at Foster Street: the bed is as wide on both (12 m, 748 and 702 m2 within 1 m of its lowest ground), and the water stands about 0.6 m higher at 2 m. So not the cause there, and the cause is open. Neither counts as the truth along these trenches. Version C carries those brooks in tunnels; if 2 m is ever offered as the better map, the two are compared on C's water first.

## The middle storm is mid95 (2 Jan 2027, 03:55Z, no fine map made)
Share of the way by fine_cm, all from one program: Worcester 1.313 in ordinary rain, 5.318 for mid95, 7.918 for the 10-year storm: .61; Leominster .491, 2.953, 5.355: .51; mean .56. mid78 .31. By the written rule it is mid95.

## What the test may open (written 2 Jan 2027, 03:58Z, before any fine map of it; found by the hourly check)
By rain and runoff all five judging storms probably lie at or below mid95, so a pass would say nothing about the stretch from there to the 10-year storm. So:
1. The town run alone measures the share of each: ev20240109, ev20240306 (both areas), sep2018 (Leominster, sealed: water only), and three more that no ladder has read: ev20080906 (both), ev20110908 and ev20110827 (Leominster). For Worcester also mid110, a designed storm of 110 mm.
2. Every storm among these with a share between 0 and 1 judges; the marks are the ones written before.
3. An area's upper stretch is open only if a storm there, at least .15 above mid95 and .15 below the 10-year storm, counts and passes. mid110 has the shape of the maps themselves: a pass on it alone opens nothing and is reported as weak; a miss closes.
4. Without such a storm a pass opens the ladder in that area only up to mid95; above that the forecast stays on the town run.
5. The fine maps themselves still wait for the choice of 3 m or 2 m.

## A scaled real storm for the upper stretch (written 2 Jan 2027, 04:59Z, before any fine map of it; proposed by the hourly check)
Shares read so far (town run alone): Worcester ev20240306 .29, ev20240109 .34; Leominster sep2018 .51, ev20080906 .59. The upper stretch asks for .756 to .85 in Worcester and .656 to .85 in Leominster; six town runs are still out, and a real storm among them that lands there goes first.
Where none does: the rain of ev20080906 (39 hours, a storm that no ladder has read) made larger or smaller by one number, what runs off worked out again from it on soil as dry as that storm found it (prep/scaled_storm.py; made again at 100 % the eight soil groups give 34, 1, 3, 34, 61, 3, 19, 50 mm against 35, 2, 4, 35, 56, 4, 23, 47 in its own file). Candidates, by the town run alone: 80, 87 and 94 % for Worcester, 106 and 110 % for Leominster; the one nearest the middle of the window (.80, .75) is taken, one for each area, and only if it lies inside. The test is water against water, so the storm need not have happened; its shape in time and place is not that of the maps. It is called scaled wherever it is told. Same marks; a pass opens the upper stretch of that area, a miss closes the ladder there above mid95. Where no candidate lies inside, the ladder opens only up to mid95.
If sep2018 in Leominster is met by the nearest map as it is (its share is that of mid95), it does not count, as written before.

## The judging storms, and three lines settled before any fine map of them (2 Jan 2027, 05:55Z; all from the hourly check, looked up here)
Shares by the town run alone. Worcester (mid95 .61): ev20240306 .29, ev20240109 .34, ev20080906 at 80 % .50, at 87 % .66, mid110 .81, at 94 % .81, as it was .90. Leominster (mid95 .51): ev20240109 .15, ev20240306 .18, sep2018 .51, ev20080906 .59, at 106 % .77, ev20110908 .83, ev20080906 at 110 % .86, ev20110827 1.21.
So the upper stretch is judged in Leominster by a real storm, ev20110908, and in Worcester, where no real one lands in the window, by ev20080906 at 94 %. ev20110827 lies above the 10-year map and stays unread for the step to design500.
1. **A storm that a map meets alone.** The check named the nearest map by 24 hours of rain, while the ladder goes by the town run's water; in Leominster the two name different maps for three of six storms. Now every stored map is read as it is beside the ladder, and a storm doesn't count if ANY of them meets all marks.
2. **What a pass in the upper stretch rests on.** Close under the 10-year map the found and false marks are met, or nearly, by that map untouched (Worcester, September 2021: 1.00 found, .15 and .09 false), and only the false closings tell reading from not reading (there 57 against 11; July 2021 106 against 38). So a pass there is told as: no more false closings than the one map moved. The ladder, the 10-year map moved and the 10-year map as it is are shown side by side.
3. **A simpler rival in Worcester's upper stretch.** The one 10-year map, moved by the town run's water, meets every mark on both storms seen there (July 2021 .90/.08, .95/.11, .67; September 2021 .88/.03, .93/.02, .64), though in Leominster it fails. It is named now as the second candidate for Worcester's upper stretch on ev20080906 at 94 %: the same marks, and false closings at most 10 % of the roads that the fine run closes, since it can't be measured against itself. If both pass, the simpler one is used there.
The check also prints how much of the wet ground the ladder reads by rain because two maps are alike there: nothing in the two storms tried (.0001 and 0). Over .05 in a judging storm is told beside the result.

## Before the District is computed: the chain tried on a small piece (2 Jan 2027, 05:58Z)
fine_go.txt waited for Mo's yes, since it makes his map. What starts now is a trial of its machinery only: two of sixty parts of ordinary rain on version C's water, about two machine hours. Nothing of it goes on a page, and no storm is started. Two things mended first: storms over 36 hours run in all their hours (no early stop held on the slow rivers), and the joining stops if one rectangle of a whole storm is missing, where before it would have left a hole that nobody sees.
The trial is good when both parts end, the joined blocks hold what the parts hold, and the time per km2 and hour is no more than the 4 s that the plan counts with.
First fault found by the trial: the corner along the Merrimack (010700061206, 12 km2) has a town run of its own in site/corner and was missing from the list's run, so every storm would have stopped there. Mended; such a file exists for the page's three storms and ordinary rain, not for August 2021.
