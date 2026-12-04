# Marlborough site rules, amendment 1 (3 Dec 2026, written before any new scoring)

**Why:** the City Engineer's reply of 1 Dec 2026 (Mo's inbox, summarised in PROJECT_LOG 1 Dec 16:25 ET):
- flooding happened in both August 2023 storms and was **more severe on 18 Aug**;
- the roads were **closed temporarily at all listed sites in both storms** (so these are closure labels, not just ponding);
- debris clogged the Royce Rd and Farm Rd culverts over Mowry Brook (Farm Rd culvert damaged); Phelps St overtopped severely;
- two new sites: **Glen Street near Ripley Road** (drainage surcharge) and the **lot behind 38 Hosmer Street** (drainage surcharge).

**Changes to `PREREG.md` (everything else unchanged):**
1. **Primary storm becomes 18 Aug 2023** (`aug2023b`, run `dm_aug2023b_ref`); 8 Aug 2023 (`dm_aug2023_ref`) is still reported.
2. **New site M8: Glen Street near Ripley Road**, kind = surcharge, located by the same junction rule as M4–M7: the point on
   "Glen Street" nearest "Ripley Avenue" (Ripley Road is Ripley Avenue in the graph, as for M4), accepted up to 150 m; segments within 30 m.
3. **Hosmer Street lot:** a parking lot, not a road. Listed in the results, **not scored** as a road label.
4. Caught = a matched segment at P ≥ 0.5 (deployed rule). Nothing tuned; the deployed model only; reporting only.

**Disclosure:** M1–M7 were already scored on both storms on 30 Nov (0 of 7 on each). M8 is the only site not yet looked at; no model
value at Glen Street has been read. The debris report makes Royce Rd and Farm Rd the first real case for the blocked-culvert scenario;
that run is a **development check only** (these sites are development data for any blockage or drainage version).
