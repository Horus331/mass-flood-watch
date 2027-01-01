"""Which storms with rain files did the Assabet at Maynard rise in, and which of them has the model not been read on there? Gauges only, no flood report. python -m flood.checks.maynard_storms"""
import glob, json
from datetime import datetime, timezone
import numpy as np
from flood import core

D = core.HERE / 'data'


def used():
    """Storms that any list with Maynard in it has run."""
    out = set()
    for f in (core.HERE / 'experiments').glob('*.json'):
        for j in json.loads(f.read_text()).get('jobs', []):
            if isinstance(j[0], str) and j[0] == '01097000': out |= set(j[1])
    return out


def main(least=.015):
    F = np.load(D / 'usgs_flow.npz'); B = json.loads((D / 'usgs_basins.json').read_text()); a, b = '01097000', '01103280'; U = used()
    frozen = set(json.loads((core.HERE.parent / 'docs/proto/events/FROZEN_FINAL.json').read_text())['storms'])
    for f in sorted((D / 'storms').glob('*.npz')):
        z = np.load(f, allow_pickle=True)
        if 't0' not in z.files: continue
        t = datetime.fromisoformat(str(z['t0'])).replace(tzinfo=timezone.utc).timestamp(); i = int((t - int(F['t0'])) // 3600) + int(z['lead'])
        if i < 0 or i + 100 > int(F['n']): continue
        q, v = F[a][i:i + 100], F[b][i:i + 100]
        if np.isfinite(q).mean() < .9 or (np.nanmax(q) - q[0]) / B[a]['km2'] < least: continue
        mm = [np.nansum(x[:45] - x[0]) * 3.6 / B[g]['km2'] for x, g in ((q, a), (v, b))]; s = f.stem
        print(f"{s:12s} {'FROZEN' if s in frozen else 'used' if s in U else 'free':6s} rain file {z['rain'].shape[0]} h, {z['lead']} before; Maynard {q[0]:.1f} to {np.nanmax(q):.1f} m3/s at hour {np.nanargmax(q)}; Medway {v[0]:.1f} to {np.nanmax(v):.1f} at {np.nanargmax(v)}; mm by hour 44 {mm[0]:.1f} over {mm[1]:.1f} = {mm[0] / mm[1]:.2f}")


if __name__ == '__main__': main()
