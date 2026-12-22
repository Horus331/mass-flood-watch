# MRMS_FALLBACK1: a second source for the live radar rain (written 22 Dec 2026 22:48Z, before the check runs; operations only)

Why: the 21:47Z live-feeds run on 22 Dec lost rain, nowcast and flash: AWS answered 404 NoSuchBucket for s3://noaa-mrms-pds (last good
20:51Z, good again 22:16Z; the same happened on 21 Dec). proto/live_feeds.py had one MRMS source. An outage on 24 Dec would blind the live
rain layer and the sentinel's radar rule while the storm is on.

Change (proto/live_feeds.py mrms_recent): AWS first, exactly as before. Only if the AWS listing fails or finds no file does it list NCEP's
realtime MRMS directory (mrms.ncep.noaa.gov/2D/<product>/, the same GRIB2 files and names, about one day kept). Each feed's entry in
docs/site/data/live/status.json now carries source: {product: aws | ncep}. Nothing else changes; model inputs and scoring do not read
these feeds.

## Checks (decided now)

- (a) proto/mrms_fallback_check.py on Actions: for each of the 9 MRMS products the feeds read, the newest file time present on both AWS
  and NCEP gives the same District grid (same shape, same no-data cells, max abs diff < 0.1); and the rain, nowcast and flash feeds run
  with AWS forced off (MRMS_FORCE_FALLBACK=1) all succeed with every product served by NCEP. If (a) fails, the fallback is taken out.
- (b) status.json shows the source on the next live run.
- (c) After 25 Dec, the archived 24-25 Dec hourly QPE used for scoring has no missing hour; the count of hours that needed another source
  is logged. A bucket outage blocks access, not the data, so AWS normally has the hours once it is back; if not, the dynamical.org copy
  (MRMS_SRC1) and Iowa State's archive are tried, in that order.
- (d) With AWS up, a normal run's rain.json differs from before only in timestamps (the code path is the same).

## Check (a): passes (22 Dec 23:04Z; Actions run 51192381742, mrms_fallback_check.json)

All 9 products: the newest file time on both sources gives the same grid over all of CONUS (the District was dry, so the comparison was
widened): max abs diff 0.0, no no-data mismatch, same shape; CONUS maxima in the compared files 60 mm (RadarOnly 1 h), 217 mm (RadarOnly
3 h), 150 mm/h (PrecipRate), 31 m3/s/km2 (CREST unit flow). With AWS forced off, the rain, nowcast and flash feeds all ran, every product
served by NCEP. NCEP keeps the FLASH products under 2D/FLASH/ (found by the second run; fixed before the third). Two earlier runs:
the first compared the dry District only and missed FLASH; the second found the FLASH folder. (b) and (d) are read on the next live runs.
