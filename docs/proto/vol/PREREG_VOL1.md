# VOL1: is the model short of water because its loss steps remove too much rain? (written 21 Dec 2026, before any VOL1 run)

Feature freeze holds: VOL1 is the test of the miss cause that MISS1 points to (provisional verdict "model short of water", 23 Dec).

## What is already known (read before writing this)

- VOL1 step 0 (VOL1_STEP0.md, no new runs): in 37 rain-OK dev + open storms the model left almost dry, a median 3 % of the rain is left
  for the solver after the curve number (CN, AMC II, x 0.88, Ia = 0.2 S) and the extra 2 mm/h (LF_INFIL_MMH=2, rain mode); 11 % in the
  8 storms where it made floods.
- B0 (docs/proto/runoff/B0_V2.md, 1 Nov 2026) already tested removing the 2 mm/h alone, on the held-out storms: 3 % site rate 19.4 % ->
  22.4 %, gauges better, about 50 % more flagged roads; not adopted. Its reading: "the double loss is real but is not the main reason
  light storms are missed". So INFIL 0 alone is not retested here, and the held-out storms have already seen it once.
- DCIA (docs/proto/urban/DCIA.md): connected pavement did not fix urban flash misses, but those runs kept 2 mm/h on every cell, and only
  short intense storms were run, where step 0 says the second loss matters least. That "no" is not settled for steady storms.

## Arms (all LF_INFIL_MMH=0 except the control; everything else as deployed)

- A control: cn, AMC II, x 0.88, Ia 0.2 S, INFIL 2 (rain mode).
- B connected pavement: LF_LOSS=cn_dcia (Sutherland DCIA, 2 mm depression storage), INFIL 0.
- C smaller initial abstraction: cn with LF_CN_IA=0.05 (Hawkins et al. 2002: S0.05 = 1.33 S0.2^1.15 in inches, Ia = 0.05 S0.05), INFIL 0.
- D both: cn_dcia with LF_CN_IA=0.05 on the pervious part, INFIL 0.
No change to CN scale or AMC here (CAL1 tunes those later). No soak-in above 0 on pavement is tested again.

## Step 1: five test beds (dev + open, rain-OK, not held-out, not locked)

sep2023, ev20170712, ev20221222, ev20230702, ev20231218 (the last four: 88-102 mm of rain, no road water in the control).
Reported for every arm: rain into the box vs MRMS box total (must agree within 10 %; a failure is an input fault, not a model result);
where the water goes (kept after losses, out through the boundary, left on the surface at the end); share of roads with 0.10 m or more.
An arm passes step 1 only if all hold:
1. Over-wetting guard: flagged roads (p >= 0.5) on the five beds together are no more than 3 x the control's; the red-line count is shown.
2. sep2023 keeps 33 of 86 sites or more at 3 %.
3. At least two of the four dry beds put 0.10 m or more on 1 % of roads or more.

## Step 2: open storms (MISS1 view c: rain-OK open runs + Amendment 3 reruns that pass the rain check)

Arms that pass step 1 run on all of them. Reported: the rain amount at which a box turns wet (logistic fit of box-wet on area rain;
control about 70 mm), aim 50 mm or less; 3 % site rate (pooled, bootstrap over storms); the DEPTH1 small-stream gauges (peaks must move
toward the observed rise, not past it). Pick at most one arm: the highest open-storm 3 % rate, only if it beats the control and
passes the gauge guard. If none does, VOL1 says the loss chain is not the fix, and that is reported.

## Step 3: one test on the 23 held-out storms

The picked arm is judged once by the 3 % site rate on the 23 held-out storms (MEASURE.md: 32 % or more is a real gain; red line beside,
veto only on a clear loss). The picked arm always differs from B0 (it adds DCIA or the smaller Ia), so this is not a repeat of the 1 Nov test.

## Code

sim/colab/w9_lisflood.py: LF_CN_IA (default 0.2, unchanged live; 0.05 opt-in) in cn_S_ia(), used by cn_excess, cn_dcia and the CN block;
selftest: HSG C CN 73, 25 mm in one hour -> 0.4 mm (0.2) vs 1.8 mm (0.05).

## Post-hoc check beds (added 21 Dec ~08:55Z, before any VOL1 result)

MISS1 closed with all 18 Amendment 3 reruns box-dry, including three with ample rain: ev20230706w3 (102 mm box max), ev20250510w3
(121 mm), ev20180814w3 (67 mm). These were seen before this was written, so they are reported beside step 1 as a check
(proto/turing/plans/vol1_check_v1.json, same four arms) and are not used for step 1's pass/fail or the step 2 pick.

## Amendment 1 (21 Dec ~09:55Z, after the step 1 runs landed and before checks 2-3 are scored)

