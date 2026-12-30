# START_POOL1: is the Framingham start-up water made by the start state? (written 14:50Z 30 Dec, before any run)

Shadow only, open storms only, mends the source, not the reading. Belongs with the 15 Dec dry-control item. No 3 % gain is claimed.

The 20 roads (list restored 16:51Z 30 Dec, after arm 1 ran, from data older than the run: the closures at P >= 0.5 shared by
spin1_v1 ev20150531 and ev20180302 in segpd.json; the first save had a redaction tag in place of 13 ids). One id per line:

- 297
- 300
- 302
- 13823
- 15393
- 15405
- 16329
- 20776
- 27813
- 28034
- 30342
- 33711
- 45459
- 45501
- 45502
- 46341
- 46350
- 46356
- 52428
- 52497

(close in both ev20150531 and ev20180302 in the OPEN_SPIN1 reading, 28 Dec PREREG Op note 73).

Arm 1 (queued): ev20150531's box (192000,892000,212000,912000), 20 m, the storm's own t0, 24 h, zero rain (LF_RAIN_SCALE=0, LF_ALLOW_DRY=1),
open_base_v1's settings otherwise, current main code (run_storm.slurm; the open runs used pin 7c1aee21, so physics may differ in detail),
closure read on raw depth (PROTO_RES_CONSISTENT=0), seg.json at P >= 0.5.
Arm 2 (needs a start-file option in w9, not built yet): the same, starting from the water at the END of arm 1.

Marks, fixed now:
1. Arm 1 closes at least 15 of the 20 roads (P >= 0.5 on raw depth). If not, the start-state cause is wrong: stop.
2. Arm 2 closes no road that was not already standing at its start.
3. Then ev20150531 on arm 2's start: the 20 roads under 30 cm unless rain-driven; median depth change on the other listed roads under 1 cm.
Any 3 % change is reported, not claimed.

## Arm 1 result (16:51Z 30 Dec; docs/proto/turing/start_pool1_arm1)

- MARK 1 PASSES: with zero rain, all 20 of the 20 roads close at P >= 0.5 (15 needed); 61 roads close in the box in all. The 61 cover 23 of
  23 closures of spin1 ev20150531 and 20 of 25 of ev20180302. So the start state is the cause of this start-up water.
- It is short: closed roads per 5-min frame start at 25, are 2 at hour 4.0 and 0 from then to hour 24.
- Limits: arm 1 ran LF_BASEFLOW_WATER=1 (lakes and reservoirs start with channel water, as the open runs and the public forecast before
  21 Dec did); the live District run and the public forecast have used 0 since 21 Dec (DEM_CREST3). One box only: the 61 are not carried
  over to the District.
- Next: arm 1b, the same zero-rain box with LF_BASEFLOW_WATER=0 (today's live setting), queued. Marks fixed now: 15 or more of the 20 close
  -> the pulse is still in today's settings; 5 or fewer -> the 21 Dec change already removed it here; between -> partial, report counts.
- Arm 2 moves low in the queue (a 12 h lead-in outlasts the 4 h pulse three times over in this box). If it is run, a mark comes first:
  start and peak flow at the box's gauges for both starts are printed, and peak flow must not fall by more than 5 % (the end-of-arm-1 start
  has drained channels, so mark 3 could otherwise pass only because rivers start empty).
