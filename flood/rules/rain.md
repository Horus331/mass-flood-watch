# Rain piece: rules written 15:32Z, 25 Dec 2026, before any gauge was read
Rain: AORC, 1 km, hourly, as stored for the open and tuning storms up to 2025.
Gauges: volunteer daily gauges (CoCoRaHS, station ids starting US1MA) in the public GHCN-Daily set, inside the rain grid. The radar product is corrected with automatic and airport gauges, so those are left out. I have not found a statement that the volunteer gauges were never used, so "independent" here means "not known to be used".
A volunteer reads about 7 AM local time (11 or 12Z) for the 24 h before. So the model rain is summed over 12Z to 12Z ending on the gauge's date. Readings marked bad by the quality flag, and multi-day totals, are left out.
Storm total = the sum of the gauge days that lie fully inside the storm file (hours before and after are taken from the 60-day weather file). Counted when the gauge or the grid gives 20 mm or more, and the gauge has every day.
Marks from the design: all storms together, model total within 10 % of the gauges' total; the typical (middle) error of one gauge-storm 20 % or less. Also written down: the worst storm, and the same for storms of 50 mm or more.
No tuning: the rain is used as it comes. If it fails, the next step is mending it with gauges, with a third of them held back.