Seen before writing: peak wet area and flagged-road counts per bed (flood_meta, score_v2). Not seen: written-record sep2023 scores,
per-road depths (both on Turing). Fixed now:
1. Check 3 is read from per-road depths (segpd.json, share of the box's segments with 0.10 m or more), as MISS1 defines "box dry".
2. Check 1 stays pooled over the five beds; flagged roads and red-line counts are also shown per bed.
3. Rain closure: the box rain must be the same in every arm (same MRMS input), and the catalogue check of MISS1 Amendment 1 applies
   (box rain_total_max_mm >= 0.5 x District median station total).
4. Step 2 pick among arms that pass step 1: the highest open-storm 3 % site rate; an arm with two changes (D) is picked over a one-change
   arm (B or C) only if it beats it by 2 points or more; otherwise the one-change arm with the higher rate.

## Step 1 result (21 Dec 2026, ~11:55Z): only arm C passes

VOL1_STEP1.md: check 1 passes for B, C, D (flagged roads 2.23x, 1.65x, 2.26x control); check 3 passes for all; check 2 (sep2023 written
records at 3 % >= 33 of 86): control 33, B 32, C 33, D 32. B and D miss by one site; the rule stands as written, so B and D are out.
Step 2 runs arm C and the control A on the open storms of MISS1 view (c) (58 runs: rain-OK first runs, Amendment 2 reruns that pass the
rain check, Amendment 3 reruns that pass it), same commit, plan proto/turing/plans/vol1s2_v1.json.

## Amendment 2 (written before any step 2 run): one descriptive measure for the step 2 report

New site hits per extra flagged road for C vs A on the open storms (sum of extra 3 % site hits / sum of extra flagged roads). On the four
dry beds C added 45 flagged roads and no new 3 % hit, so if the extra water mostly lands away from report sites, the fault is where the
water goes (HAND v2, routing) more than how much; HAND v2 would then move ahead of CAL1. Descriptive only, not a pass/fail.

## Amendment 3 (21 Dec ~13:00Z, before any step 2 result): gauges reported, and the step 2 interval

Disclosure: the step 1 gauge rises (score.json, already collected) were read while writing this. Descriptive only; no rule changes.
- VOL1_GAUGES.md / .png: USGS rise at every gauge in the five beds, arms A-D. Mean absolute rise error: A 0.62 m, B 0.40, C 0.40, D 0.37
  (bias A -0.60, C -0.31). C is worse than A on sep2023 (0.21 vs 0.10 m; Fitchburg 1.33 vs observed 1.00, Leominster 2.84 vs 2.92) and
  better on ev20170712, ev20221222 and ev20231218 (1.07 observed: A 0.47, C 1.01).
- The step 2 report states the bootstrap interval (over storms) of C minus A on the 3 % site rate next to the pick, so a pick inside
  the noise is plain to see. The pick rule itself is unchanged.
- LF_CN_SCALE 0.88 was fitted on one storm (sep2023, two Nashua gauges) with Ia 0.2 and 2 mm/h on (docs/proto/parity/BASELINE.md
  section 1). C keeps x 0.88, so the scale is a third loss tuned to offset the old chain; CAL1 Amendment 1 handles this.


## Note (22 Dec 2026, SETTINGS_PARITY1)
Step 2 (and its re-run vol1s2r_*) runs both arms with channel start water on lake cells (the w9 default, LF_BASEFLOW_WATER=1), the setting of
step 1 and of the 26.8 % baseline, so the A vs C comparison is like for like. Before arm C is judged on the held-out storms against 32 %, the
baseline is restated with the live setting (LF_BASEFLOW_WATER=0) as docs/proto/calib/SETTINGS_PARITY1.md item 3 says, and C is judged with it.

Note (22 Dec 2026, MRMS_SRC1): the 14 step 2 storms before Oct 2020 lost their rain source (IEM mtarchive gone). Their 28 tasks (both
arms) rerun on the dynamical.org copy of the same MRMS GaugeCorr product (docs/proto/obs/MRMS_SRC1.md); every A-C pair reads the same rain.

## Amendment 4 (22 Dec 2026, committed 10:48Z, after the step 2 runs landed and before the step 2 computation)
Seen before writing: the autopilot's rough pooled read of step 2 (box domain, A about 11.3 %, C about 11.9 %, C - A about +0.5 points,
interval about [-2.4, +3.3]); not computed by the thread. Fixed now, for `proto/vol/vol1_step2.py`:
1. Site rate: box domain, 3 % share, written-record score (score_v2_audit1.json where present, else score_v2.json, as MISS1), pooled
   over the 58 storms (sum of site hits / sum of sites). Bootstrap: 10,000 resamples of storms, 95 % percentile interval of C - A.
2. Wet threshold: box "wet" = 1 % of segments or more at 0.10 m (segpd.json, as MISS1); logistic fit of wet on the box mean rain
   (flood_meta rain_total_mean_mm); the threshold is the rain at 50 %. Box max rain is shown beside it.
3. Gauge guard (DEPTH1 small streams = gauges under 100 km2, with an observed rise of 0.10 m or more): passes if C's mean absolute
   rise error is lower than A's and C's mean bias is not above +0.05 m (it moves toward the observed rise, not past it).
4. Pick: C is picked if its pooled rate is above A's and the gauge guard passes; the interval goes right beside the pick.
5. Written now, before step 3: with an open-storm gain of the size seen, the held-out result is expected to sit near the baseline
   (26.8 %); a small held-out move is not read as a win. Step 3 runs only after the step 2 pick is written, with the restated baseline
   (SETTINGS_PARITY1) and the same start-water setting.
6. MRMS_SRC1 check 2 is computed in the same script: the arm-A rain of the 14 storms before Oct 2020 against the earlier IEM run of the
   same storm (precip_total_mm_cellsum within 2 %).
