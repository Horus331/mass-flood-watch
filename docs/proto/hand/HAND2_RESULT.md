# HAND2 result (23 Dec 2026 05:06Z): built right (checks (a)-(c) pass), but it does not tell flooded sites from other roads

Build: GitHub Actions run 51251866461 (proto/hand2.py), 20 m over District 3 + 10 km, D8 on the filled ground, streams = NHDPlus HR
flowlines only (channels30, 1.42 M stream cells; water bodies left out). Files: hand2_segments.csv (51,988 segments), HAND2_BUILD.json,
HAND2_CHECKS.json, HAND2.png.

| check (PREREG_HAND2.md) | result |
|---|---|
| (a) District segments with HAND 0 (under 5 cm), 10 % or less | 1.0 % (v1: about half); streams from 0.25 / 1 km2 accumulation: 0.9 % / 0.5 % |
| (b) report sites with HAND 0, at most 29 + 10 = 39 | 3 of 117 (v1: 104) |
| (c) no lake-side segment gets HAND 0 from the water body | 0 of 2,791 segments near a water body and not near a flowline; Ash Street, Clinton 17.3 / 17.8 m |
| (d) descriptive: Lancaster St / West St, Leominster (Aug 2026) | West St 4.6 m (one segment reaches 0 at its low end), Lancaster St 3.0-13.8 m |

All three pass, so HAND v2 replaces v1 as the measure for anything that uses HAND later.

Descriptive, and the more important line: the 117 report sites are not lower than District roads in general. Site HAND v2 median 10.5 m
against 11.1 m for all roads; the median site sits at the 48th percentile of roads; 29 % of sites are in the lowest quarter of roads.
The v1 HAND said nothing because it read 0 almost everywhere; v2 reads properly and still separates the sites only weakly. This matches
MISS1: most reported floods are street-drainage spots, not low ground by a stream. Next, per the prereg and only after the 24 Dec score:
rerun the static H x V x C list and SITEDIST1's percentile with v2 on the open storms. Expectation written now: little or no gain at 3 %.
