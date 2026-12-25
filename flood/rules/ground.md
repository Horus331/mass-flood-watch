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
