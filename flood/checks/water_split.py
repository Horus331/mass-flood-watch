"""Where does the storm water above a river gauge come from? Rain, joined paving and soil over the gauge's land, in mm, beside what the river carried. No water engine: only the runoff that is handed to it.
python -m flood.checks.water_split <folder of gauge runs>      (rules/when.md, 'Too much water at Millbury')"""
import collections, json, sys
from pathlib import Path
import numpy as np
import shapely
from pyproj import Transformer
from flood import core
from flood.pieces import terrain as T
from flood.pieces.steps import _land

OUT = json.loads((core.HERE / 'data/usgs_basins.json').read_text())


def land(gauge, step=60):
    """squares inside the gauge's outline: joined share, soil group, paved, lon, lat"""
    g = shapely.transform(shapely.from_geojson(json.dumps(OUT[gauge]['geometry'])), lambda a: np.stack(Transformer.from_crs(4326, T.CRS, always_xy=True).transform(*a.T), 1)); a, b, c, d = g.bounds; x, y = (v.ravel() for v in np.meshgrid(np.arange(a, c, step), np.arange(b, d, step))); on = shapely.contains_xy(g, x, y); x, y = x[on], y[on]; p, near, group = _land(x, y); lo, la = Transformer.from_crs(T.CRS, 4326, always_xy=True).transform(x, y)
    return p * np.minimum(1, .1 * np.sqrt(near)), group, p, lo, la


def split(gauge, storm, L):
    a, group, p, lo, la = L; z = np.load(core.HERE / f'data/storms/{storm}.npz'); i = np.abs(z['lat'][:, None] - la).argmin(0); j = np.abs(z['lon'][:, None] - lo).argmin(0); s = lambda n: z[n].sum(0, dtype=float) / 100
    soil = s('soil')[group, i, j]; return dict(rain=s('rain')[i, j].mean(), from_paving=(a * s('paved')[i, j]).mean(), from_soil=((1 - a) * soil).mean(), paved=p.mean(), joined=a.mean())


def main(folder):
    rows = collections.defaultdict(dict); [rows[f.stem.split('_')[0]].update(json.loads(f.read_text())) for f in sorted(Path(folder).glob('*.json'))]
    print('gauge     storm        rain  paving  soil | sum  river  model   ratio sum/river, paving/river   paved, joined')
    for g, R in rows.items():
        L = land(g)
        for s, r in R.items(): q = split(g, s, L); t = q['from_paving'] + q['from_soil']; m = max(r['river_mm'], .01); print(g, f'{s:11s}', *(f'{v:6.1f}' for v in (q['rain'], q['from_paving'], q['from_soil'])), '|', *(f'{v:5.1f}' for v in (t, r['river_mm'], r['model_mm'])), '  ', f'{t / m:5.2f} {q["from_paving"] / m:5.2f}', '  ', f'{q["paved"]:.2f} {q["joined"]:.2f}')


if __name__ == '__main__': main(sys.argv[1])
