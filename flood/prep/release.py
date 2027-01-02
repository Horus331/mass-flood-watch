"""What Wachusett Reservoir let out just before each storm: the gauge below its dam (01095503), m3/s in the first hour of the storm file. The rivers behind it end in the lake, so their water is not in the Nashua (pieces/steps.py, from_above steady). -> flood/data/release.json
Run: python -m flood.prep.release"""
import glob, json
from pathlib import Path
import numpy as np

G, D = '01095503', Path('flood/data')


def main():
    days = json.loads((D / 'usgs_days.json').read_text()); long = [np.load(D / f) for f in ('usgs_flow.npz', 'usgs_early.npz')]; long = [(np.datetime64(int(q['t0']), 's').astype('datetime64[h]'), q[G]) for q in long if G in q.files]; near = [np.load(f) for f in D.glob('usgs_ev*.npz')]; near = [(np.datetime64(str(q['t0'])[:13], 'h'), q[G]) for q in near if G in q.files]; out = {}; km2 = json.loads((D / 'usgs_basins.json').read_text())[G]['km2']
    for f in sorted(glob.glob(str(D / 'storms/*.npz'))):
        s, t = Path(f).stem, np.datetime64(str(np.load(f)['t0'])[:13], 'h'); v = np.nan
        for t0, q in near + long:
            h = int((t - t0) / np.timedelta64(1, 'h'))
            if not np.isfinite(v) and 0 <= h < len(q): v = float(q[h])
        if not np.isfinite(v): v = days.get(s, {}).get('flow', {}).get(G, np.nan); v = float(v) * km2 if v is not None else np.nan      # that file is per km2
        if np.isfinite(v): out[s] = round(v, 2)
    out |= {s: 2.58 for s in ('design10', 'design500', 'ordinary25', 'mid50', 'mid65', 'mid78', 'mid95', 'mid110')}      # rain that belongs to no day: the middle of all storms as it stood when they were first run; kept, so that runs stay comparable
    J = dict(gauge=G, place='010700040203', km2=km2, m3s=out); (D / 'release.json').write_text(json.dumps(J, indent=0)); print(len(out), 'storms', J['km2'], 'km2', out.get('ev20261228w'), {k: out.get(k) for k in ('aug2021', 'sep2023')})


if __name__ == '__main__': main()
