"""The rivers of one storm on the website against the river gauges: only gauges whose land is the land of a basin that ran.
python -m flood.checks.storm_rivers <storm> <gauge file, such as ev20261228> [picture.png]   (flows of every basin: flood/results/peek/rivers_<storm>.npz, made by rebuild_peek.yml)"""
import json, sys
import numpy as np
from pyproj import Transformer
from shapely.geometry import shape
from shapely.ops import transform, unary_union
from flood import core, places

HELD = {'01172500': 'Barre Falls Dam', '01123360': 'East Brimfield Dam', '01123600': 'Westville Dam', '01125000': 'Hodges Village and Buffumville dams', '01125100': 'Hodges Village and Buffumville dams', '01095503': 'Wachusett Reservoir'}      # a dam above holds the storm back; the model lets it through (rules/rivers.md)


def main(storm, gauges, picture=None):
    m, q, G = np.load(core.HERE / f'results/peek/rivers_{storm}.npz'), np.load(core.HERE / f'data/usgs_{gauges}.npz'), json.loads((core.HERE / 'data/usgs_basins.json').read_text())
    begin = lambda t: np.datetime64(str(t)[:13], 'h'); k = int((begin(np.load(core.HERE / f'data/storms/{storm}.npz')['t0']) - begin(q['t0'])) / np.timedelta64(1, 'h')); assert k >= 0, 'the gauge file starts after the storm'
    to = Transformer.from_crs(4326, 26919, always_xy=True).transform; land = lambda g: transform(to, shape(g)).buffer(0); U = {b: unary_union([land(places.place(x)[0]) for x in places.order([b])]) for b in (n.rsplit('_', 1)[0] for n in m.files)}; out = []
    for g, v in G.items():
        if g not in q.files: continue
        P = land(v['geometry']); same = {b: P.intersection(u).area / P.union(u).area for b, u in U.items() if u.intersects(P)}; b = max(same, key=same.get, default=None)
        if b is None or same[b] < .8: continue
        M, R = m[f'{b}_{storm}'].astype(float) * v['km2'] / (U[b].area / 1e6), q[g].astype(float)[k:]; n = min(len(M), len(R)); ok = np.flatnonzero(np.isfinite(R[:n]))
        if len(ok) >= 20: n = ok[-1] + 1; out.append(dict(gauge=g, name=v['name'], km2=v['km2'], river=float(np.nanmax(R[:n])), model=float(M[:n].max()), river_hour=int(np.nanargmax(R[:n])), model_hour=int(M[:n].argmax()), still_rising=bool(np.nanargmax(R[:n]) >= n - 2), hours=int(n), dam=HELD.get(g)))
    for r in sorted(out, key=lambda r: (r['dam'] is not None, r['km2'])): print(r['gauge'], r['name'][:40].ljust(40), round(r['km2']), 'river', round(r['river'], 1), 'model', round(r['model'], 1), 'hour', r['river_hour'], r['model_hour'], 'highest in its last hour' if r['still_rising'] else '', r['dam'] or '')
    for n, L in (('no dam above', [r for r in out if not r['dam']]), ('dam above', [r for r in out if r['dam']])):
        a = np.array([r['model'] / r['river'] for r in L]); print(n, len(a), 'gauges, middle of model / river', round(float(np.median(a)), 2), '| within half to twice', int(((a >= .5) & (a <= 2)).sum()))
    if picture: draw(out, picture)
    return out


def draw(out, picture):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    L = sorted((r for r in out if not r['dam']), key=lambda r: r['river']) ; H = sorted((r for r in out if r['dam']), key=lambda r: r['river']); A = H + L; y = np.arange(len(A)) + np.where(np.arange(len(A)) >= len(H), .8, 0); f, a = plt.subplots(figsize=(10.5, .52 * len(A) + 1.6)); nice = lambda s: s.split(',')[0].title().replace(' R Bl ', ' River below ').replace(' Nr ', ' near ').replace(' Near ', ' near ').replace(' At ', ' at ').replace(' E Brimfield Dam at Fiskdale', ' East Brimfield Dam').replace('W. Main St.', 'at Millbury')
    for i, r in zip(y, A): a.plot([r['river'], r['model']], [i, i], color='#c9c6bf', lw=2.5, zorder=1); a.text(max(r['river'], r['model']) + 2.5, i, f"{r['river']:.0f} measured, {r['model']:.0f} model", va='center', fontsize=9.5, color='#555')
    a.scatter([r['river'] for r in A], y, s=70, color='#1d1d1b', zorder=3, label='Measured'); a.scatter([r['model'] for r in A], y, s=70, color='#2a78d6', zorder=2, label='Model'); a.set_yticks(y, [nice(r['name']) for r in A]); a.set_xlim(0, max(max(r['river'], r['model']) for r in A) * 1.28); a.set_xlabel('Highest flow, m³/s')
    if H: a.axhline(len(H) - .1, color='#ddd', lw=1); a.text(a.get_xlim()[1], len(H) - .25, 'below: a flood-control dam or reservoir upstream, which the model lets through', ha='right', va='top', fontsize=9.5, color='#777', style='italic')
    a.legend(frameon=False, loc='lower right', ncol=2, bbox_to_anchor=(1, 1)); [a.spines[s].set_visible(False) for s in ('top', 'right', 'left')]; a.tick_params(length=0); plt.savefig(picture, dpi=120, bbox_inches='tight', facecolor='white')


if __name__ == '__main__': main(*sys.argv[1:])
