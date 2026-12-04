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
