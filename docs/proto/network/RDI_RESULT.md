# Responder-delay index: draft result (2 Dec 2026; access step switched 3 Dec 2026)

**3 Dec 2026 (Mo's yes, TAB_BOARD Round 3 R1):** closed segments are now split at their flooded stretch (`SEGSPLIT_PREREG.md` +
amendment 1; `proto/split_net.py`); the dry end pieces keep their junctions. Numbers below are recomputed with it. Whole-segment values
(2 Dec): RDI fire / hospital / police 0.07 / 0.05 / 0.11 (Sept 2023), 0.29 / 0.22 / 0.51 (Sept 2021); no route 6,363–6,992 and 27,904–28,494.

Definition fixed before any number: `RDI_DEFINITION.md` (70c338c661). Code `proto/rdi.py`; numbers `rdi_d3_sep2023_t2.json`,
`rdi_d3_sep2021_t2.json`; figure `fig/rdi_extra_minutes.png` (300 dpi). Reporting only.

## Index (this work's proposal)
RDI_s = population-weighted mean extra travel minutes for service s, capped at 3 × the service limit (no route = the cap), divided by
the limit. 0 = no delay anywhere; 1 = on average one full limit added per resident. Built on Ganin et al. (2017) (delay as network
performance loss) and the published limits (hospital 30 min, Carr et al. 2009; fire 8 min, NFPA 1710 2020; police 4 min, Chung et al. 2024).

## Numbers at the storm peak (whole District 3, 1.21 million residents)

> **12 Dec 2026:** these figures use the 3 Dec split (v1, computed off Turing). Segment split v2 is live since 12 Dec, and the cut-off
> counts it gives on Turing are lower (Sept 2023: 2,645; Sept 2021: 10,068; `SPLIT_ACCESS_DIFF.md`). The RDI rows here are not yet
> recomputed with v2.

| | Sept 2023 (calibration, 8.0 h, 70 closed) | Sept 2021 (held-out, 14.5 h, 252 closed) |
|---|---|---|
| **RDI fire / hospital / police** | **0.06 / 0.04 / 0.11** | **0.24 / 0.17 / 0.47** |
| Residents with any delay (> 0.5 min): fire / hospital / police | 13 % / 20 % / 14 % | 53 % / 83 % / 59 % |
| Extra minutes among the delayed, median (90th pct): fire | 1.6 (8.4) | 1.9 (6.4) |
| hospital | 3.0 (7.1) | 4.3 (10.0) |
| police | 1.8 (7.2) | 1.9 (6.3) |
| Pushed over the limit: fire / hospital / police | 37,005 / 22,888 / 27,478 | 200,688 / 52,223 / 103,037 |
| No route at all (within 90 min) | 3,725 – 3,910 | 11,730 |

Checks: "pushed over the limit" equals the cascade's residents losing timely access per service at the same frame, both storms (the
cascade's headline peaks are each series' own maximum, which can fall on another frame).

## Reading
- Most residents who are delayed lose a few minutes; the index is driven by the smaller group pushed past the limit or cut off.
- Police (4 min) is the most sensitive service, hospital the least, because the limit is short relative to typical detours.
- The held-out storm scores four to five times the calibration storm on every service.

## Caveats
- No congestion on detours, so delays are a lower bound; facilities are assumed staffed and responding from their station.
- About 21,700 residents (box edges) have no facility within 90 min on the dry network and are left out.
- One moment per storm (the frame with the most closed segments); a time-integrated version (person-minutes of delay) is a possible next step.
