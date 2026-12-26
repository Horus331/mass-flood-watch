# Rain piece: rules written 15:32Z, 25 Dec 2026, before any gauge was read
Rain: AORC, 1 km, hourly, as stored for the open and tuning storms up to 2025.
Gauges: volunteer daily gauges (CoCoRaHS, station ids starting US1MA) in the public GHCN-Daily set, inside the rain grid. The radar product is corrected with automatic and airport gauges, so those are left out. I have not found a statement that the volunteer gauges were never used, so "independent" here means "not known to be used".
A volunteer reads about 7 AM local time (11 or 12Z) for the 24 h before. So the model rain is summed over 12Z to 12Z ending on the gauge's date. Readings marked bad by the quality flag, and multi-day totals, are left out.
Storm total = the sum of the gauge days that lie fully inside the storm file (hours before and after are taken from the 60-day weather file). Counted when the gauge or the grid gives 20 mm or more, and the gauge has every day.
Marks from the design: all storms together, model total within 10 % of the gauges' total; the typical (middle) error of one gauge-storm 20 % or less. Also written down: the worst storm, and the same for storms of 50 mm or more.
No tuning: the rain is used as it comes. If it fails, the next step is mending it with gauges, with a third of them held back.

## Result, 15:33Z: passed
153 volunteer gauges, 31 storms, 1,386 gauge-storms. Grid total 1.02 of the gauges; typical error of one gauge-storm 12.5 % (marks: within 10 %, and 20 %). At 50 mm or more: 0.98 and 9.3 %. Nine in ten within 40 %.
Aug 2021 0.98, Sep 2023 1.04. Worst storms: 5 Aug 2022 (4 gauges) 0.46, 29 Sep 2015 1.54 (22 gauges). Small storms are where it goes wrong.
This is storm totals only. The hourly peak, which is what floods a street, is not checked by a daily gauge.

## How uneven is rain inside an hour? Rule written 16:07Z, before any minute data was seen
The pipes step takes the rate inside an hour as an exponential spread around the hour's mean p: the part above a rate C is p x exp(-C / p).
Check: one-minute rain at five airports in and around the district (Worcester, Bedford, Norwood, Westfield, Boston), 2006 to 2013, which is before every storm used here. Minutes are put into 5-minute steps, about the time a street needs to drain to its inlet. Clock hours with 10 mm or more, all 12 steps present.
For C = 25, 50 and 88 mm/h: water above C, summed over all those hours, formula over measured. Passed if inside 0.67 to 1.5 for C = 25 and 50 (88 is shown, it will be rare). If it fails, one number b is fitted, exp(-b C / p), on Worcester, Norwood and Boston and read on the other two.
Result, 16:35Z: passed as it is, no number fitted. 325 hours at five airports. Water above 25 mm/h: formula 0.86 of the measured; above 50: 0.80; above 88: 1.04. In hours of 10 to 20 mm it is too low above 50 (0.62) and 88 (0.42), so a few short bursts are missed.

## Storm files that miss their own storm: rule written 26 Dec 07:43Z
The hours of each storm come from the old project. In the file of 14 Mar 2025 there is no rain at all; 35 mm fell in the 24 hours after it. Rule, on rain alone: where more rain fell in the 24 hours after a file than in the file itself, those 24 hours belong to the storm and are added to its file. That is so for three open storms: 31 May 2015 (31 mm in, 37 after), 25 Jun 2024 (6 and 9), 14 Mar 2025 (0 and 35). Found while rebuilding files, before the second road test was scored; I then looked up the report times of these storms: the two of 14 Mar 2025 came 61 and 64 hours after the first hour of a file of 49.
The old model was run on the old hours. So the road test is also shown without these three storms (7 spots).
The whole open run that had started 06:58Z was stopped, unscored, with 2 of 41 parts done: 12 of its storm files are now better (these three, and nine with rain and snow from HRRR).
