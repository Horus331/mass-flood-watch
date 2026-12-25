"""Do mapped crossings let water through, before and after the openings are cut? Rule: flood/rules/water.md. python -m flood.checks.crossings <basin index> ..."""
import json, sys, numpy as np
from scipy.ndimage import maximum_filter
from pyproj import Transformer
from flood.jobs import flow_run as F
from flood.pieces import terrain as T

G = {f['properties']['huc']: f for f in json.loads((F.ROOT / 'docs/network/basins/wbd_hu12_d3.geojson').read_text())['features']}
for name in sys.argv[1:]:
    g = G[name]['geometry']; x0, y0, w, h = T.box(g, step=100); nx, ny = w // 2, h // 2; Zr = T.mosaic(x0, y0, nx, ny); inn = T.inside(g, x0, y0, nx, ny, 2); Zr = np.where(inn, Zr, np.nan); road = T.roads(x0, y0, nx, ny); print(name, 'read', flush=True)
    A, _ = T.openings(Zr, x0, y0); B, _ = T.hidden_culverts(A, road); C, _ = T.brook_beds(B, 10); k = 10; low = np.nanmin(np.where(np.isfinite(C), C, np.inf).reshape(ny // k, k, nx // k, k), (1, 3)); low = np.where(np.isfinite(low), low, np.nan).astype('f4')
    _, up, _ = T._downhill(low, np.isfinite(C).reshape(ny // k, k, nx // k, k).sum((1, 3)) * 4.); up = maximum_filter(np.where(np.isfinite(low), up.reshape(low.shape), 0), 3)
    xc = np.array([r[:2] for r in json.loads((F.ROOT / 'docs/network/crossings_all_v2.json').read_text())['rows']], float); x, y = Transformer.from_crs(4326, T.CRS, always_xy=True).transform(xc[:, 0], xc[:, 1]); c, r = ((x - x0) / 2).astype(int), ((y - y0) / 2).astype(int); ok = (r > 20) & (c > 20) & (r < ny - 20) & (c < nx - 20); r, c = r[ok], c[ok]; ok = inn[r, c] & (up[np.minimum(r // k, low.shape[0] - 1), np.minimum(c // k, low.shape[1] - 1)] >= .25e6); r, c = r[ok], c[ok]; print('crossings with 0.25 km2 or more above:', len(r))
    for n, Z in (('raw lidar', Zr), ('openings', A), ('+ hidden culverts', B), ('+ brook beds', C)): d = np.nan_to_num(T.fill(Z) - Z); q = np.array([d[a - 15:a + 16, b - 15:b + 16].max() for a, b in zip(r, c)]); print(f'  {n:18s} let water through {100 * (q <= .3).mean():.0f} %', flush=True)
