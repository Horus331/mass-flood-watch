# NBI inspection items next to the culvert inspection list (1 Dec 2026, audit Step 3 item 7)

Descriptive only; no model change and nothing scored. Source: FHWA National Bridge Inventory 2024, Massachusetts (`docs/network/nbi_ma.json`,
fetched 18 Oct 2026, already used for bridge decks). Script `proto/nbi_inspection.py`; numbers `nbi_inspection.json`.

## The 10 culverts on the inspection list (`docs/proto/phase1/INSPECTION_V2.md`)
- **9 of 10 have no NBI structure within 60 m** (nearest 281 m to 2.5 km). Expected: the NBI holds only structures longer than 20 ft
  (6.1 m), so most town culverts are not in it; NAACC stays their only condition source.
- **#3 Commercial St, Fitchburg (no NAACC record):** an NBI **bridge** (not a culvert) lies 54 m from the crossing point:
  structure F040151JUMUNNBI, built 1939; deck 6, superstructure 5 (fair), substructure 6, channel 6; waterway adequacy 7; scour code 4
  (foundations stable for assessed conditions, field review says action is needed to protect exposed foundations); ADT 130.
  Whether this is the same crossing is not confirmed (54 m apart; the NBI file carries no road name). If it is, the crossing is a
  bridge, and its place on a *culvert* blockage list needs a second look (a full blockage of a 1939 bridge opening is a different
  scenario from a blocked pipe). Open question for Mo / the advisors; nothing changed.

## District 3 (approximate lon/lat box), all NBI structures
1,813 structures; 951 over water; 130 culverts. Scour critical (item 113 ≤ 3): 48. Waterway adequacy ≤ 4 (item 71): 15.
Channel condition ≤ 4 (item 61): 33. Culvert condition ≤ 4 (item 62): 8.
Not used in the model. A possible later use (needs its own pre-registration) is an NBI-based flag for state-owned crossings that NAACC does not cover.
