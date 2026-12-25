"""Street dips. Each dip under a road is a bucket: rain runs in from the land around it, catch basins and the pipe take water out, the rest stands on the road."""
import numpy as np

QUARTERS = (.5, .25, .15, .10)   # how an hour of rain falls: half of it in the worst 15 minutes. An assumption, not measured here
BASIN = .030                     # m3/s one clean catch basin takes


def fill(ha, paved, mm, deep, basins, pipe_mm_h, paved_mm, soil_mm, clog=.5):
    """All arrays are per dip; paved_mm and soil_mm are [hour, dip] runoff. mm [dip, 3]: water over the catchment needed for 5, 15 and 30 cm on the road (nan = spills first).
    -> deepest water on the road (m), and the highest inflow as a share of what the outlet can take."""
    area = np.maximum(ha, 1e-3) * 1e4; vol = np.nan_to_num(np.asarray(mm, float), nan=-1) * area[:, None] / 1e3; D = np.array([.05, .15, .30]); deep = np.asarray(deep, float)
    out = np.minimum(basins * BASIN * clog * 900, pipe_mm_h * np.maximum(paved, .1) * area / 4e3); v = np.zeros(len(area)); top = np.zeros(len(area)); push = np.zeros(len(area))
    # full = the volume at the spill level, from the last known point upward at that slope
    n = (vol >= 0).sum(1); k = np.maximum(n - 1, 0); r = np.arange(len(area)); vk = np.where(n > 0, vol[r, k], 1e-3 * area); dk = D[k]; full = vk * np.maximum(deep, .01) / dk
    for h in range(len(paved_mm)):
        for q in QUARTERS:
            come = area * (paved * paved_mm[h] + (1 - paved) * soil_mm[h]) * q / 1e3; push = np.maximum(push, come / np.maximum(out, 1e-9)); v = np.clip(v + come - out, 0, full); top = np.maximum(top, v)
    d = np.zeros(len(area)); lo_v = np.zeros(len(area)); lo_d = np.zeros(len(area))
    for j in range(3):
        ok = vol[:, j] >= 0; hi = np.where(ok, vol[:, j], np.inf); inside = (top > lo_v) & (top <= hi) & ok; d = np.where(inside, lo_d + (D[j] - lo_d) * (top - lo_v) / np.maximum(hi - lo_v, 1e-9), d); lo_v = np.where(ok, vol[:, j], lo_v); lo_d = np.where(ok, D[j], lo_d)
    over = top > lo_v; d = np.where(over, lo_d + (deep - lo_d) * (top - lo_v) / np.maximum(full - lo_v, 1e-9), d)
    return np.minimum(d, deep), push
