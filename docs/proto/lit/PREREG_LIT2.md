# LIT2 test D: bridge and culvert condition from the National Bridge Inventory (written 18 Dec 2026, before any score)

**Source idea.** Anderson et al. (2017), VTrans/UVM, https://rosap.ntl.bts.gov/view/dot/32042/dot_32042_DS1.pdf:
“The data show that damaged bridges had an increased vulnerability to overtopping.” The literature-ideas Doc asks to join NBI waterway
adequacy, scour-critical rating, year built and channel rating as a multiplier on H and score at 3 %.

**Data.** `docs/network/nbi_ma.json` (FHWA NBI 2024, Massachusetts, already in the repo; today used only for deck geometry). Only
structures over water (item 71 coded, not N). A road segment gets the structure nearest to any of its road points if that is within 60 m.

**Flags (fixed now), k = number true, 0 to 4:**
- waterway adequacy (item 71) 5 or lower (FHWA: lower = more frequent overtopping);
- scour critical (item 113) 3 or lower;
- channel condition (item 61) 4 or lower (poor or worse);
- built before 1950 (item 27).

**Multiplier** m = 1 + 0.5 k (1 for roads with no structure within 60 m).

**Scored** on the same 23 held-out storms, sites and 30 m matching as LIT1 (published, and published + written records), with the same
checks before use (segment counts, 23/98 and 33/123 reproduced):
- D-static: H×V×C with H multiplied by m, i.e. (SFHA share + [HAND ≤ H*]) × m × vulnerability × log10(1 + AADT), against the plain
  static score.
- D-model: the deployed ranking with peak depth multiplied by m (probability first, as now); the red line is unchanged.
- Also reported: District 3 road segments with a structure, with k ≥ 1, and flood sites that touch such a segment.

**Decision.** A candidate only if it is 5 points or more above its own baseline (static vs static, model vs model) with written records
and the paired bootstrap 95 % interval excludes 0. A pass is a proposal to Mo, not a change. Expected: little movement, because few roads
cross a structure over water.
