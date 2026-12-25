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
