"""Where does the storm water of the Charles come too early? rules/when.md, 31 Dec 23:00Z. Every basin on the way: flow before the storm, its own storm water (out minus in from above) by some hours, against the gauges at Medway and Dover. python -m flood.checks.reach_budget flood/results/peek/rivers_ev20261228w_dec28_next.npz ev20261228w"""
import sys
import numpy as np
from flood import places


def main(file, storm, end='010900010701', hours=(12, 24, 36, 44, 52)):
    q = np.load(file); own = {}
    for b in places.order([end]):
        out = q[f'{b}_{storm}'].astype(float); up = [a for a in places.above(b)]; come = sum((q[f'{a}_{storm}'].astype(float) for a in up), np.zeros(len(out))); k = places.km2(b) - sum(places.km2(a) for a in up); s = lambda v, h: np.sum(v[:h + 1] - v[0]) * 3600 / 1e6
        own[b] = (k, [s(out, h) - s(come, h) for h in hours]); print(b, f'from {up or "its springs"}; own land {k:5.0f} km2, all {places.km2(b):5.0f}; out before {out[0]:5.1f}, at {hours} h', *[f'{out[h]:5.0f}' for h in hours], '; storm water passed, million m3:', *[f'{s(out, h):5.2f}' for h in hours], '; own part', *[f'{v:5.2f}' for v in own[b][1]], '; mm of own land', *[f'{v * 1e3 / k:4.1f}' for v in own[b][1]])
    return own


if __name__ == '__main__': main(*sys.argv[1:])
