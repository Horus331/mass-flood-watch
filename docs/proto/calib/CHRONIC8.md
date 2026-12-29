# CHRONIC8: the 8 roads closed in both December measured-rain runs (29 Dec 2026, read-only)

The model on measured radar rain (D10 for 24 Dec, D10_28 for 28 Dec) closes 10 and 12 roads; 8 are the same roads both times. They set the
truth of every model-against-model test of these storms (RAIN_SOFAR1, DEEP_CORE1), so each needs a reason before more such tests are run.
Sources: the runs' REPORT.md lines, docs/proto/turing/d3_sep2023_t2/features_sep2023.csv (HAND, distance to the nearest mapped stream cell,
slope, sag), docs/network/nbi_ma.json (National Bridge Inventory 2024), and flood reports from the open storms since 5 Nov 2026 only (none
from the sealed storms, none from 24 or 28 Dec). No ground profile from lidar was read yet: that needs Turing (step 2 below).

| id | Road, town | HAND m | stream cell | nearest NBI | What the model does (both runs) | Reading so far |
| --- | --- | --- | --- | --- | --- | --- |
| 235 | (unnamed), Framingham | 0.0 | 20 m | bridge 117 m | 1.4-1.7 m deep, water beside the road above its crest, closed 22-32 h | road read at stream / pond level; check if it is a real road (unnamed) |
| 24147 | East Park Terrace, Worcester | 0.0 | 28 m | 691 m | 0.4 m deep, road sag 4.3 m deep, water beside the road above its crest | a closed hollow with no outlet in the model; the rebuild finds the same hollow (between Shrewsbury Street and East Park Terrace) drains to a brook tunnel 120 m away: case (b), model artifact |
| 24879 | Pine Grove Avenue, Bellingham | 0.19 | 20 m | 290 m | 0.3-0.5 m, a culvert within 100 m overtopped | low brook crossing; plausible real, check culvert size |
| 25330 | Ash Street, Clinton | 0.05 | 28 m | 666 m | 0.9-1.3 m, closes late (43-47 h), water beside the road above its crest | slow late rise beside the road: a filling closed water body; step (b) of the Ash Street item (15 Dec) still open |
| 25331 | Ash Street, Clinton | 0.38 | 20 m | 653 m | 0.6-1.0 m, closes late (51-57 h) | same place as 25330 |
| 45406 | Water Street, Clinton | 0.0 | 20 m | bridge 255 m | 0.3-0.4 m, closes late (44-52 h) | same late-rise pattern as Ash Street, 1.4 km east |
| 32147 | Rogerson Crossing, Uxbridge | 1.56 | 20 m | 379 m | 0.4-0.5 m, a culvert within 100 m overtopped | brook crossing over a culvert; plausible real, check culvert size |
| 50340 | Route 117, Lancaster | 0.0 | 20 m | bridge 58 m (1927) | 0.55-0.70 m, closed about 29-31 h | bridge approach read at river level (Nashua), or a real floodplain road; needs the deck and approach heights |

Flood reports within 150 m in the open storms since 5 Nov: none at any of the 8. None of the 30 MassDOT repeat flood sites in the box has a
flagged road within 150 m (D10_28 REPORT.md).

East Park Terrace already lies inside the site's known-artifacts zone 'worcester_millbrook' (1,254 m from its centre, radius 1,300 m), whose
text says the model holds water in low spots with no outlet over the Mill Brook conduit. So its road rows already carry the low-confidence note;
no new entry is proposed. If the rebuild's tunnel lies outside that circle, widen the circle by display wording only, after scoring.

Three Clinton roads (25330, 25331, 45406) share one pattern: they close late, 43-57 h into the storm, with water beside the road rising
above the crest. A lake or pond started empty (LF_BASEFLOW_WATER=0 removes start water on lake cells) and filling during the storm would do
exactly this. That is a hypothesis only.

Next (read-only, Turing, no reports): (1) water mask, start depth and spill level of the water body beside Ash Street and Water Street, and
whether it starts empty in the run; (2) lidar profile along 50340 and 235 and the NBI deck height for the 1927 bridge; (3) culvert sizes at
24879 and 32147 (NAACC or MassDOT). Until then all 8 are counted apart as 'chronic' in RAIN_SOFAR2 and DEEP_CORE1, as already fixed.
