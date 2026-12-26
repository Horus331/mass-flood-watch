"""Water moving over the ground. Every square (10 m) keeps the shape of the fine lidar inside it (5 x 5 squares of 2 m), so a road crest, a street dip
and a brook channel all still work, at the cost of the coarse grid.

Equations: the simplified shallow-water form used by LISFLOOD-FP (Bates, Horritt & Fewtrell 2010), with the fine ground inside each square as in SFINCS
(van Ormondt et al. 2025): volume <-> water level from the 25 heights in a square; flow area and roughness from the 5 pairs of heights at each edge.
Sizes: fine ground z [ny*k, nx*k] in m, row 0 = south. Runoff in mm/h. Land outside (nan) is a wall; the outer edge lets water leave.
Each flow keeps 80 % of itself and takes 20 % from its two neighbours, which stops ripples (de Almeida et al. 2012). The time loop is in water.c.
"""
import ctypes, hashlib, os, subprocess
from pathlib import Path
import numpy as np


def _way(a, b):
    """a, b [..., k]: two neighbouring strips, the last of a touches the first of b."""
    up = np.maximum.accumulate(a[..., ::-1], -1)[..., ::-1]; dn = np.maximum.accumulate(b, -1)
    return np.maximum(np.take_along_axis(up, a.argmin(-1)[..., None], -1), np.take_along_axis(dn, b.argmin(-1)[..., None], -1))[..., 0]


def prepare(z, k=5, res=2.0, rough=.06):
    """Fine ground -> what the solver needs: the sorted heights in every square and the crest heights at every edge."""
    ny, nx = z.shape[0] // k, z.shape[1] // k; z = np.asarray(z[:ny * k, :nx * k], 'f4'); f = np.where(np.isfinite(z), z, 9999).astype('f4')
    s = np.sort(f.reshape(ny, k, nx, k).transpose(0, 2, 1, 3).reshape(ny, nx, k * k), 2)
    r = np.broadcast_to(np.asarray(rough, 'f4'), (ny, nx)).copy()
    # edge height of a strip = the highest point on the way from the lowest spot of one square to the lowest spot of the next
    a = f.reshape(ny * k, nx, k); zx = _way(a[:, :-1], a[:, 1:]).reshape(ny, k, nx - 1).transpose(0, 2, 1)
    b = f.reshape(ny, k, nx * k).transpose(0, 2, 1); zy = _way(b[:-1], b[1:]).reshape(ny - 1, nx, k)
    return dict(s=s, zx=np.sort(zx, 2).copy(), zy=np.sort(zy, 2).copy(), rough=r, k=k, res=res, dx=k * res)


def level(v, s, n):
    """Water level when v (m, averaged over the square) of water sits on heights s (sorted), and the wet share of the square. The slow, plain form, to check the quick one against."""
    need = v * n; c = np.cumsum(np.asarray(s[:n], float)); e = (need + c) / np.arange(1, n + 1); i = int(np.argmax(np.append(e[:-1] <= s[1:n], True))); return e[i], (i + 1) / n


def _engine():
    """water.c as a library, compiled once for this machine."""
    global _LIB
    if '_LIB' not in globals():
        src = Path(__file__).with_suffix('.c'); cpu = Path('/proc/cpuinfo').read_text().split('flags')[1][:4000] if Path('/proc/cpuinfo').exists() else ''; d = Path(os.environ.get('FLOOD_WORK', Path(__file__).resolve().parents[1] / 'work')); so = d / f'water_{hashlib.sha256(src.read_bytes() + cpu.split(chr(10))[0].encode()).hexdigest()[:12]}.so'
        if not so.exists():
            d.mkdir(parents=True, exist_ok=True); t = so.with_suffix(f'.{os.getpid()}'); subprocess.run(['gcc', '-O3', '-march=native', '-ffast-math', '-fopenmp', '-shared', '-fPIC', '-o', str(t), str(src), '-lm'], check=True); os.replace(t, so)
        _LIB = ctypes.CDLL(str(so)); _LIB.run.restype = ctypes.c_long
    return _LIB


