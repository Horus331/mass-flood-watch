# Marlborough DPW flood sites: matching rules and baseline (frozen 30 Nov 2026, before scoring)

**Source.** On 30 Nov 2026 (09:13 ET), Marlborough's City Engineer listed sites that flooded in "the 8/23 event" and pointed to the
city's public drainage layer. The event date is not confirmed yet: "8/23" may mean August 2023 or 23 August. Mo has asked.
**Reporting only. Nothing in the model changes.**

## Storm
- **Primary: 8 Aug 2023, MetroWest** (catalogue `aug2023`, radar storm window from 2023-08-08T07:00Z, 18 h). It is the only
  catalogued August 2023 storm whose towns include Marlborough.
- **Second run: 18 Aug 2023, Millbury** (`aug2023b`), reported because it is the other August 2023 storm. The District run covers
  Marlborough.
- **Run used:** the District 3 radar run with today's live settings (`docs/proto/turing/dm_<storm>_ref/`, 27 Nov; 20 m, CN × 0.88,
  AMC II, T2 terrain). The public map replay of 8 Aug 2023 (`aug2023_metrowest`) does not cover the reported sites: its box ends
  near 42.34° N, while the sites lie at 42.336–42.348° N, mostly north of it.
- No 23 August storm is catalogued. If the city confirms 23 August, that date is run separately under these same rules.
- These sites are not in any earlier label set.

## Locating the seven sites (`proto/marlborough_sites.py rules` → `sites.json`)
1. **Culvert crossings (M1–M3, Mowry Brook).** The site point is the stream-crossing record on the named road
   (`docs/network/crossings_all.json`, TIGER stream name "Mowry Brook"):
   - "Phelps Road" = Phelps St, `u63499`
   - Royce Rd, `u62560`
   - Farm Rd, `u55932` (MassDOT short-span bridge, condition 6)
2. **Drain surcharge sites (M4–M7).** The site point is the point on the first-named road nearest the second-named road, accepted up
   to 150 m away ("near" allowed). The gap is recorded.
   - "Ripley Road" is Ripley Avenue in the graph; it meets McGee Avenue.
   - "Maple Street" is Route 85 in the graph.
   - M7 ("Maple Street south of Framingham Road") also takes the Route 85 segments within 400 m south of the junction.
3. **Segments.** District 3 road-graph segments (`docs/graph_segments.json`) within **30 m** of the site point, the same strict
   distance as score_v2 and `MASSDOT_EVENTS_PREREG.md`.
4. **Tags.** M1–M3 are culvert crossings; M4–M7 are drainage surcharge.

## What counts as "caught"
- **Caught** = at least one matched segment at **P ≥ 0.5** in the run. This is the deployed closure rule.
- **Also reported, not scored:**
  - maximum P and hours over 30 cm
  - peak depth and the time of the peak, from the run's own `segments.geojson` on Turing
  - "may close" (the stream reaches the road crest)
  - for M1–M3, the crest readout: the highest pool level within 40 m against the road crest, with the same constants as
    `proto/whatif_v3.py`
- No threshold is tuned. These seven sites are development data from now on.

## Expectation written before scoring
The model has no storm drains, so the four surcharge sites (M4–M7) are likely missed. The Mowry Brook crossings (M1–M3) may show
water at the crossing, but closure at P ≥ 0.5 is not expected on a storm whose rain in Marlborough was moderate.

## Disclosure
While checking file formats, the first entries of `dm_aug2023_ref/h30.json` were printed. They include segment 26703, which was
later matched to M4, at 0 h. No closure probability for any site was read before this file was committed.
