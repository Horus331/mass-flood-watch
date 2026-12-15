# Green-Ampt soak-in (GA1): evaluation (proto/runoff/ga_eval.py)

Verdict: **not adopted**

- Parity (deployed settings rerun at the GA pin, hits at 3 % / flags vs inflow_v1): {'sep2023': (31.0, 31.0, 69, 69), 'jul2021': (1.0, 1.0, 7, 7), 'sep2018': (1.0, 1.0, 1, 1)} -> True
- G1 held-out 23 site hits at 3 %: Green-Ampt 29 vs deployed 23 of 98 (need +1): True
- G2 held-out storms losing a site: {'sep2018': 1.0, 'sep2019': 1.0} (gaining: {'aug2020b': 1.0, 'jul2021': 2.0, 'jul2021b': 1.0, 'jul2023': 2.0, 'jun2020': 2.0}): False
- G3 rule-flagged segments 891 vs 244 (cap 1.05x), rule lift 8.07 vs 10.08: False
- G4 gauge storm-mean |rise error| 0.285 vs 0.368 m on 22 storms (allow +0.05): True
- Development storms (report only): {'sep2023': {'dep': 31.0, 'ga': 32.0}, 'aug2021': {'dep': 6.0, 'ga': 6.8}}
