# VOL1 step 2: arms A (control) and C (smaller first soak-in) on the 58 open storms

`proto/vol/vol1_step2.py` -> VOL1_STEP2.json / .png. Rules: PREREG_VOL1.md step 2 and Amendments 1-4 (Amendment 4 fixed the computation
before it ran, 22 Dec 10:48Z). Both arms: start water on lake cells as in the baseline (SETTINGS_PARITY1); the 14 storms before Oct 2020
on the dynamical.org copy of MRMS GaugeCorr (MRMS_SRC1; their rain matches the earlier IEM runs to within 0.04 %).

## Pick: none. VOL1 says the loss chain alone is not the fix.

| | A control | C (Ia 0.05, no 2 mm/h) |
|---|---|---|
| 3 % site rate, pooled (219 sites, 58 storms) | 11.3 % (24.8) | 11.9 % (26.0) |
| C - A, bootstrap over storms (95 %) | | +0.55 points [-2.36, +3.41] |
| roads flagged (p >= 0.5), all storms | 126 | 287 |
| box rain at which a box turns wet (logistic, box mean) | 70.7 mm | 38.2 mm (aim 50 mm or less: met) |
| small-stream gauge guard (under 100 km2, observed rise >= 0.10 m; 7 pairs): mean abs error / bias | 0.39 m / -0.01 m | 0.42 m / +0.10 m |

- C's rate is above A's, but inside the noise, and the gauge guard fails (C's mean abs error is higher and its bias is above +0.05 m),
  so the rule as written picks nothing.
- What fails the guard: one gauge. Cochituate Brook below Lake Cochituate (ev20180302, 45 km2) rose 0.15 m; A put 1.46 m, C 1.93 m. That
  is a lake outlet, where the start water on lake cells (the artifact fixed live by DEM_CREST3, still on in research runs) floods both
  arms. At the other six small-stream pairs C moved toward the observed rise or stayed level (Nashoba Brook 0.56 observed: A 0.09, C 0.25;
  Stillwater, ev20231021, 0.38: A 0.16, C 0.32). This is reported, not used to change the pick: the rule stands as written.
- Amendment 2 (descriptive): C flagged 161 more roads than A and caught 1.2 more report sites: 0.75 extra hits per 100 extra flagged
  roads. The extra water mostly lands away from the reported floods, so the fault is where the water goes more than how much. As
  pre-registered, HAND v2 (and routing) moves ahead of CAL1.
- All gauges (51 pairs): mean abs rise error A 0.32 m, C 0.28 m.
- Step 3 (held-out test) does not run: nothing was picked. CAL1 keeps the control's loss chain (CAL1 Amendment 1).
- Written before this result (Amendment 4): even a pick would have been expected to sit near the 26.8 % baseline on held-out storms.

MRMS_SRC1 check 2 passes: for all 14 storms before Oct 2020, arm A's rain (cell sum) agrees with the earlier IEM run within 0.04 %.
