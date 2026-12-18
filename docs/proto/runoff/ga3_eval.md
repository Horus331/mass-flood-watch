# Green-Ampt soak-in GA3: checks 1-4 on the held-out 23 (proto/runoff/ga2_eval.py, GA_STEP=ga3)

Verdict: **checks 1-4 pass: shadow run on the live forecast, then the open-storm confirmation G5**

- Cut-off set on the development storms only: p_close >= [0.997] (deployed 0.5).
- Check 1, 3 % rate (ranking unchanged): published labels 29/98 = 29.6% (deployed 23/98); published + written 42/123 = 34.1% (deployed 33/123).
- Check 2, rule-flagged 234 vs deployed 244 (cap 256), rule lift 15.15 vs 10.08: True
- Check 3, red-line hits 7 of 98 (need 6; deployed 6); with written records 11 of 123 (deployed 10); roads flagged 0.17% vs 0.19%: True
- Check 4, held-out storms losing more than one site at 3 %: none (all losses: {'sep2018': 1.0, 'sep2019': 1.0}): True
- Changes under 5 points are reported as possible noise.
