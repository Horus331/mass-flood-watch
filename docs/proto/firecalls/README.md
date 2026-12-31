# Fire department water calls, District 3 (Dec 31, 2026)

Question: do public fire department records give real, dated street floods for all 77 towns of MassDOT District 3?

## Sources and terms (read Dec 31, 2026)
- **NFIRS public data release, 2014 to 2025**, yearly GeoPackages, FEMA / U.S. Fire Administration: https://www.fema.gov/about/openfema/data-sets/fema-usfa-nfirs-annual-data .
  OpenFEMA terms (https://www.fema.gov/about/openfema/terms-conditions): the data "will be used solely for statistical research or as a reporting record"; users agree "not to publish or release any facts that may lead to the identification of individuals" and to destroy copies if FEMA asks. **So call-level rows are not in this public repository, and any use in a sold product or a public live map needs a question to FEMA first.**
  This product uses the Federal Emergency Management Agency's OpenFEMA API, but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s).
- **Worcester "Fire Incidents"** (2015 to 2020, 2021 to present), City of Worcester, MA, open data: "The data can be freely distributed as long as the metadata entry is not modified or deleted. Any data derived from the data must acknowledge the City of Worcester, MA". Used only to check the federal file.
- Rain: PRISM daily 4 km (through ACIS) and NCEP Stage IV hourly (through the Iowa Environmental Mesonet).

## Rules, fixed before the hourly rain was read
- Street call: NFIRS type 520, 521, 522, 363 or 812 **and** property use 96x (street, highway, parking area), or an intersection.
- Heavy rain before the call: 10 mm in one hour within 6 h, or 20 mm in 6 h, or 40 mm in 24 h. Some rain: 15 mm in 24 h.
- Believable street flood: street call + heavy rain (types 812 and 363: some rain is enough). Type 522 (water or steam leak) is never better than "possible".
- A call in a building is never counted as a street flood.
- One place: calls within 150 m and 24 h. New place: more than 150 m from every placed site in the flood-event database.
- Calls in the windows of the held-out 23, the 5 locked and the 38 frozen storms are marked, not matched to any model result.

## Files
- `town_totals.csv`: totals per town over the 12 years (no call-level rows).
- `../../../proto/firecalls/`: fetch scripts (run on GitHub Actions; house, apartment and incident numbers are dropped on the runner; rows travel encrypted) and `study/` (offline analysis).

## Results
- 20,000 water- and storm-type rows in District 3, 2014 to 2025; all 77 towns appear and nearly every call has a map point.
- **92 believable street floods** (97 calls) in 30 towns; 40 more are possible. Leominster has 18, 15 of them from the storm of Sept 11, 2023.
- **64 of the 92 are new places** (more than 150 m from every placed site in the database); 46 of those are also on roads the database never named in that town.
- **4 of the 92 fall outside every storm we had** (Dec 13, 2019; Oct 17, 2020; Oct 31, 2021; Jul 20, 2025). Fire records add places, hardly any storms.
- 57 events carry no hold mark; 24 of those are the two storms already used for tuning (Sept 2023, Aug 2021), so 33 are new material, 31 at new places. 17 fall in held-out 23 windows, 14 in locked, 4 in frozen storms.
- 1,991 flooded-building calls in heavy rain. On days with 80 mm or more, building water calls run about 25 times the dry-day rate.
- Traffic lean: 32 % of the fire street floods are on roads with 5,000 or more vehicles a day (95 % range 23 to 42), against 50 % of Weather Service, 56 % of news and 67 % of crash reports, and 18 % of named road length. City-app reports and flooded buildings: 14 %.
- Check against Worcester's own list, 2015 to 2025 without 2022: 2,348 of 2,400 water calls (98 %) are in the federal file at the same time and street; 97 % of them were inside buildings.
- Rain was graded by day for every call. The hourly radar check covers 89 of 480 street calls (the service was slow): of 14 calls graded heavy by day, 12 stayed heavy; 6 of 18 "some" became heavy.

## How far to trust it
- The point is a location near the reported address or street, moved to the nearest point of that road. It is not proof of where the water stood or that the road was closed.
- NFIRS is voluntary, and departments code the same call differently. 47 towns have no believable street flood; that is not evidence of no flooding.
- Fire crews write "building" for almost every water call (in Worcester 97 %), so street floods are under-counted.
- By the rate on dry days, about 7 % of the street calls on heavy-rain days would happen anyway (main breaks, leaks).
- Towns that sent almost nothing in at least one year (under 15 calls of any kind per 1,000 people): Ashburnham, Ashland, Brookfield, Clinton, Grafton, Holliston, Leicester, Medway, Millbury, Millis, North Brookfield, Shirley.
- Towns with fewer than 3 flood calls in heavy rain in 12 years: Boxborough, Brookfield, Clinton, Dunstable, East Brookfield, Holliston, Oakham.

## Proposal, not a decision (no score was looked at)
- **Building:** events with no hold mark. **Testing:** events in the held-out 23 only after that look is done and only by its own rules; locked and frozen storms stay closed.
- The flooded-building calls are a separate signal (water reached homes nearby), not road labels.
