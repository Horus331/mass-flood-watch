# Marlborough 18 Aug 2023: Royce Rd and Farm Rd culverts blocked (development check, written before the run, 3 Dec 2026)

**Why:** the City Engineer (1 Dec 2026) says debris clogged the Royce Rd and Farm Rd culverts over Mowry Brook on 18 Aug 2023 and
both roads were overtopped. This is the first real case for the blocked-culvert scenario. **Development only:** these sites are
development data for any blockage or drainage version; nothing is adopted from this run; nothing live changes.

**Run:** `dm_aug2023b_blk2`: identical to `dm_aug2023b_ref` (District 3 box, 20 m, live settings) plus `LF_XINGS_PARTIAL=1.0`,
`LF_XINGS_SET=ids:u62560,u55932` (only M2 Royce Rd and M3 Farm Rd made solid road fill; every other crossing as deployed; opt-in code
path, default unchanged).

**Read (same rules as `PREREG.md` + amendment 1):** for M1–M8, max P and caught (P ≥ 0.5) against `dm_aug2023b_ref`; for M1–M3 the crest
readout (pool level within 40 m vs road crest). **Question:** does blocking the two culverts the city named put water over Royce Rd and
Farm Rd (pool above crest, P ≥ 0.5)? If yes, the blocked-culvert mechanism can reproduce a reported closure; if no, say so.

## Result of run `dm_aug2023b_blk2` (read 4 Dec 2026, 02:30 ET): only Royce Rd was blocked

**Execution fault:** the opt-in code keeps every crossing inventoried as a bridge open (`partial_block`, `is_bridge`). M3 Farm Rd (`u55932`)
is a MassDOT short-span bridge in our inventory, so it stayed open; only M2 Royce Rd was made solid. This run therefore answers the question
for Royce Rd only.

| Site | Max P ref → blocked | Caught | Peak depth on the road (m) | Pool vs crest (m) |
|---|---|---|---|---|
| M1 Phelps Rd | 0.014 → 0.009 | no → no | 0.08 → 0.06 | −8.92 → −8.94 |
| **M2 Royce Rd (blocked)** | 0.016 → 0.057 | no → no | 0.09 → 0.14 | **−3.40 → −1.23** (pool rose 2.2 m; up to 0.91 m of water within 40 m) |
| M3 Farm Rd (not blocked, see above) | 0.011 → 0.012 | no → no | 0.07 → 0.08 | −2.55 → −2.57 |
| M4–M8 | unchanged | no | unchanged | — |

Whole District 3 box: 18 segments closed at P ≥ 0.5 in both runs (none added, none lost).

**Reading (Royce Rd):** blocking the culvert raises the pool behind it by about 2.2 m on the 18 Aug 2023 radar rain, but the pool still
stays 1.2 m below the road crest, so the road is not overtopped in the model. The city reports it overtopped. So on this storm the rain the
model routes to Mowry Brook is not enough to overtop Royce Rd even with the culvert fully blocked.

**Rerun (same plan, fault fixed):** `partial_block` now blocks a crossing named in `LF_XINGS_SET=ids:` even when it is inventoried as a
bridge (the other modes, used by the parametric study, are unchanged). Run `dm_aug2023b_blk3` = `dm_aug2023b_blk2` settings, both crossings.
Counts as one execution failure under the 3-failure rule.

## Result of the rerun `dm_aug2023b_blk3` (both crossings blocked; read 4 Dec 2026, 03:15 UTC)

| Site | Max P ref → blocked | Caught | Peak depth on the road (m) | Pool vs crest (m) | Deepest water within 40 m (m) |
|---|---|---|---|---|---|
| M1 Phelps Rd | 0.014 → 0.009 | no | 0.08 → 0.06 | −8.92 → −8.94 | 0.12 |
| **M2 Royce Rd (blocked)** | 0.016 → 0.057 | no | 0.09 → 0.14 | −3.40 → −1.23 | 0.91 |
| **M3 Farm Rd (blocked)** | 0.011 → 0.001 | no | 0.07 → 0.00 | −2.55 → no pool | 0.04 |
| M4–M8 | unchanged | no | unchanged | — | — |

Whole District 3 box: 18 closed segments in both runs (none added, none lost). Royce Rd reads the same as in blk2 (its blockage was
already applied there).

**Answer to the question of this check: no.** Blocking the two culverts the city named does not put water over Royce Rd or Farm Rd in the
model on the 18 Aug 2023 radar rain. Behind Royce Rd the pool rises 2.2 m but stays 1.2 m under the crest; at Farm Rd no pool forms
(under 5 cm within 40 m), and the few centimetres the base run showed on the road were water in the open notch, which the solid fill removes
(the same notch effect as the parametric study, `PARAMETRIC_T2.md`).

**Reading:** the blockage mechanism is in the model and works (Royce Rd pool +2.2 m), but too little water reaches Mowry Brook at these
crossings for it to overtop the roads. The limit looks upstream of the culvert (runoff reaching this small brook from 54–66 mm of radar
rain at the sites), not the culvert itself; the runoff to Mowry Brook was not checked separately here (the earlier miss diagnosis,
`docs/proto/district/MISSES.md`, found near-zero rain excess at most dry held-out sites). Development data only; nothing
adopted; nothing live.
