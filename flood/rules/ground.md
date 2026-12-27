# Ground-loss piece: rules written before any loss method was run (25 Dec 2026, 12:50Z)
Data. Rain: AORC 1 km hourly, averaged over each gauge's own basin (not a storm box). River: USGS flow at gauges with a held basin outline, open and
tuning storms only. The 23 sealed and 38 locked storms are not opened, neither their reports nor their gauges.
Measured water. Flow above a line that rises from the flow at storm start at 0.000546 m3/s per km2 per hour (Hewlett and Hibbert's slope), until it meets the
river again or the record ends. A storm counts if the basin got 20 mm or more, under 10 % frozen, and the river is back to 30 % of its rise by the end.
Gauges below a big lake or reservoir outlet are left out by name before looking: Cochituate Brook, Nashua at Clinton (Wachusett dam), Quinsigamond.
Methods compared, same basins, same storms:
  A old    curve number x 0.88, then 2 mm/h more (what the old model did)
  B cn     curve number on soil only, paved part apart, one loss
  C ga     Green-Ampt on soil, paved part apart
  D store  soil store that fills with rain and empties by season (carried day to day for years), paved part apart
Free numbers: at most 3 per method, one set for all basins. Fitted leaving one storm out each time.
Pass (from the design): model / measured, median 0.8 to 1.25 over all; 0.67 to 1.5 in each of: Jun-Oct under 40 mm, Jun-Oct 40+, Nov-May under 40, Nov-May 40+;
Aug 2021 and Sep 2023 inside the range of their gauges. Choose the method with the smallest left-out error of log(model+1 mm / measured+1 mm); a tie (within
10 %) goes to the one with fewer free numbers.
Known limit: river water includes water that came through the soil. A model that matches it may put too much on the street. The paved part is what streets see first,
so its size is checked on its own (basins sorted by paved share).

Added before any number was computed: basins over 350 km2 are left out as in the first check (Nashua at East Pepperell holds the Wachusett dam). Storms of 2026 are left out: the rain set ends in 2025.

## Widened at 13:00Z, before any loss method was run
The storm files held only 33 usable storm-gauge pairs, so 12 years of hourly flow (2014 to 2025) is fetched at every gauge draining 350 km2 or less in and around
District 3. Storms are then found by one rule at every gauge: a new storm starts when 6 dry hours (< 0.2 mm/h) end, and it runs until 24 h after the last rain or the river is back
on its line; it counts with 20 mm or more, under 10 % frozen, no snowmelt (last 5 days' mean above -1 C and winter snow store from the simple degree-day store below 5 mm).
Every hour within 3 days of a sealed (23) or locked (38) storm is blanked before anything is computed.
Gauges are split once: a third of the gauges is never used for fitting (every third gauge in order of number). Years are split too: fit on 2014-2021, check on 2022-2025.
Pass marks stay as in the design, read on the checking years and the unfitted gauges.

## Added 14:35Z, after the river flow arrived and before any storm or method was computed
33 gauges arrived with flow; 46 were asked for (the rest had under 5,000 readings). Also left out by name: gauges below flood-control dams (names with DAM; French River at Webster and at North Grosvenordale, below Hodges Village and Buffumville dams).
Basins also need 90 % of their land on the soil and paved maps. The set of settings tried per method is in run_fit.py (at most 3 numbers each).

## First fit, 14:40Z. Best settings sat on the edge of the range tried for methods B, C and D, so the ranges are widened once (same data split, same loss, same marks). The checking years and gauges were printed in the first fit, so they are no longer untouched: this is noted, and the final choice is made on the fitted storms only.

## Result, 14:43Z
Chosen: D, the soil store, room = 1.0 x the soil map's water room (0 to 100 cm), shape 0.03 (almost a plain bucket: it sheds when full), drain 0.1 a day when full. Smallest error on the fitted storms (0.388; curve number 0.399; Green-Ampt 0.485).
Model water over river water, middle storm: fitted 1.05; years 2022-2025 1.07; gauges never fitted 1.00. Groups (warm under 40 mm, warm 40+, cold under 40, cold 40+): later years 1.19, 1.26, 1.00, 1.00; unfitted gauges 1.00, 1.40, 1.00, 0.74. All inside the marks: passed.
11-12 Sep 2023: rivers 0 to 30 mm, mean 10.8; model mean 11.5. 18-24 Aug 2021: rivers 0 to 12.6, mean 1.7; model 1.8. Curve number fails cold 40+ at unfitted gauges (0.66, mark 0.67) and is short in the cold in total (0.4 to 0.6). Green-Ampt fails more.
Weak spots: the middle ratio uses (mm + 1), which is gentle on small storms; in total the model gives 1.0 to 1.3 times the rivers, and 1.3 to 1.8 times in warm storms. Many warm storms put almost nothing in the river (middle 0.05 mm). Three settings sit on the edge of the range tried. Sevenmile River in Sep 2023 is far too low (2.9 against 16.7 mm).
14 gauges, 1,399 storms, 2014 to 2025; 620 used to fit.

## Second fit, 14:56Z: four rivers behind dams taken out
Looking for why warm storms came out too wet: the excess sits in October storms at Ware and Quinapoxet, where 65 to 75 mm of rain moved the river by 1 to 5 mm while neighbours rose 13 to 28. These rivers are held back by people:
01172500 and 01173000 and 01173180 lie below Barre Falls Dam (flood control), and at 01173000 water is taken to Quabbin; 01095375 lies below Worcester's supply reservoirs. The rule was to leave out gauges below dams, and it was applied by name only, so these four slipped through.
They are taken out for that reason. This is known from general knowledge of the rivers, not read in the gauge records here. Same grid, same split, same marks. Because it follows a look at the results, the numbers before and after are both kept.
Result: the choice does not change (same method, same three numbers). 10 rivers, 1,039 storms. Warm storms of 40 mm or more: model total 1.30 times the rivers on fitted storms (was 1.52), 1.18 in later years (was 1.28), 1.25 at gauges never fitted.
Small warm storms stay 1.4 to 1.7 times in total, about 0.3 mm too much a storm. All groups stay inside the marks.
Still open: Sevenmile, Sep 2023 (2.9 against 16.7 mm). The store has no limit on how fast rain can soak in, so a cloudburst on dry soil gives too little. That is the next thing to add to this piece, with its own test.

## Pass marks read again on the 10 rivers that are left, 15:22Z
Same settings, same marks. Middle ratio: fitted 1.13, years 2022-2025 1.15, gauges never fitted 1.00 (mark 0.8 to 1.25): passed. On 14 rivers it was 1.05, 1.07, 1.00.
Groups, middle ratio (mark 0.67 to 1.5), warm under 40 / warm 40+ / cold under 40 / cold 40+: fitted 1.34, 1.13, 0.98, 0.73; later years 1.33, 1.24, 1.11, 0.82; never fitted 1.00, 1.40, 1.00, 0.72. All twelve passed, some near the edge.
Totals: 1.01 fitted, 1.23 later years, 1.01 never fitted.
Sep 2023, seven gauges: river mean 13.6 mm, model 14.2. Aug 2021: 2.3 against 2.2. The mean sits inside the range of the gauges both times. Single gauges do not all: in Sep 2023 one gives 39.0 against 28.3 measured, and Sevenmile 2.9 against 16.7.
The gauges never fitted are now three, so that column is thin.

## Soak-in limit: rules written 15:23Z, before any run
Why: Sevenmile, Sep 2023. Known before writing; it is shown but does not count for or against.
Change: within an hour, rain over a square is uneven, so its rate is taken as an exponential spread around the hour's mean p. Soil takes at most f mm/h. The part that cannot get in, p x exp(-f / p), joins the paved runoff; the rest goes to the store as now.
f = one number x (how fast the soil map says water goes in, mm/h, kept between 0.5 and 200). One new number, tried at 0.05, 0.1, 0.2, 0.5, 1, 2 and none. The other three stay fixed.
Data: the same 10 rivers, same split. Cloudburst = warm storm whose wettest basin hour is 12 mm or more.
Chosen on the fitted storms by the same error. It goes in only if (1) the error over all fitted storms is not worse, (2) the error on cloudbursts in the later years and at never fitted gauges, together and without Sevenmile Sep 2023, is at least 5 % smaller, and (3) every group stays inside its mark. If not, it stays out and the weakness stays written.

## Mistake found 15:23Z: a quarter of the storms were free points. The "passed" above is withdrawn until this is redone
When the river never rose above its line, the storm window closed after 0 hours. River 0, and model 0 too, because no hour was counted. 328 of 1,399 storms got a perfect score that way, for every method. Found while preparing the soak-in test, which has not run.
Fix, written before the new numbers: the window always reaches at least the last hour of rain, for the river and for the model alike. Nothing else changes: same rivers (the 10), same split, same grid of settings, same marks, same way of choosing. The settings are chosen again on the fitted storms.

## Result with the free points gone, 15:26Z: the soil piece does NOT pass
10 rivers, 1,039 storms, settings chosen again on the fitted storms (the same three numbers win; the store still has the smallest error on them after curve number: 0.456 against 0.449 and 0.575).
Middle ratio (mark 0.8 to 1.25): fitted 1.24, years 2022-2025 1.53, gauges never fitted 1.82. The last two fail. Groups outside 0.67 to 1.5 for the store: later years warm under 40 (1.80); never fitted warm under 40 (2.10), warm 40+ (1.91), cold under 40 (1.72).
Curve number: 0.99, 1.08, 1.36: passes the first two and fails at gauges never fitted, and is far too low in cold storms. Green-Ampt: 0.83, 1.01, 1.19 in the middle, with totals of 0.40 to 0.46 of the rivers.
What the free points hid: small storms after which the river does not move, where the paved part still sends water. Totals over all storms stay close (1.04, 1.34, 1.25).

## Second fault, seen in the stream runs
Used square by square, the piece gives more than it did as one number per basin, which is how it was fitted: Gates Brook, Sep 2023, 9.2 mm by squares, 3.7 as one basin, 1.6 measured; 18 Dec 2023, 37 by squares and 9.7 measured.
Reason: the room comes from the water plants can use (AWS), which is SMALL in sand. So sand fills first and floods first, which is backwards. The storm files made from it (data/storms) carry this fault and must be made again. The stream runs were stopped for the same reason.

## Second build: rules written 15:27Z, before any of it is run
1. Square by square. A basin is split into its 20 m squares: connected paved share c = paved x min(1, 0.1 x root of the paved per cent within 250 m), as the storm runs use it, and the rest as soil classes. The basin's runoff is the sum. So what is fitted is what is used.
2. Three ways to say how much a soil can hold, same store, same three numbers (room multiplier, shape, drain), same split:
   R1 aws     water plants can use, 8 classes (as now, wrong order for sand; kept to see the size of the fault)
   R2 group   from the soil group: 25400 / CN - 254 with the woods-and-grass numbers already in run_fit.py (A 593 mm, B 208, C 109, D 76, wet pairs A/D 208, B/D 131, C/D 89). Urban and unknown soil: as C
   R3 depth   a quarter of the depth to the water table or the hard layer, whichever is shallower, up to 2 m; 6 classes. A quarter is an assumption (air space in a drained soil); the multiplier can correct it
   Multipliers 0.5, 1, 2, 4. Shapes 0.03, 0.1, 0.3. Drains 0.1, 0.3, 0.6, 1.2. 48 settings each.
3. Like for like. The rising line takes up to about 0.6 mm from the river in a one-day storm (0.000546 m3/s per km2 per hour, squared off over 24 h), and the model has never paid that. So the model water is passed through one store with the river's own drain-down time (the middle hourly drain-down of its open storms, taken from the river alone) and then cut by the SAME line over the SAME hours: from the hour before the rain to 24 h after it, or to the end of the river's window if later.
   This is a change of measure made after a fail, so both are shown always: "strict" (model runoff as it is, as in the failed test) and "like for like". The choice and the pass are read on like for like; if strict fails, the sentence says so.
4. Marks as before: middle ratio 0.8 to 1.25 in later years and at gauges never fitted; every group 0.67 to 1.5; Aug 2021 and Sep 2023 mean inside the range of the gauges.
5. Choose the smallest error on fitted storms; within 2 % of each other the simpler or more physical one, R3 or R2 before R1.
Added 15:28Z, still before running: in the soil map a depth of 0 mostly means "none found" (sand shows 0). It is read as 2 m, except that a water table of 0 in poorly or very poorly drained soil is a wetland and stays 0 (its room is set to at least 10 mm).
Two tests must hold before the piece can be called passed: a sandy soil sheds less than a clay one under the same storm, and a river that does not move scores badly when the model is wet. The total ratio is shown beside the middle one for every group.
A storm after which the river does not rise counts as a river of 0 mm, with the model's water counted over the same hours.

## Result of the second build, 15:31Z
Way "group" has the smallest error on fitted storms (0.438; aws 0.447; depth 0.455; aws is within 2.1 % and is the wrong way round for sand). Settings: multiplier 1, shape 0.03, drain 0.1. Shape and drain sit on the low edge of the range tried.
Like for like, middle ratio (total ratio in brackets), mark 0.8 to 1.25 for all and 0.67 to 1.5 for groups:
  fitted        all 0.99 (0.91) | warm under 40: 1.02 (1.02) | warm 40+: 0.99 (1.21) | cold under 40: 0.80 (0.60) | cold 40+: 0.86 (0.81)   410 storms
  later years   all 1.11 (1.05) | 1.19 (1.20) | 1.26 (1.24) | 1.01 (0.85) | 0.92 (1.07)   413 storms
  never fitted  all 1.08 (0.79) | 1.15 (0.76) | 1.11 (1.11) | 1.00 (0.44) | 0.74 (0.80)   349 storms, 3 gauges
  11 Sep 2023: rivers 13.8 mm, model 14.9 (range 0 to 30.5). Aug 2021: 2.3 against 1.8 (0 to 12.7). Sevenmile, Sep 2023: 10.0 against 16.9 (was 2.9).
All marks met like for like. Strict (model water as it leaves the ground, no line taken off): 1.48, 1.82, 2.24 in the middle and 1.44, 1.73, 1.83 in total: fails. The gap between the two is the slow water that the line gives to the river's own flow.
So the claim is limited: the amount that reaches rivers as storm water is right, measured the way river storm water is measured. It is not shown that the amount leaving the ground is right to better than about a factor of two in small storms.
Weak: cold storms under 40 mm at gauges never fitted total 0.44. Gates Brook, Dec 2023: 26.3 against 9.8.
Tests now in tests/test_river.py: a river that does not move scores badly when the model is wet; sand sheds less than half of what clay sheds.

## Correction to "second fault" above
The 9.2 and 37 mm at Gates Brook came from the stream script, which also used the store's default shape and drain, not the chosen ones. So sand's small room was only part of that excess.

## Soak-in limit, rules moved to the second build, 15:47Z, still before any run
Same change and same three conditions as written at the top of "Soak-in limit", with two differences because the piece itself changed: water is measured like for like, and f comes from the soil group: the middle of the textbook lowest soak-in rates (NEH 630: A over 7.6 mm/h, B 3.8 to 7.6, C 1.3 to 3.8, D under 1.3), taken as A 11, B 5.7, C 2.5, D 0.6, wet pairs as B, B/C middle 4, C/D middle 1.5, unknown as C. One number a multiplies all: 1, 2, 4, 8, 16 or none.

Result, 15:47Z: it stays out. Every limit made both all storms and cloudbursts worse (error on held back cloudbursts 0.50 without; 0.70 to 2.04 with). Woods and lawns here take in far more than the textbook lowest rates. With the new soil piece cloudbursts already come out at 1.14 times the rivers in total; Sevenmile, Sep 2023: 10.0 against 16.9.

## Wetlands shed first: rule written 17:28Z, before any run
Why: in Aug 2021 the two wooded streams rose within hours and the model gave almost nothing. In light rain on dry ground, stream water comes from ground that is always wet: wetlands and open water.
Change: squares the soil map calls very poorly drained, and open water, become their own class with a small room, whatever their soil group. One new number, the room: 5, 15, 30, 60 mm. Everything else stays.
Measured like for like, same 10 rivers, same split. It goes in only if (1) the error on the fitted storms gets smaller by 2 % or more, (2) the error in later years and at never fitted gauges together is not larger, (3) every group stays inside its mark.
Aug 2021 at Sevenmile and Stillwater is shown, but it is known already, so it does not count.
Result, 17:28Z: it stays out. Best room 60 mm: error on fitted storms 0.4373 against 0.4383 (0.2 %, the rule asks 2 %), and worse on later years and never fitted gauges (0.479 against 0.458). A room of 30 mm would mend Aug 2021 (2.1 of 2.3, 0.9 of 1.1) but makes everything else worse. So light summer storms on dry woods stay a known miss.

## Slow soil water: rule written 26 Dec 00:10Z, before any run
Why: the first judged rivers (Nashoba Brook, Sevenmile) come close in total water, but peak 2 to 3 times too high and hours too early in the winter storms. The soil piece hands its water over in the hour it is made, on the surface. In woods most of it walks through the soil and takes hours to days.
Change: soil water passes through a store that empties with a time constant K before it reaches the surface; paving does not. K tried: 0 (as now), 3, 6, 12, 24, 48 hours, the same everywhere.
Measured without the moving water, on the same 10 rivers and split as the second build: basin runoff through K, then through one river store with constant R = r x (km2) ^ 0.4 hours, r tried 0.25, 0.5, 1, 2, 4, chosen together with K, for the time in the channels. Compared: highest flow above the rising line, same hours; error = mean |ln((model + 0.02 mm/h) / (river + 0.02 mm/h))|.
It goes in if, with K and r chosen on the fitted storms, (1) the error on later years and never fitted gauges is at least 5 % smaller than the best K = 0, and (2) the best K is not on the edge of the range tried.
Result, 00:13Z: by this rule it stays out. Fitted storms: best K 12 h with r 1, error 0.508, against 0.601 for the best K = 0 (r 2). Held back: 0.838 against 0.835, no gain. The two delays, in the soil and in the channels, stand in for each other here, so this test cannot tell which one is missing. Only the moving water, which has its own channels, can.

## The rivers know how wet the ground is: rule written 26 Dec 07:15Z, before any run
Why: in spring storms the model makes far too little water (1 May 2023: 1 mm where the rivers rose 3 to 15). On the 410 fitted storms the miss follows the flow in the rivers just before the storm (middle of the district's gauges, m3/s per km2): in the lowest third the model's total is a quarter too high, in the highest third a third too low (April 126 mm against 242). Only fitted storms were looked at. The rain of the ten days before says nothing (correlation 0.08), the rivers do (0.36). That flow is known live, every hour.
Two ways, one number each, base flow r against r* = 0.0085 (its middle over the fitted storms):
  A room:  at the storm's first hour the room still empty in every soil is multiplied by (r / r*) ^ -a, never more than the whole room. a = 0.1, 0.2, 0.3, 0.5, 0.7, 1.
  B area:  a share c x r / r* of the soil part is full and sheds all its rain, the rest as now. c = 0.01, 0.02, 0.04, 0.06, 0.1 (at most half the land).
Nothing else changes. Same 10 rivers, split and measure (like for like). The one with the smaller error on the fitted storms is judged, once. It goes in if (1) the fitted error is at least 2 % smaller, (2) the error on later years and never fitted gauges together is at least 5 % smaller, (3) every group stays inside its mark (0.67 to 1.5). After that it must also make the seven river gauges better inside the moving water.
Result: way A, a = 0.5, had the smallest fitted error (0.3835 against 0.4369 now, 12 % smaller, not on the edge); way B, c = 0.02, 0.3841, as good as the same. A was judged, once: later years and never fitted gauges together 0.434 against 0.459, 5.4 % smaller, so (2) holds; but in later years big warm storms come out 1.93 times and big cold ones 1.51 times the rivers, over the mark of 1.5, and the total of all held back storms goes from 0.95 to 1.41. (3) fails: A STAYS OUT. It mends spring and spoils the big storms, because it makes the whole soil smaller, also where the store already knows it is wet.
B adds only a share of the rain, so it cannot double a big storm. It was named beside A before any run and ties with it on the fitted storms, but the rule said one is judged once, and B is chosen now after A failed. So this is a second look at the same held back storms and counts for less: same three conditions, and it is called "in on trial" at most, until the river gauges inside the moving water (big and small storms, ratio of the highest flow too) say the same. If B fails as well, no third way is tried on these storms.
Result of B, c = 0.02: it stays out too. Later years and never fitted together 0.463 against 0.459, no gain; the middle goes from 1.09 to 1.28 and the total from 0.95 to 1.24. Spring alone gets better with both ways (error 0.587 now, 0.536 with A, 0.527 with B), the rest of the year pays for it. No third way is tried on these storms. Spring storms stay a known miss of the first version: about a third too little water.

## Rain or snow: rule written 26 Dec 07:45Z, before any download or run
Why: water is kept as snow where the air at the ground is under 0.5 C. On 25 Jan 2023 that kept 35 mm on the ground while every river rose: warm air higher up made it rain through a shallow cold layer. The weather model HRRR knows the whole column and says for every hour and 3 km square whether it rains or snows (CSNOW, CRAIN, CFRZR, CICEP). The live forecast reads HRRR anyway, so nothing new is needed then. Archive since 2014, free, no key.
Change: in the storm's own hours, the lead and the 24 hours after, the 1-hour forecast of HRRR decides: snow where it says snow and neither rain nor freezing rain; rain where it says rain or freezing rain; where it says nothing (no rain in HRRR) the temperature rule stays. The 60 days before keep the temperature rule. Nothing is fitted.
Checked on the open storms where the old rule kept 5 % of the water or more as snow, or HRRR would: storm water at our river gauges (rising line, storm hours plus 24) against the basin's runoff, like for like. Error = mean |ln((model + 1) / (river + 1))|.
It goes in if the error is not worse; it is the more physical one and the forecast needs no extra data. If it is worse it stays out and the reason is looked for.
Result, 07:55Z: it goes in. 63 cases with snow in 9 storms: error 0.561 with HRRR, 0.583 with the temperature rule, 4 % better; all 124 winter cases 0.456 against 0.468. It mends what it was made for only in part: 25 Jan 2023 gets 1.2 mm in place of 0.4 where the rivers rose 5.4; 23 Jan 2018 gets 0.24 in place of 0 (rivers 0.6). Worse on 2 Mar 2018 (2.6 in place of 3.1, rivers 5.7) and 14 Mar 2023. So wrong snow was a small part of the winter shortage; the ground that is too dry in the model is the larger one.

## A wet share that grows, fitted together with the soil: rule written 26 Dec 19:29Z, before any new data is fetched
Why now: the second road test read by season (same run, no new look): May to October the new model has 33 / 20 / 24 % on the three scores, November to April 16 / 16 / 7 (old model 31 / 18 / 16 and 4 / 7 / 3). Half of the reports are in the cold half. The model is known to make a third too little water there.
What was tried: a share of the land that is full and sheds all its rain, growing with the flow in the rivers before the storm (way B), added on top of a soil that had been fitted without it. Spring got better and everything else too wet, because the soil had already been made small enough to do both jobs. The rule said: no third way on those storms. So this is judged on storms nobody has looked at.
Change: way B, share = c x r / r*, at most half the land, with the soil's own three numbers chosen again together with it: room x 1, 1.5, 2, 3; shape 0.01, 0.03, 0.1; drain 0.03, 0.1, 0.3; c = 0, 0.01, 0.02, 0.04, 0.06. 180 settings, chosen by the smallest error on the same 410 fitted storms.
Judged once on October 2007 to 2013, same rivers, same way of cutting storms, same measure (like for like). Neither the rain nor the rivers of those years have been read for the soil piece. (March 2010 was run for flood heights, not for river flow.)
It goes in if, on the new years, (1) the error is at least 5 % smaller than the present piece, (2) the total of all storms is between 0.8 and 1.25 of the rivers, (3) every group (warm or cold, under or over 40 mm) is inside 0.67 to 1.5 in the middle, and (4) big storms (40 mm and more) are not worse in error than now. After that it must not make the seven river gauges worse inside the moving water (5 %).
If it fails, the spring stays as it is for the second version and Mo is told that the cold half of the year is its weak half.
Fitted, 19:31Z (180 settings, 410 storms): room x 2, shape 0.01, drain 0.03, c = 0.04. Error 0.3611 against 0.4383 now, 18 % smaller. Without a wet share the best refit gives 0.4176, so 13 of the 18 come from the share. Shape and drain sit on the low edge of what was tried, c and room do not. March to May 0.486 against 0.655. This one setting is judged; the script that judges gives back the known numbers of the fitted storms first.
Judged once, 19:49Z, October 2007 to 2013: 605 storms at 10 rivers nobody had read. IT DOES NOT GO IN.
| Storms | n | Error now | Error with the wet share | Middle now | Middle with | Total now | Total with |
|---|---|---|---|---|---|---|---|
| All | 605 | 0.439 | 0.434 | 1.06 | 1.25 | 1.08 | 1.26 |
| May... warm, under 40 mm | 286 | 0.331 | 0.403 | 1.09 | 1.30 | 0.99 | 1.62 |
| Warm, 40 mm and more | 125 | 0.554 | 0.499 | 1.31 | 1.17 | 1.71 | 1.37 |
| Cold, under 40 mm | 132 | 0.478 | 0.434 | 0.95 | 1.29 | 0.47 | 1.24 |
| Cold, 40 mm and more | 62 | 0.619 | 0.447 | 0.61 | 1.00 | 0.69 | 1.02 |
| March to May | 93 | 0.592 | 0.441 | 0.65 | 1.09 | 0.59 | 0.98 |
(1) asked 5 % less error, it is 1.2 %; (2) asked a total of at most 1.25, it is 1.26. (3) and (4) hold. So the piece as a whole stays out, as the rule says.
Also new and not good for the present piece: on these unseen years big warm storms come out 1.71 times too wet in total and big cold ones 0.69.

## The same thing for the cold half only, on trial: rule written 19:47Z
What the table shows was asked beforehand in the same words: cold and warm storms were always read apart (November to May, June to October). In the cold half the wet share did on the fitted storms what it did again on the unseen years: error 0.620 to 0.481 and 0.398 to 0.311 there, 0.478 to 0.434 and 0.619 to 0.447 here, March to May 26 % smaller in both. In the warm half it helped on the fitted storms and hurt on the unseen ones. So for the warm half the answer is no. For the cold half it is a finding that came back, but the split into halves is chosen after seeing this table, and that must be paid for:
It may go in for November to May only, and only if it passes on water nobody has seen: the storm of 24 December 2026 at every river gauge in the district with land we know, and then the one of 28 December. Same measure (storm water by the rising line, like for like). It goes in if the error over these gauges is at least 10 % smaller than with the present piece, and the total is nearer to the rivers'. The two storms count together; after the first one it is "in on trial" or out.
No road report is read for this. Warm half: unchanged, June to October keeps the present piece.
Details of that reading, fixed 26 Dec 19:48Z, before any river value of this storm is fetched: hours 24 Dec 10Z to 26 Dec 18Z for river and model alike (rain of the storm file, no rain after it, 60 days before it); rivers = every gauge of flood/data/usgs_basins.json with 90 % of its land in the soil map, no flood-control dam or big lake above it (the ten of the soil piece and any other that passes), and 90 % of the hours measured; paving, soil classes from the same maps; the drain-down share of a river outside the ten = the middle of the ten. Flow at the start = middle of those gauges at 24 Dec 9Z. Judged on all of them together; the ones the piece never saw are shown apart.
Read once, 26 Dec 19:52Z, storm of 24 December 2026 (69 to 87 mm, flow before it 2.15 times usual): IT STAYS OUT, FOR THE COLD HALF TOO. Only the ten rivers of the soil piece pass the land limits, none new. Error 0.431 with the present piece, 0.520 with the wet share; total 1.37 against 1.56. The storm of 28 December is not needed for this any more, the rule says after the first one "in on trial or out".
So on this winter storm the present piece already gives a third too much, not too little (the Assabet, the Sudbury and Gates Brook most, the Stillwater too little). The winter shortage of 2014 to 2021 is real on average but is not a fault that one number can mend: it goes both ways from storm to storm. This is the fourth way tried for it, and none is tried again without new measurements of how wet the ground was (soil moisture from satellite, or wells).

## NASA's root-zone wetness: a first question, written 27 Dec 00:49Z, before it is fetched
Asked for by the owner of the project (NASA soil moisture; the satellite SMAP is D64 in the catalog and needs an account for the full record). NASA POWER gives free, daily and without a key, the wetness of the top metre of soil (MERRA-2, GWETROOT, half a degree), from 1981 until about two months ago. It is a model fed with satellites and rain gauges, not a measurement at our rivers, and one value covers half the district. So first only this question, no change to the model: does the wetness of the day before tell what the present soil piece gets wrong? Miss of a storm = ln((model + 1) / (river + 1)), as before. Wetness = GWETROOT minus its middle for that month, 2008 to 2025.
It earns a rule and a trial of its own if the rank correlation with the miss is -0.3 or stronger on the 410 fitted storms and -0.2 or stronger on the 605 storms of 2007 to 2013. For comparison the flow in the rivers before the storm is read the same way (it had -0.36 on the fitted storms and still failed later). Whichever way it comes out, the numbers stand here.
Read 00:51Z: IT DOES NOT EARN A TRIAL. Rank correlation of the wetness with the miss: -0.18 on the 410 fitted storms (asked -0.3), -0.15 on the 605 (asked -0.2). In the cold half, where help is needed, it is nought: 0.02 and -0.04. The skin of the soil (GWETTOP) -0.29 and -0.07, the whole column -0.17 and -0.16, the rivers' flow -0.40 and -0.24. So NASA's wetness, at half a degree, does not know what our soil piece misses; the piece already carries 60 days of hourly rain at 1 km. Left out, with these numbers. (prep/nasa_wetness.py)
