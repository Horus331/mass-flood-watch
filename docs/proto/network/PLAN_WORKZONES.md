# Pre-registration (frozen 2 Dec 2026): work zones in the network step (TAB_BOARD request 26 Nov, item a)

Status: **frozen 2 Dec 2026** as written below (D2 of `claude/model_colab/2026-12-02_Prompt_Next_Steps_Mo_Delegated.md`, Mo-delegated), as a
**reporting-only variant**. Drafted 1 Dec; no word of the rule below changed at freezing. Nothing in the live model changes; any live use needs
Mo's yes after the result.

## Why
Lost access and delay are computed on the full dry road network. On a storm day some roads are already shut for construction, so the
detours the model assumes may not exist, and some "lost access" may already exist before any water. MassDOT publishes work zones
(`docs/site/data/live/workzones.json`, hourly; today 63 zones in District 3: 20 all lanes closed, 43 some lanes closed).

## Rule (to be frozen)
1. Zones: `impact == all-lanes-closed` and active at the forecast valid time (start ≤ t ≤ end). Some-lanes-closed zones are not
   removed (the model has no lane capacity); they are listed only.
2. Matching: a road segment is closed by a zone when ≥ 50 % of the segment's length lies within 15 m of the zone line **and** the
   segment's road name or route number matches the zone's road field (normalised: "I190 SB" → I-190). Direction: both carriageways of a
   divided road are separate segments; only the one whose bearing matches the zone direction (± 45°) is removed.
3. Network step: those segments get speed 0 before the flood depths are applied, in a second variant of `proto/resilience.py`
   ("with work zones"); the dry-network result stays the main line.
4. Outputs: per storm, segments closed by work zones, residents losing access and vehicle-hours of delay with and without work zones, and
   how much of the storm-day loss was already there before the water.

## Checks before any use (pass rule)
- Matching check on the zones active at freezing time: for a random sample of 20 matched segments, the segment lies on the named road
  and inside the zone extent on the MassGIS aerial (pass ≥ 18 of 20). Zones with no matched segment are listed.
- Feed check: the feed is MassDOT's **staging** server (production key refused, 24 Nov). Before any public use, compare one week of
  staging zones with MassDOT's public 511 closures; if they disagree on more than 2 of 10 sampled full closures, stop.
- Reporting only for the first 3 forward-test storms; any public display needs Mo's yes and screenshots.

## Not in scope
Live correction from MassDOT flood-closure reports (item b) is a separate plan. No change to flood depths or to the closure probability.
