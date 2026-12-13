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
