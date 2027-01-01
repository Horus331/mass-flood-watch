"""rules/when.md, marks B: a version that is only being judged against the version on the page, both counted without the 2 m street views. python -m flood.checks.next_count dec28_stored dec28_next c_dec28=c_ordinary      (after =: the folder in results/ with the version's own points_*.npz of the ordinary rain, needed where basins are joined, since their road points are others)"""
import collections, json, sys
import numpy as np
from flood import core
from flood.checks.closed_check import closed
from flood.site import base, pack, tend

FALSE = (('Shrewsbury Street', 'Worcester'), ('Glennie Street', 'Worcester'), ('Worcester Road (Route 9)', 'Framingham'), ('Water Street', 'Natick'), ('Macpherson Road', 'Ayer'), ('Walker Road', 'Shirley'), ('Champeaux Road', 'Sturbridge'))


def ordinary(name, ref):
    """roads with 30 cm or more in ordinary rain, from the wet road points of the small file and the road of every point"""
    if (core.HERE / 'results' / name).is_dir(): Z = {f.stem.split('_')[1]: np.load(f) for f in (core.HERE / 'results' / name).glob('points_*.npz')}; return set().union(*[closed(z['road'], z['ordinary25'].astype(int)) for z in Z.values()]), set(Z)
    q = np.load(core.HERE / f'results/trial/{name}_usual.npz'); out, basins = set(), set(q.files)
    for b in q.files:
        if b not in ref: continue
        r = ref[b]; v = np.zeros(len(r), int); i, cm = q[b]; v[i] = cm; out |= closed(r, v)
    return out, basins


def main(*names):
    ref = {}
    for f in sorted((core.HERE / 'results/design_stored').glob('points_*.npz')): ref[f.stem.split('_')[1]] = np.load(f)['road']
    paths = base.paths(); L = set(tend.first('ev20261228w')); out = {}
    for n in names:
        n, _, rain = n.partition('='); rain = rain or n
        b = pack.read(core.HERE / f'results/trial/{n}.bin'); a = b['about']; cm = np.cumsum(b['cm'], 1, dtype='u2').max(1).astype(int); N = np.array(a['names'])[b['name']]; T = np.array(a['towns'])[b['town']]; deep = cm >= 30; red = deep & np.isin(b['road'], list(L)); o, bs = ordinary(rain, ref); o -= paths; q = out[n] = dict(closed=int(deep.sum()), red=int(red.sum()), ordinary_roads=len(o), basins=len(bs), by_town=collections.Counter(T[deep].tolist()).most_common(8), false={f'{x}, {t}': [int(v) for v in cm[(N == x) & (T == t) & deep]] for x, t in FALSE}); print(n, json.dumps(q))
    (core.HERE / 'results/next_count.json').write_text(json.dumps(out, indent=0))


if __name__ == '__main__': main(*sys.argv[1:])
