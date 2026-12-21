# SGC2: are small streams too shallow because of how channels are drawn on the 20 m grid? (written 21 Dec 2026, before any step runs)

From the autopilot hand-off of 20 Dec 23:45Z, checked by the thread.

## The idea

The deployed model burns each river into the 20 m grid as a volume-equivalent trench: depth x min(width / 20 m, 1)
(sim/colab/w9_lisflood.py, channels30 width and depth). A 6 m stream becomes a 20 m wide trench about 0.18 m deep, so the same flow
spreads over about 3 times the width and the water rises less. Rivers 20 m or wider are drawn at their real depth. DEPTH1 fits this
pattern: gauges under 100 km2 rise 0.02 m against 0.34 m observed, big rivers match, and all 7 gauge pairs with no modelled rise are small
streams (Gates Brook, Quinsigamond, Sevenmile, Otter).

## Step 0 (read only, fixed now): does channel width explain the misses?

Script: proto/depth/sgc2_step0.py, run on GitHub Actions (channels30 lives on the project's data store). For each DEPTH1 tier A pair
(40, gauge coordinates from docs/proto/obs/gauges_<storm>.json) and each scored HWM2010 mark (62), take the nearest channels30
channel cell within 60 m: width W, depth D, and the burn depth D x min(W/20, 1).

Geometry explains the small-stream misses only if all three hold:
1. Spearman correlation between the modelled/observed rise ratio (model rise floored at 0.01 m) and min(W/20, 1) is 0.5 or more over
   the 40 pairs.
2. All 7 zero-rise gauge pairs have W/20 below 0.5.
3. Reported, not deciding (the HWM2010 primary arm had no river inflow): the slope and r of HWM2010 water-surface error against burn
   depth.

If 1 or 2 fails, channel drawing is not the main cause and SGC2 stops; the water-volume check (VOL1) comes next.

## Later steps (planned, each written in full before it runs)

1. Find why the 21 Oct sub-grid channel try (LF_SGC=1) flooded almost every road (blow-up, or depth read from the channel bed), on a
   5 km box around Gates Brook for aug2018b. Pass: mass error under 1 %, largest land depth under 5 m.
2. With a stable sub-grid channel, rerun the DEPTH1 storms holding the zero-rise gauges. Pass: small-stream bias improves by 0.15 m or
   more, big-river error worsens by 0.05 m at most, zero-rise pairs fall from 7 to 3 or fewer.
3. Only then the 3 % rate on the 23 held-out storms, under docs/proto/scoring/MEASURE.md.
