# First full run of moving water: rules written 15:42Z, 25 Dec 2026, before any storm was run
What runs: every small basin (HUC12) that holds roads of an open or tuning storm, 50 basins, 41 storms. 20 m squares with the 2 m ground shape inside. In order:
  ground   lidar; mapped openings; hidden culverts; brook beds (0.25 km2)
  rain     1 km hourly, as it comes
  soil     rules/ground.md, second build, by soil group
  pipes    connected paving drains to where the pipes come out (the brook). Rate: the street's own number from the drains piece where a street is in the square (the tightest one), else the middle for its paved share; never above 100 mm/h
           Inside an hour the rain is not even. Its rate is taken as an exponential spread around the hour's mean p, so the part above a rate C is p x exp(-C / p). That part stays on the street. Assumption, not checked here
  sags     street sags of 10 cm or more drain at 30 l/s to the nearest lower ground
  water    flood/water.py, roughness 0.08
Not in it: water that comes down a river from a basin above (big rivers will be too low), the soak-in limit, snow on the ground, tides, blocked drains.
Road number handed to the scorer: the deepest water over the road's own 2 m points, ground as the lidar sees it (a bridge deck is not cut). One number, no second choice.
Scored once on the open storms, as look 16: headline and fair score, beside the old model, simple map, busy roads and chance. Then averaged with the old model as D5 was (look 17). No change to any setting after seeing it without a new line here.
What would make me drop it: the fair score not above chance (its range touching chance), because then moving water adds nothing at this detail.

15:54Z, trial on basin 6 (2 storms, not scored): a storm with 0.06 mm of rain showed 2 % of roads over 15 cm, because road points outside the basin were read against ground inside it. Fixed: only points inside the basin count, and dry ground gives 0. The full run starts after this.

16:24Z: the full run is started again with the speed cap of 3 m/s (rules/water.md), because without it 50 basins need about 6 hours. Nothing had been scored or looked at, except the trial basin.

16:29Z: the stopped run had left results for 6 basins without the cap; removed so the two are never mixed. The ten-piece version (flood/run.py) gives the same depths as the job script on the trial basin (within 0.2 mm).
