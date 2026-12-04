# MassDOT District 3 recurring flood sites: label set and readout rules (frozen 3 Dec 2026, before this readout)

**Source:** Joe Frawley, PE (MassDOT District 3 Operations), reply of 29 Oct 2026 to Prof. Albano: the places his maintenance staff know as
frequent heavy-rain closures, with coordinates. No dates and no dataset. **Reporting only; nothing tuned; nothing live changes.**

## Sites
| id | Site (as given) | Point | Status |
|---|---|---|---|
| A1 | Worcester, Route 20 at Grafton St (low point near the overpass; drainage project under construction) | 42.23545, −71.74868 | scored |
| A2 | Shrewsbury, Route 20 near Walnut St (several culverts) | 42.27753, −71.67570 | scored |
| A3 | Framingham, Route 9 at Route 126 (believed fixed by detention basins) | 42.29828, −71.40877 | scored, flagged "reported fixed" |
| A4 | Several Route 2 locations closed in Sept 2023 | no locations given | listed, not scored |

Segments: District 3 road-graph segments (`docs/graph_segments.json`) within **30 m** of the point (score_v2 strict distance).

## Runs and storms
The nine whole-District 3 radar runs with today's live settings (`docs/proto/turing/dm_<storm>_ref/seg.json`, 20 m, T2 terrain), so every
site is inside the model domain on every storm:
- **held-out:** aug2023, aug2023b, aug2026, jul2021, jul2023, sep2021, sep2022 (reported as the result);
- **development:** aug2021, sep2023 (reported separately, never pooled).

## Readout per site and storm
- max P over the matched segments; **caught** = P ≥ 0.5 (deployed rule);
- **top 3 %**: whether a matched segment ranks within the top 3 % of the run's in-box segments by P (ties broken by segment id; segments
  with P < 0.001 never count as ranked);
- per site, the number of held-out storms with "caught" and with "top 3 %". No pass/fail: the sites have no dates, so a storm without a
  hit is not a miss (the closure may not have happened in that storm).

## Disclosure
On 31 Oct 2026 the deployed model's values at A1–A3 were looked at by hand on 12 catalogue box storms (Worcester Rte 20 @ Grafton:
max 0.31 P; the Rte 20 segment 26 m east flagged Aug and Sept 2021; Shrewsbury max 0.10; Framingham 0.01). The District-wide runs used
here were not looked at for these sites.