def run(grid, rain, hours, *, sink=None, pipes=None, pipe_m3s=None, start=None, cfl=.45, open_edge=True, fast=99., counts=None):
    """rain [hour, y, x] mm/h. sink [y, x]: most a drain can take, mm/h. pipes: [[from y, from x, to y, to x], ...] with the most each can carry, m3/s, one number or one for every hour [hour, pipe]; they stop while the water at their end stands higher. Nothing may travel faster than `fast` m/s.
    -> dict: top (highest water level in every square, m), left (m of water at the end), taken (m by sinks), out_m3s (what all sinks took, hour by hour; counts [y, x]: the share of a sink that is counted there, all of it if not given), flow_m3s (what each square hands on in its highest hour), carried (m3 by each pipe), balance (error as a share of the water)."""
    s = grid['s']; ny, nx, n = s.shape; k = grid['k']; a = grid['dx'] ** 2; land = s[..., 0] < 9000; base = s[..., 0].astype(float)
    r = np.where(land[..., None], np.minimum(s - s[..., :1], 9999), 0).astype('f4'); c = np.cumsum(r, 2, dtype=float).astype('f4')      # heights above the lowest one: 4 bytes are enough then
    def crest(z):
        o = np.zeros((ny, nx, k), 'f4'); b = np.full((ny, nx), 9999.); y, x = z.shape[:2]; b[:y, :x] = z[..., 0]; o[:y, :x] = z - z[..., :1]; return b, o
    bx, zx = crest(grid['zx']); by, zy = crest(grid['zy']); V = np.zeros((ny, nx)) if start is None else np.array(start, float); V0 = V.sum(); top = np.where(land, base, -9999.); taken = np.zeros((ny, nx))
    rain = np.ascontiguousarray(rain, 'f4'); sink = np.zeros((ny, nx), 'f4') if sink is None else np.ascontiguousarray(sink, 'f4'); P = np.asarray(pipes if pipes is not None else [], np.int64).reshape(-1, 4); cap = np.ascontiguousarray(np.asarray(pipe_m3s if len(P) else [], float).reshape(-1, max(len(P), 1))); carried = np.zeros(len(P)); counts = np.ones((ny, nx), 'f4') if counts is None else np.ascontiguousarray(counts, 'f4'); by_hour = np.zeros(max(int(np.ceil(hours)), len(rain), 1))
    first = np.where(land.any(1), land.argmax(1), nx).astype('i4'); last = np.where(land.any(1), nx - 1 - land[:, ::-1].argmax(1), -1).astype('i4'); gone = ctypes.c_double(); flow = np.zeros((ny, nx)); rough = np.ascontiguousarray(grid['rough'], 'f4')
    if land.any():
        A = lambda q: q.ctypes.data_as(ctypes.c_void_p); I, D = ctypes.c_long, ctypes.c_double
        steps = _engine().run(I(ny), I(nx), I(n), I(k), *map(A, (r, c, base, bx, by, zx, zy, rough, first, last, V, top, taken)), I(len(rain)), A(rain), A(sink), I(len(P)), A(np.ascontiguousarray(P[:, 0] * nx + P[:, 1])), A(np.ascontiguousarray(P[:, 2] * nx + P[:, 3])), I(len(cap)), A(cap), A(carried), D(hours), D(grid['res']), D(cfl), D(fast), I(int(open_edge)), A(counts), A(by_hour), A(flow), ctypes.byref(gone))
    else: steps = 0
    h = np.minimum(np.maximum(hours - np.arange(len(rain)), 0), 1.); h[-1] += max(hours - len(rain), 0); fell = float((rain * h[:, None, None]).sum(0)[land].sum()) * a / 1e3 + V0 * a
    return dict(top=top, left=V, taken=taken, out_m3s=by_hour / 3600, flow_m3s=flow, carried=carried, gone=gone.value, steps=steps, fell=fell, balance=(fell - V.sum() * a - taken.sum() * a - gone.value) / max(fell, 1e-9))
