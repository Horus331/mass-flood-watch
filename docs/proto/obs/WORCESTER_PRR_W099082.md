# Worcester public records request W099082 (Aug 18-20 and Sep 1-3, 2021)

Source: City of Worcester, records released to Mo through the city's records portal ("Full Release with Redactions"): 311 calls (99 Aug, 19 Sep)
and DPW work orders (35 Aug, 21 Sep). The street closure log asked for did not come back. Transcribed copies: project files
`mass-flood-watch/events/raw/worcester_prr_W099082/`.

Added to the labels (14 Dec 2026), tagged `source = Worcester PRR W099082` in two new files, so they can be dropped by deleting the files:
- `proto/data/labels_aug2021_worcesterprr.csv`: 29 calls (street flooding and washouts). aug2021 is a dev storm: shown, never in the headline.
- `proto/data/labels_sep2021_worcesterprr.csv`: 1 call (13 Scott St, Ida). sep2021 is held-out, so this one can move the headline.

Left out: catch-basin-only calls, basement / sewer back-ups, three post-storm sweeping requests, Sep calls before Sep 1 16:00.
Of 64 street-flood / washout calls, 30 were placed and 34 were not. Placement: house number geocoded with OSM Nominatim
(`label_geocode.yml`, tag `_worcesterprr`) and snapped to the same road within 40 m; else a cross street in the call; else the middle of a
street under 400 m in the model network. Not placed: no house number on a long or main road (Grafton, Lincoln, Park, Southbridge,
Cambridge, Millbury and others), the street missing from the model network (Chandler, Laurelbrook, Blackthorne), or the address more than
40 m from that street's segments in the model. Overpass was down (502) during the run, so the cross-street lookups fell back to the model's
own road names.

Effect on the parity runs (local `score_v2.py`, 3 % budget): sep2021 4/8 -> 5/9 sites (the Scott St site is inside the top 3 % and on the red
line); aug2021 (dev) 3/12 -> 9/38. The headline pool runs (inflow_v1 base, pin c062fd6) live on Turing and need re-scoring there.
