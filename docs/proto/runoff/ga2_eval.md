# Green-Ampt soak-in GA2: checks 1-4 (proto/runoff/ga2_eval.py)

Verdict: **not adopted**

- Cut-off set on the development storms only: p_close >= [0.991] (deployed 0.5).
- Check 1, 3 % rate (ranking unchanged): published labels 29/98 = 29.6% (deployed 23/98); published + written 42/123 = 34.1% (deployed 33/123).
- Check 2, rule-flagged 269 vs deployed 244 (cap 256), rule lift 14.73 vs 10.08: False
- Check 3, red-line hits 8 of 98 (need 6; deployed 6); with written records 12 of 123 (deployed 10); roads flagged 0.20% vs 0.19%: True
- Check 4, held-out storms losing more than one site at 3 %: none (all losses: {'sep2018': 1.0, 'sep2019': 1.0}): True
- Changes under 5 points are reported as possible noise.
