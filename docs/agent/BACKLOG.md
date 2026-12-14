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
     with a final test set kept untouched. RESULT_XV2 already shows the sep2023 fit leans on misplaced culverts. Pre-registered:
     docs/proto/recal/PREREG_LOSO1.md (13 Dec, 25 storms); runs loso1b_* queued behind cv1b_runs on Turing. Thread.
  3. Starting ground wetness from NASA SMAP L4 (docs/proto/obs/smap, fetched, unused) in place of fixed AMC II. Autopilot 13 Dec 19:44Z
     (read-only, held-out 23): the wetter-ground run's extra sites do not follow measured wetness (AUC 0.50; sep2022, the driest storm,
     still gained a site), so SMAP stays data only for now. If tried, it is a LOSO2 arm after LOSO1 reports, with CN refit per fold.
     Autopilot 14 Dec 03:45Z (read-only): the wetter-ground run's held-out gains (+7 sites) come mostly from flagging 51 % more segments
     (hits per flagged segment about the same); the gained sites are shallow, small-area near-misses, none at a culvert or sag. No
     wetness signal: SMAP stays data only, reopen only if LOSO1 shows a CN bias that tracks storm wetness. The site table is dropped.
  4. Storm pipes with outfall return and clogging, Fitchburg first (NETWORK_*.md); fix the SWMM mass balance under a new amendment first.
- Curbs at 1 m (Mo 13 Dec: "a small curb can hold water and block a road"), in the District 3 1 m boxes (L1, L2, W1, M1):
  (a) check whether the 1 m and 0.5 m lidar show the curb step: road cross-sections where MassDOT Road Inventory `Curb` >= 1
  (pulled: docs/proto/curbs/road_inventory_d3.json.gz; done 13 Dec, RESULT_LIDAR.md: the lidar shows no separate curb step, and ~70 % of
  road edges already hold a rise of 0.10 m or more) vs `Curb` = 0; (b) if not, raise road-edge cells by the curb height from Road Inventory and town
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
  Vermont Jul 2023 is out of District 3 but has FEMA sites). Autopilot 13 Dec 22:44Z: the stored NOAA Storm Events and LSR files hold only
  two District 3 crossing-damage storms (Sept 2023 Leominster, already scored; Sept 2021 West Boylston, street unknown), so NOAA cannot
  supply (a); it waits on records already requested or on new storms. A same-storm spatial hold-out (MEMA sites outside the Leominster
  box) was proposed 13 Dec 17:44Z; it is not the second storm adoption needs. (b) a slope cap for big rivers (NHDPlus HR reach slope, or the structure
  span) chosen and written down before that storm is scored. Plan for (b) from the autopilot (14 Dec 01:44Z, in AUTOPILOT_LOG.md):
  S_eff = min(S_dem, max(S_reach, 0.0005)) with the NHDPlus v2 reach slope where the crossing snaps within 100 m; write it as
  docs/proto/damage/PREREG_SLOPECAP.md before computing; verdict only on the next labelled District 3 storm. Unclaimed.
- Local rain onset for the start state (autopilot 13 Dec): in a 45,000-segment District box a 1 mm District-mean onset can come hours
  after rain starts locally. Test an onset from the segment's own HRRR cell (or within 5 km) against the District mean on the Sept 2023
  District hindcast. Unclaimed.
- Recorded 14 Dec from autopilot hand-offs (all unclaimed; they wait behind culverts, soak-in, calibration and Turing):
  - Headline window: the live count "likely closed in the next 48 h" can include a closure that starts after the window (East Park
    Terrace, 00Z 14 Dec). Count only closures inside the window or name the end time. Text only; after the Dec 14-15 scoring.
  - Worcester sags with no reports (East Park Terrace and others closed in 3+ storms): read-only 311 evidence within 400 m and a
    "repeat suspect" list, fixed rules first; candidates for the pipe-network test set, not a model change. Worcester's pipe data
    request is Mo's to send.
    Extended 14 Dec (autopilot 21:45Z): **filling without draining.** In the 18Z Dec 14 forecast (m0), Ash Street Clinton (2 segments),
    East Park Terrace Worcester, an unnamed Oxford road and Shrewsbury Street Worcester are still rising at the last frame, hours
    after the rain ends; 5 of the run's 9 "possible" closures are these. Likely closed depressions with no outlet (DEM sink, or a
    missed culvert or pipe). Plan, checks fixed before running (read-only): (a) in m0 of 12Z and 18Z, list P >= 0.5 segments whose
    depth rose over the last 6 h while District rain was under 0.2 mm/h; (b) for each, sink depth and whether a NAACC culvert, a
    public pipe (data/drainage) or an NHD flowline lies within 100 m; (c) on the 23 held-out storms, count fillers in the top 3 % and
    their hit rate against the other top-3 % segments. Propose a Turing outlet test (closed-depression drain rate) only if fillers
    are >= 10 % of the top 3 % and hit at no more than half the rate of the rest. Scored on the 3 % rate (26.8 % with written
    records; 23.5 % published), red-line rate and roads flagged; under 5 points is noise unless fewer roads are flagged.
  - Rail-embankment cascade (Hamilton St, Leominster, Sept 2023): share of missed sites with a rail culvert upstream within 1 km on
    the same flow path, against hits and matched random roads; record a candidate flag only, tested on a second storm.
  - Culvert inspection list: after the sized-culvert runs, clog the top 30 culverts one at a time (50 %, 100 %) on Sept 2023 and rank
    by extra road closed; shown only if the ranking holds on a second storm (Spearman >= 0.5). Turing, behind LOSO1.
  - Repeat-site baseline: on the held-out 23 storms, score the MassDOT repeat-flood sites as a ranking (30 m) beside the model's top
    3 % and chance; if they match or beat the model, report the model's new sites separately. Read-only.
  - Forward crossing-damage label ledger from the MassDOT events log (13 Dec 22:44Z plan). Actions only.

