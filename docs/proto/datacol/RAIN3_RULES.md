# Three-hour rain against 24-hour rain, storm by storm

Written Jan 1, 2027, 12:45 UTC, before any rain was joined to any record outside Worcester. Seen before: how many records each source holds, by town and day. This morning's Worcester result is known (3 h 78, 24 h 70, cut by calendar day), and so is the hourly check's claim that it comes from cutting storms at midnight (storm by storm: 3 h 70, 24 h 73). No model output is opened.

**Storms, not days.** A wet hour has 0.25 mm or more. Twelve hours with no wet hour end a storm. A storm counts when its wettest 24 hours bring 10 mm or more. A record belongs to a storm when its local date lies between the storm's first hour and 12 hours after its last; if two storms fit, the one with more rain takes it. Any storm that touches a sealed, frozen or locked window, the two building storms or Dec 24 to 31, 2026 is taken out first, by `shut()` in when_feeds.py, and only the number taken out is printed.

**Part A, Worcester again.** Same calls and same rule as this morning (2 calls or more = flood, none = quiet, one = left out), airport rain, now storm by storm. Then the same with AORC rain, to see whether the rain source matters. Part A corrects or keeps this morning's result: if the 3-hour list's gain is below 3 points or its 95 % range reaches 0, the morning result does not hold.

**Part B, outside Worcester (the test).** Rain: NOAA AORC, hourly, 1 km, mean over the town's cells, 2015 to 2025. Flood storms in a town: an official or news record of flooding in that town (NWS reports, NOAA Storm Events, town and news records, project labels from these), kept only when its text names flooding. City-app reports, water crashes, insurance claims and rain observers are not used as floods here, because they are upkeep requests, skids, cellars or back yards. Quiet storms in a town: no record of any kind in that town for that storm, those four included. Only towns with at least one flood storm.

Score: for each flood storm in a town, the share of that town's quiet storms with less rain, so only storms of the same town are compared; then the mean. 50 is chance. Range: whole months drawn again 10,000 times.

**Enough to judge?** At least 60 flood storms (town and storm), on at least 25 different dates, in at least 20 towns. Below that, the answer is "too few records", whatever the numbers say.

**Pass mark for 3-hour rain.** All three: at least 3 points above 24-hour rain, the low end of the 95 % range above 0, and above 0 in both halves (2015 to 2020, 2021 to 2025). If the high end of the range is below 3, the answer is "no better than 24 hours".

**Told beside, no claim.** Wettest hour; whole-storm rain; the town's wettest cell instead of its mean; May to October and November to April; flash-flood records and others; storms split by 6 and by 24 dry hours; city-app reports that name water, as their own line.

**Limits known before.** A storm with no record may still have flooded. Weather-service reports lean towards short, hard rain, which favours the 3-hour list. Town and date only, never which street.
