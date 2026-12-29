"""The model's own ground for the website, basin by basin: python -m flood.site.ground <folder> [basin ...] -> <basin>.npz
low [y, x] lowest height of each 20 m square (cm), ground [y*5, x*5] the ground the water runs on, at 4 m (cm), pond the same squares where the laser saw a pond; 0 or False outside the basin. box as in the model."""
import sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from flood import core, places
from flood.pieces import terrain as T


def one(a):
    name, out = a; f = Path(out, f'{name}.npz')
    if f.exists(): return name, 0
    t = time.time(); core.load_pieces(); conf = core.settings(core.HERE / 'experiments/edges.yaml')['pieces']; tray = dict(place=name)
    for slot in ('shape', 'openings'):
        s = conf[slot]; n, o = (s, {}) if isinstance(s, str) else (s['use'], {k: v for k, v in s.items() if k != 'use'}); p = core.PIECES[f'{slot}.{n}']; tray.update(p['f']({k: tray[k] for k in p['needs']}, **o))
    Z = tray['ground_m']; ny, nx = Z.shape[0] // 10, Z.shape[1] // 10; Z = Z[:ny * 10, :nx * 10]; P = T.ponds(tray['street_m'])[:ny * 10, :nx * 10]; m4 = lambda A: A.reshape(ny * 5, 2, nx * 5, 2)
    import warnings; warnings.simplefilter('ignore'); cm = lambda A: np.nan_to_num(np.round(A * 100), nan=0).clip(0, 65535).astype('u2')
    np.savez_compressed(f, low=cm(np.nanmin(Z.reshape(ny, 10, nx, 10), (1, 3))), ground=cm(np.nanmean(m4(Z), (1, 3))), pond=np.packbits(m4(P & np.isfinite(Z)).mean((1, 3)) > .5), box=np.array(tray['box'], float)); return name, round(time.time() - t)


if __name__ == '__main__':
    out, want = sys.argv[1], sys.argv[2:] or places.names(); Path(out).mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(3) as X:
        for r in X.map(one, [(n, out) for n in want]): print(*r, flush=True)
