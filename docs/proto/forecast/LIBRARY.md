# Rain-pattern library: design and pilot 1 (13 Dec 2026)

**Why.** A District 3 map now needs a fresh physics run per forecast: about 3.5–5 h from the weather model's cycle to the map
(`LATENCY_D3.md`), and nothing at all beyond the 48 h HRRR. A library of physics runs made in advance could give a map within minutes of
a forecast, and a rough map days ahead from the ECMWF ensemble (`OUTLOOK.md` §6). This is the lookup route. The learned route (a U-Net
surrogate, `docs/proto/surrogate/SURROGATE.md`, pre-registered 29 Oct) was never trained; the two can share runs.

**Scope.** District 3 only. Information layer only: the library never replaces the physics forecast, the storm archive or any test, and
it goes on the site only after a pre-registered test against full runs. The locked storms (`PROTOCOL.md`) and the 38 frozen final-test
storms (`docs/proto/events/FROZEN_FINAL.json`) are never used to build or tune it.

## Design

- **Unit:** one 20 km forecast box at 20 m, the deployed baseline (`parity/BASELINE.md`), culverts as the live model has them.
- **Library axes per box:**
  1. rain pattern: a set of real rain fields (MRMS Pass2) from open storms in the event database, each placed on the box as the surrogate
     plan does (in place and moved);
  2. rain scale: each pattern at several multiples (`LF_RAIN_SCALE`), dense enough that neighbours are at most about 15–20 % apart;
  3. ground: AMC II and III (wet), plus frozen in winter.
- **What is stored:** per road segment the peak depth and time to 30 cm, per run; a few kB per run, so thousands of runs fit in the repo.
- **Lookup at forecast time:** for each forecast member, find the library patterns closest to its rain (total, peak 1 h and 6 h, position
  of the core, timing), then interpolate in rain scale between the two runs that bracket it. Closure probability as now, P = Φ((d − 0.30)/0.10).
- **Cost (planned, not yet asked for):** about 8 min of Turing GPU per run. 1 box × 10 patterns × 6 scales × 2 grounds = 120 runs ≈
  16 GPU-hours; the shadow district (about 8 boxes) ≈ 130 GPU-hours, spread over weeks in the free Turing queue.

## Pilot 1: the rain-scale axis, from runs that already exist (no new runs)

`proto/library_pilot.py` → `library_pilot1.json`. The what-if runs (`docs/proto/whatif/WHATIF.md`) are one storm (11 Sept 2023, a dev
storm) at rain ×0.5, ×0.75, ×1, ×1.25 on four grounds, culverts open or blocked. Question: can the ×1 closures be read off the ×0.75 and
×1.25 runs by straight-line interpolation of each segment's peak depth? Closed = peak ≥ 30 cm.

| ground, culverts | closed at ×1 | interpolated: found | extra | depth error, 90th pct | ×0.75 run alone: found |
|---|---|---|---|---|---|
| dry, open | 53 | 53 | 4 | 7.7 cm | 34 |
| normal, open (the live set-up) | 92 | 86 | 4 | 5.2 cm | 51 |
| wet, open | 138 | 136 | 1 | 3.5 cm | 76 |
| frozen, open | 232 | 187 | 3 | 17.0 cm | 89 |
| normal, blocked | 59 | 52 | 4 | 29.4 cm | 30 |
| dry, blocked | 46 | 26 | 4 | 45.4 cm | 19 |

**Reading.**
- With culverts as the live model has them, interpolating across a 50 % gap finds 93–100 % of the closures on dry, normal and wet ground,
  with 1–4 extra segments out of about 5,200 in the box. So the rain-scale axis can be tabulated, and a 15–20 % step should be tighter still.
- Frozen ground and blocked culverts respond in jumps (a pond spills over a road crest); there the library needs denser steps or a run.
- This tests one axis on one storm. The hard part, matching a forecast's rain *pattern* to a library pattern, is untested. That is pilot 2.

## Pilot 2 (next, needs Turing time; written before any run)

- One box: the what-if box (168000,908000,188000,928000). Library: 6 open storms from the event database whose rain core can be placed
  on the box (not locked, not frozen-final, not sep2023 or aug2021), each at ×0.6, 0.75, 0.9, 1.1, 1.3, 1.6, AMC II: 36 runs.
- Test cases: the 8 HRRR members of the next District 3 forecasts that touch this box (shadow runs on Turing already give the full run),
  plus 3 further open storms run in full. For each, the library map from the closest pattern and bracketing scales.
- **Pass:** the library finds ≥ 80 % of the full run's closed segments with extra closures ≤ 25 % of the full run's count, on at least
  3 of every 4 test cases. A fail is published as a fail and the library stays off the site.
