# Open storms from the event database: how they are used (pre-registration, 13 Dec 2026)

Written before any model run on these storms. Changes get a new dated section and apply only to later evaluations.

**Set.** `proto/events_import.py make` → `docs/proto/obs/catalog_open.json`: 73 storms from `docs/proto/events` (tier A or B+, open for
testing, MRMS radar era 2014–2026; 20 Stage IV storms before 2014 are left out because the model's rain reader is MRMS). 12 tier A, 61 B+;
38 cold season. 306 placed road labels inside the storms' boxes (`proto/data/labels_<id>_events.csv`): 70 official (NWS, NOAA Storm
Events, news or town record, curated), 236 crowd (SeeClickFix 311 or a MassDOT crash on a wet road, not hand-checked).
Guards in the script: never a frozen final-test storm (list and sha256 checked, rule re-derived), never within 3 days of a locked storm,
never a storm already in a catalogue.

**Window.** 12 h before the first report (whole hour) to 6 h after the last; 24 h at least, 48 h at most. Fixed now; not tuned.

## 1. Baseline runs (`open_base_v1`)

One run per storm at the deployed settings (`proto/turing/plans/open_base_v1.json`, the inflow_v1 `common` block: CN ×0.88, AMC II,
soak-in 2 mm/h, the live switches), on Turing CPU through `run_inlets` at one pinned commit, collected to `docs/proto/events_open/base_v1`. A change confirmed here runs its arm at that same pin (or reruns the base at the new pin). First one storm as a
smoke test, then the rest. Reported as they come: per storm and pooled, official and crowd labels apart (hits at P ≥ 0.5, sites, and
flagged segments in the box). Nothing is tuned on these numbers.

## 2. Confirmation set for model changes

Culverts sized to real pipes (`PREREG_SIZED.md`), curbs, infiltration and pipes are decided on the held-out 23 as pre-registered. Each
change that passes there is also run on these 73 storms, and it is adopted only if, here too:
- official labels: hits gained − hits lost ≥ 0 (pooled over the 73);
- flagged segments (P ≥ 0.5) in the boxes rise by no more than 10 % pooled;
- crowd labels are reported beside, not used to decide.
A change that passes the 23 but fails here is reported as such and not adopted; it is not retuned on these storms.

## 3. Calibration (later)

A second leave-one-storm-out calibration (LOSO2) over these 73 plus the 25 non-locked storms gets its own pre-registration after LOSO1
(`docs/proto/recal/PREREG_LOSO1.md`) reports. Until then nothing is fitted on this set.

## 4. Never

The 38 frozen final-test storms (`docs/proto/events/FROZEN_FINAL.json`) and the 5 locked storms are not run, scored or read for any of this.

## Amendment 1 (13 Dec 2026, before any open-set score)

The smoke run (`open1_ev20140707_base`) found no rain: the MRMS hourly archive the model reads (IEM) starts in October 2014, not at the
start of 2014. The 4 storms before October 2014 (ev20140707, ev20140727, ev20140728, ev20140801; plan indices 0–3) are left out for the
same reason as the 20 Stage IV storms. No score was seen. The smoke test moves to `open1_ev20150531_base` (index 4); the rest run as
indices 5–72. The plan file is unchanged; the 4 show as `missing` in the collected manifest. 69 storms remain.

## Amendment 2 (18 Dec 2026, before any score of the 7 storms named here)

Seven runs of job 2782517 (tasks 20, 25, 35, 40, 50, 62, 70: ev20200607, ev20210731, ev20230920, ev20240111, ev20241219, ev20260224,
ev20260809) stopped with "no rain data at all". Cause: the window rule of `proto/events_import.py` (`t0` = first report − 12 h, 24–48 h)
put the window after the rain. In all seven the reports came 0–2 days after their linked gauge rain event (`rain_event` in storms.csv)
ended; a check of MRMS for ev20230920 found 0.0 mm in every hour of its window. No score of these seven exists.

Rule, fixed now and applied only to storms whose run finds no rain: the window becomes the 48 h block, on whole UTC hours, with the
largest District 3 mean radar rain (the same MRMS hourly archive the model reads) that starts no earlier than 00:00 local on the linked
rain event's first day and ends no later than the storm's last report; `t0` moves 12 h earlier for spin-up and the length stays 48 h.
If that block holds less than 10 mm District-maximum rain, the storm is dropped and listed as dropped, not rerun. Labels, boxes, the
model and the decision rules in sections 1–2 do not change. The seven are rerun under new task names and reported apart as "window
re-set by Amendment 2".

## Amendment 3 (21 Dec 2026, before any score of the reruns)

The window rule (t0 = first report - 12 h) also opened after most of the rain in runs that did find some rain. Check: 19 of the 62
finished base runs got less than half the District 3 median station total of their linked rain event in their box
(flood_meta rain_total_max_mm < 0.5 x storms.csv rain_total_p50_in x 25.4): ev20151112, ev20151215, ev20161027, ev20170905, ev20180123,
ev20180814, ev20201201, ev20210527, ev20230125, ev20230314, ev20230706, ev20240124, ev20250216, ev20250428, ev20250510, ev20250517,
ev20251023, ev20260303, ev20260806. Some cold-season ones may be low because rain fell as snow; the rerun shows which.

Rule: the Amendment 2 window rule, unchanged, applied to these 19 (proto/events_open_a2.py --set a3; ids <id>w3; tasks open3_<id>w3_base;
plan proto/turing/plans/open_a3_v1.json). A block under 10 mm District-maximum rain drops the storm. Labels, boxes, model and decision
rules do not change. Reported apart as "window re-set by Amendment 3", beside the first runs, not in place of them in any earlier result.
The open-storm 3 % rates so far (and any earlier open-storm comparison: GA3 G5, DRAIN1 open arms) used these windows; that is noted
wherever those results are cited from now on.

## Amendment 4 (21 Dec 2026, before the Amendment 3 plan is built and before any score)

The window code drops a storm when fewer than 48 hours lie between the earliest start and the last report. Amendment 3 did not state
that rule, and it dropped 6 of the 19 (ev20151215, ev20161027, ev20180123, ev20210527, ev20230314, ev20260806), some with real rain.
Rule for the Amendment 3 set only: when fewer than 48 h are available, the block is the whole available span; t0 = span start - 12 h;
the run length is 12 h + the span. The 10 mm District-maximum rule still applies; a storm with no radar hour stays dropped. These runs
are reported apart as "short block". Cold-season storms (e.g. ev20230314) may still get little water because the precipitation fell
as snow under LF_PHASE; that is reported, not changed.

Input check on every rerun (written now): after the run, the MISS1 Amendment 1 rain check is applied again (box rain_total_max_mm vs
0.5 x storms.csv rain_total_p50_in x 25.4). A rerun that still fails is listed as "rain still short"; it stays in MISS1 view (c) but its
misses are counted apart, so a second window fault cannot hide inside view (c).
