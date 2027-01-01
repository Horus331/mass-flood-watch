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
