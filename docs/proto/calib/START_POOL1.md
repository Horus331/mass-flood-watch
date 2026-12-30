# START_POOL1: is the Framingham start-up water made by the start state? (written 14:50Z 30 Dec, before any run)

Shadow only, open storms only, mends the source, not the reading. Belongs with the 15 Dec dry-control item. No 3 % gain is claimed.

The 20 roads: [REDACTED-PAN] 45501 45502 46341 46350 46356 52428 52497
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
