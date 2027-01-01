# Which storm floods streets: several live feeds against 24 hour rain

Written Jan 1, 2027, before any daily count of calls was read by this work. Seen before: the total number of calls by type in each table, and four busy days named by a search helper (2021-07-09, 2021-08-19, 2022-01-17, 2025-05-15). No model output is opened or used.

**Flood record.** Worcester's own list of calls to the city (open data, 2015 to now). A call counts when its type is "Flooding Condition on Street", "Catch Basin Not Taking Water" or "Manhole Full of Water/Water Coming out of Manhole". Days are Worcester local days.

**Days used.** Days whose largest 24 hours of rain ending on that day, at Worcester airport, is 10 mm or more. Every day that belongs to a sealed, frozen or locked storm, or to Dec 24 to 31, 2026, is taken out first, by `role()` in place.py, and its count is never printed. The two building storms (Aug 2021, Sept 2023) are kept out too.

**Question.** A flood day has 2 calls or more, a quiet day has none. Days with one call are left out (a single call is often a pipe or a drain). Score = share of the pairs (a flood day, a quiet day) that a list puts in the right order. 50 is chance.

**Lists.** (0) 24 hour rain alone, the bar. (1) most rain in 15 minutes. (2) most in 1 hour. (3) most in 3 hours. (4) ground water: depth in the nearest well with a long record, day before, against its normal for that month. (5) river flow the day before (Quinsigamond River). (6) pond level behind Hodges Village Dam the day before. (7) the formula: logistic regression on log 24 h, log 1 h, log 15 min, ground water, river flow, pond and freezing (day's mean temperature under 0 C), fitted with one year left out at a time, each year scored by a fit that never saw it. (8) the same formula with rain only. (9) the formula without 24 h rain.

**Pass mark, for the formula (7).** All three: at least 3 points above list (0); the lower end of the 95 % range of the gain, drawing whole months again 10,000 times, is above 0; and the gain is above 0 in both halves (2015 to 2020, 2021 to 2026). If it fails any one, it does not pass and nothing goes into the model. The single lists are told beside it, with no claim.

**Limits known before.** One city, calls and not measured water, and the time is the time of the call. A pass says the feeds help to tell the storm, in Worcester. It says nothing about which street.

**Added before the first run, after seeing only the download log.** The airport's minute rain has gaps (most in late 2025). On a day where the minutes add up to under half of the hourly rain, the 15 minute value counts as missing and is filled from the hourly peak with the usual ratio.

**Correction, Jan 1, 2027.** The pass does not hold when storms are cut whole instead of at midnight: 24 h rain 72, 3 h 70, formula 68 (RAIN3_RULES.md, rain3/).
