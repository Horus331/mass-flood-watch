"""The Assabet at Maynard with and without the nine state dams, over the eight storms chosen for it (rules/when.md, 1 January 2027). Flow at the gauges from the hour files of two runs (gauge_rise take), against the measured.
python -m flood.checks.maynard_dams <folder with gauges_<storm>_<run>.npz> <run without> <run with>"""
import json, sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
from flood import core
from flood.checks.gauge_flow import passes
from flood.checks.maynard_storms import D

STORMS = 'aug2023b ev20141209 ev20200430 ev20250510 jul2021 jul2021b jul2023c sep2021'.split(); MAY, MED = '01097000', '01103280'; BIG = 'ev20141209 jul2021 sep2021'.split()


def one(q, lead, km2):
    """-> highest flow in the 80 hours after the lead, its hour, mm above the first hour passed by hour 44"""
    v = np.asarray(q, float)[lead:lead + 81]; return float(np.nanmax(v)), int(np.nanargmax(v)), float(np.nansum(v[:45] - v[0]) * 3.6 / km2)


def main(folder, *runs):
    F = np.load(D / 'usgs_flow.npz'); B = json.loads((D / 'usgs_basins.json').read_text())
    T = {}
    for run in runs:
        top, ratio, late, rise = [], [], [], []; print('\n' + run)
        for s in STORMS:
            f = Path(folder, f'gauges_{s}_{run}.npz')
            if not f.exists(): print(s, 'not there'); continue
            z = np.load(D / f'storms/{s}.npz', allow_pickle=True); L = int(z['lead']); i = int((datetime.fromisoformat(str(z['t0'])).replace(tzinfo=timezone.utc).timestamp() - int(F['t0'])) // 3600); m = np.load(f); at = lambda g: passes(m, g)[0]; a, r = one(at(MAY), L, B[MAY]['km2']), one(F[MAY][i:i + L + 81], L, B[MAY]['km2']); top.append(a[0] / r[0]); T.setdefault(s, []).append(abs(np.log(top[-1]))); x = at(MAY)[L]; y = F[MAY][i + L]; rise.append((a[0] - x) / (r[0] - y)); line = f'{s:11s} Maynard top {a[0]:5.1f} at {a[1]:2d} h, measured {r[0]:5.1f} at {r[1]:2d}: {top[-1]:.2f} times; mm by 44 {a[2]:4.1f}, measured {r[2]:4.1f}'
            if s in BIG and 'flow_' + MED in m.files: b, t = one(at(MED), L, B[MED]['km2']), one(F[MED][i:i + L + 81], L, B[MED]['km2']); ratio.append(a[2] / b[2]); late.append(a[1] - b[1]); line += f'; over Medway {ratio[-1]:.2f} (measured {r[2] / t[2]:.2f}), top {late[-1]} h after it (measured {r[1] - t[1]})'
            print(line + f'; rise over rise {rise[-1]:.2f}')
        if len(top) == len(STORMS): print(f'middle: top {np.median(top):.2f} times (mark 0.75 to 1.33; inside: {sum(.75 <= t <= 1.33 for t in top)} of 8), rise {np.median(rise):.2f}' + (f', mm over Medway {np.median(ratio):.2f} (mark 0.34 to 0.60), top {np.median(late):.0f} h after Medway (mark 7 to 19)' if ratio else ''))
    if len(runs) == 2: p = [v for v in T.values() if len(v) == 2]; print(f'\nnearer the measured top: {runs[0]} in {sum(a < b for a, b in p)} of {len(p)} storms (7 of 8 or more is beyond luck)')


if __name__ == '__main__': main(*sys.argv[1:])
