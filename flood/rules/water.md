# Water engine: checks (25 Dec 2026)
Marks from the design: water in = water out within 1 %; made-up cases with known answers (flood/tests/test_water.py). Small-stream gauges and 2010 flood marks: not run yet.
1. Made-up cases: still lake, steady rain on slopes of 0.2 to 15 % (depth within 10 % of Manning's formula), a 2 m road bank, a dip with and without a drain, no rain. All pass. Water lost: under one part in a billion.
2. Same grid as LISFLOOD-FP 8.2 (3 x 3 km of Leominster, 40 mm in one hour, flat 10 m squares): wet over 10 cm in both 8,150 squares, ours only 380, LISFLOOD only 175; middle difference 1 cm.
3. Does the 2 m shape inside 10 m squares help? 1.2 x 1.2 km, LISFLOOD-FP at 2 m is the reference (15 minutes on 4 cores). Water over 15 cm: ours finds 87 % with 13 % false, overlap 0.77. LISFLOOD on plain 10 m squares, read on the same 2 m ground, finds 92 % with 75 % false, overlap 0.25.
Limits: check 3 is one place and one rain, with no soil loss and no drains; the reference is another model, not a measurement. On smooth slopes water arrives earlier than in reality, because a square's water gathers at its low side. On slopes over about 10 % with smooth ground, speed is capped (flow no faster than waves).
Our engine is about 5 times slower than LISFLOOD-FP on the same grid (96 s against 20 s).
