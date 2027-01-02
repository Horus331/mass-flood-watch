"""Settings, paths and grid helpers."""
import json, os, sys, time
from pathlib import Path
import numpy as np, yaml

ROOT = Path(__file__).resolve().parents[1]; HERE = ROOT / 'floodmap'
CFG = yaml.safe_load((HERE / 'config.yaml').read_text()); RES = float(CFG['res_m'])
for p in ('sim/colab', 'sim/infra'):
    if str(ROOT / p) not in sys.path: sys.path.insert(0, str(ROOT / p))      # the older model's readers and terrain tools are called, never changed


def log(*a): print(time.strftime('%H:%M:%S', time.gmtime()), *a, flush=True)


class Grid:
    """A box of square cells; rows run north to south."""
    def __init__(self, box, res=RES):
        self.box = [float(v) for v in box]; self.res = res; x0, y0, x1, y1 = self.box
        self.nx, self.ny = int(round((x1 - x0) / res)), int(round((y1 - y0) / res)); self.shape = (self.ny, self.nx)
        self.x = x0 + (np.arange(self.nx) + .5) * res; self.y = y1 - (np.arange(self.ny) + .5) * res

    def rc(self, x, y): return np.floor((self.box[3] - np.asarray(y)) / self.res).astype(int), np.floor((np.asarray(x) - self.box[0]) / self.res).astype(int)
    def inside(self, r, c): return (r >= 0) & (r < self.ny) & (c >= 0) & (c < self.nx)

    def take(self, a, box, res, fill=0, south_up=False):
        """Nearest cell of another grid a (box, res) at our cell centres."""
        if south_up: a = a[::-1]
        r = np.floor((box[3] - self.y) / res).astype(int); c = np.floor((self.x - box[0]) / res).astype(int)
        out = a[np.clip(r, 0, a.shape[0] - 1)][:, np.clip(c, 0, a.shape[1] - 1)].copy()
        out[(r < 0) | (r >= a.shape[0])] = fill; out[:, (c < 0) | (c >= a.shape[1])] = fill; return out


def domain(name): d = CFG['domains'][name]; return Grid(d['run']), d


def segments():
    """Every road of the network: [(x, y) per part] in EPSG:26986, and its name, town, class, traffic. Footpaths are left out."""
    from pyproj import Transformer
    S = json.loads((ROOT / 'docs/graph_segments.json').read_text()); foot = {r['id'] for r in json.loads((ROOT / 'docs/proto/curbs/nonroad.json').read_text())['rows']}
    parts, n = [], []
    for s, g in enumerate(S['geo']):
        if s in foot: continue
        for p in (g if isinstance(g[0], list) else [g]):
            a = np.array(p, float); parts.append((np.cumsum(a[0::2]) / 1e5, np.cumsum(a[1::2]) / 1e5)); n.append(s)
    k = np.cumsum([0] + [len(p[0]) for p in parts]); X, Y = Transformer.from_crs(4326, 26986, always_xy=True).transform(np.concatenate([p[0] for p in parts]), np.concatenate([p[1] for p in parts]))
    return [(n[i], np.asarray(X[k[i]:k[i + 1]]), np.asarray(Y[k[i]:k[i + 1]])) for i in range(len(parts))], S['props'], len(foot)


def walk(x, y, step):
    """Points every step metres along a line, ends included."""
    d = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(y)))]
    if d[-1] == 0: return x[:1], y[:1], d[:1]
    t = np.linspace(0, d[-1], max(int(np.ceil(d[-1] / step)), 1) + 1); return np.interp(t, d, x), np.interp(t, d, y), t
