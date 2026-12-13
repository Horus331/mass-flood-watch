# Backlog

Items the autopilot and the thread can pick up. Claim one in CLAIMS.md before starting.

## Watch every run
- **Archive health:** read docs/proto/live/archive_health.json. Flag it in the hand-off when `yesterday_complete` is false, when
  `error` is set, or when `made` is more than 30 h old (the job did not run). Plan and checks: docs/proto/live/ARCHIVE_HEALTH.md.

## Model
- Frozen-ground backtest: done 12 Dec, not adopted (docs/proto/coldseason/RESULT.md). Frozen arm stays opt-in; needs 3 frozen storms
  with radar rain (2015 onward) and gauges to be judged.
- River inflow at the box edge: done 13 Dec, not adopted (docs/proto/inflow/RESULT.md).
- Model gaps, order set 13 Dec (Mo: "you decide what's priority"), all District 3, each with a held-out test written first:
  1. Culverts sized to the surveyed barrel (LF_BREACH_SIZED): docs/proto/culverts/PREREG_SIZED.md, runs cv1_* queued 13 Dec. Thread.
  2. Calibration across several storms (Mo asked 13 Dec why only Sept 2023): leave-one-storm-out or k-fold over the development storms,
     with a final test set kept untouched. RESULT_XV2 already shows the sep2023 fit leans on misplaced culverts. Pre-register first.
  3. Starting ground wetness from NASA SMAP L4 (docs/proto/obs/smap, fetched, unused) in place of fixed AMC II.
  4. Storm pipes with outfall return and clogging, Fitchburg first (NETWORK_*.md); fix the SWMM mass balance under a new amendment first.
- Curbs at 1 m (Mo 13 Dec: "a small curb can hold water and block a road"), in the District 3 1 m boxes (L1, L2, W1, M1):
  (a) check whether the 1 m and 0.5 m lidar show the curb step: road cross-sections where MassDOT Road Inventory `Curb` >= 1
  (DATA_IDEAS item 29, not pulled yet) vs `Curb` = 0; (b) if not, raise road-edge cells by the curb height from Road Inventory and town
  planimetric layers, with a pre-registered box test; curbs keep water on the road, so test with and without the inlet sink.
  (c) First fix the fine-grid start-up water: finegrid/DIAG05.md shows 30 of 34 extra 0.5 m closures are water present before the rain
  or in cut channel/notch cells, the same kind of fault as the 13 Dec forecast fix.
  GPU: 1 m boxes already run on one A100 (19-60 min solver time); 0.5 m takes 4-8 h (RESULT_P1). No extra GitHub accounts for compute.
- Culvert drainage-area ratio: DONE as a report 13 Dec (docs/proto/live/RESULT_CULVERT_AREA.md, both checks pass). 129 of 502 live
  culverts are on side streams. Next: Q_culvert = Q_reach x A / TOT in proto/live_feeds.py, after the 14-15 Dec storm test. Claimed by the MFW thread.
- RDI recompute with split v2 on Turing.
- Weakness #2, crossings (thread plan 12 Dec): Leominster sep2023 lost 26 of 33 missed sites to crossing washouts. The stream-power damage
  layer (docs/proto/damage/DAMAGE.md) catches 11 of 35 vs 8 but is not adopted. Two blockers, both read-only research first:
  (a) a second storm with crossing-damage labels (FEMA Public Assistance category C sites with places, MassDOT or town DPW records;
  Vermont Jul 2023 is out of District 3 but has FEMA sites); (b) a slope cap for big rivers (NHDPlus HR reach slope, or the structure
  span) chosen and written down before that storm is scored. Unclaimed.
- Local rain onset for the start state (autopilot 13 Dec): in a 45,000-segment District box a 1 mm District-mean onset can come hours
  after rain starts locally. Test an onset from the segment's own HRRR cell (or within 5 km) against the District mean on the Sept 2023
  District hindcast. Unclaimed.
