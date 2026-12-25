"""Water moving over the ground. Every square (10 m) keeps the shape of the fine lidar inside it (5 x 5 squares of 2 m), so a road crest, a street dip
and a brook channel all still work, at the cost of the coarse grid.

Equations: the simplified shallow-water form used by LISFLOOD-FP (Bates, Horritt & Fewtrell 2010), with the fine ground inside each square as in SFINCS
(van Ormondt et al. 2025): volume <-> water level from the 25 heights in a square; flow area and roughness from the 5 pairs of heights at each edge.
Sizes: fine ground z [ny*k, nx*k] in m, row 0 = south. Runoff in mm/h. Land outside (nan) is a wall; the outer edge lets water leave.
"""
import numpy as np, numba as nb

G = 9.81
SM = .8   # each flow keeps 80 % of itself and takes 20 % from its two neighbours: stops ripples (de Almeida et al. 2012)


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


@nb.njit(fastmath=True, inline='always', cache=True)
def level(v, s, n):
    """Water level when v (m, averaged over the square) of water sits on heights s (sorted), and the wet share of the square."""
    need = v * n; tot = 0.
    for i in range(n):
        tot += s[i]; e = (need + tot) / (i + 1)
        if i == n - 1 or e <= s[i + 1]: return e, (i + 1) / n
    return e, 1.


@nb.njit(fastmath=True, inline='always', cache=True)
def edge(Q, ea, eb, z, n, res, dx, rough, dt, w, fast):
    """New flow over one edge, from its old flow, the two levels and the crest heights of its strips. w: wet share of the drier square (0.15 at least).
    Nothing may travel faster than `fast` (m/s): on the few edges in a thousand where it would, the push or the flow is held back, so they do not slow the whole run.
    -> flow, the fastest signal over this edge (m/s): a wave, or a rise in level running downhill"""
    top = max(ea, eb); A = 0.; K = 0.; wet = 0
    for i in range(n):
        h = top - z[i]
        if h <= 1e-4: break
        A += h; K += h * np.cbrt(h * h); wet += 1
    if A <= 0.: return 0., 0.
    A *= res; K *= res / rough; h = A / (n * res); wave = np.sqrt(G * h / w); g = G * min(1., (fast / wave) ** 2); q = (Q - g * A * dt * (eb - ea) / dx) / (1. + g * A * dt * abs(Q) / (K * K)); lim = A * np.sqrt(G * h); q = min(max(q, -lim), lim); c = 1.67 * abs(q) / A * wet / n / w
    if c > fast: q *= fast / c; c = fast
    return q, max(min(wave, fast), c)


@nb.njit(fastmath=True, cache=True)
def _rowx(y, Q, O, E, W, z, k, res, dx, rough, dt, fast):
    """New flows between neighbours in one row. -> the fastest signal, m/s, which sets the next time step"""
    m = 0.; nx = E.shape[1]
    for x in range(nx - 1):
        w = max(min(W[y, x], W[y, x + 1]), .15); q, c = edge(SM * O[y, x] + (1 - SM) * .5 * (O[y, max(x - 1, 0)] + O[y, min(x + 1, nx - 2)]), E[y, x], E[y, x + 1], z[y, x], k, res, dx, .5 * (rough[y, x] + rough[y, x + 1]), dt, w, fast)
        Q[y, x] = q; m = max(m, c)
    return m


@nb.njit(fastmath=True, cache=True)
def _rowy(y, Q, O, E, W, z, k, res, dx, rough, dt, fast):
    m = 0.; ny = E.shape[0]
    for x in range(E.shape[1]):
        w = max(min(W[y, x], W[y + 1, x]), .15); q, c = edge(SM * O[y, x] + (1 - SM) * .5 * (O[max(y - 1, 0), x] + O[min(y + 1, ny - 2), x]), E[y, x], E[y + 1, x], z[y, x], k, res, dx, .5 * (rough[y, x] + rough[y + 1, x]), dt, w, fast)
        Q[y, x] = q; m = max(m, c)
    return m


@nb.njit(fastmath=True, cache=True)
def _share(y, V, Qx, Qy, share, area, dt):
    """The part of the asked-for outflow a square can really give (1 = all)."""
    ny, nx = V.shape
    for x in range(nx):
        o = 0.
        if x < nx - 1 and Qx[y, x] > 0: o += Qx[y, x]
        if x > 0 and Qx[y, x - 1] < 0: o -= Qx[y, x - 1]
        if y < ny - 1 and Qy[y, x] > 0: o += Qy[y, x]
        if y > 0 and Qy[y - 1, x] < 0: o -= Qy[y - 1, x]
        share[y, x] = min(1., V[y, x] * area / (o * dt)) if o > 0 else 1.


@nb.njit(fastmath=True, cache=True)
def _update(y, V, E, W, Qx, Qy, s, rain, sink, dx, dt, top, taken, edge_open):
    """New water in one row. -> m3 that left over the outer edge"""
    ny, nx, n = s.shape; area = dx * dx; gone = 0.
    for x in range(nx):
        if s[y, x, 0] > 9000: continue
        d = 0.
        if x > 0: d += Qx[y, x - 1]
        if x < nx - 1: d -= Qx[y, x]
        if y > 0: d += Qy[y - 1, x]
        if y < ny - 1: d -= Qy[y, x]
        v = max(V[y, x] + d * dt / area, 0.) + rain[y, x] * dt / 3.6e6
        if sink[y, x] > 0: u = min(v, sink[y, x] * dt / 3.6e6); v -= u; taken[y, x] += u
        if edge_open and (x == 0 or y == 0 or x == nx - 1 or y == ny - 1):
            h = level(v, s[y, x], n)[0] - s[y, x, 0]; u = min(v, v * np.sqrt(G * max(h, 0.)) * .5 * dt / dx); v -= u; gone += u * area
        V[y, x] = v; e, W[y, x] = level(v, s[y, x], n); E[y, x] = e
        if e > top[y, x] and v > 1e-5: top[y, x] = e
    return gone


@nb.njit(parallel=True, fastmath=True, cache=True)
def _run(V, Qx, Qy, s, zx, zy, rough, res, dx, rain, sink, hours, cfl, top, taken, share, edge_open, pipes, cap_m3s, carried, by_hour, fast):
    """V: water in m averaged over the square. rain [hour, y, x] mm/h. sink [y, x]: most a drain can take, mm/h. -> (in, out by the outer edge, taken by drains), m3"""
    ny, nx, n2 = s.shape; k = zx.shape[2]; E = np.empty((ny, nx)); W = np.empty((ny, nx)); hx = np.zeros(ny); hy = np.zeros(ny); area = dx * dx; t = 0.; T = hours * 3600.; gone = 0.; steps = 0; cap = np.empty(ny); Ox = np.empty_like(Qx); Oy = np.empty_like(Qy)
    for y in nb.prange(ny):
        for x in range(nx): E[y, x], W[y, x] = level(V[y, x], s[y, x], n2)
    while t < T:
        hr = min(int(t / 3600.), rain.shape[0] - 1)
        dt = min(cfl * dx / max(hx.max(), hy.max(), .45), T - t, (int(t / 3600.) + 1) * 3600. - t + 1e-6); steps += 1
        Ox[:] = Qx; Oy[:] = Qy
        for y in nb.prange(ny): hx[y] = _rowx(y, Qx, Ox, E, W, zx, k, res, dx, rough, dt, fast)
        for y in nb.prange(ny - 1): hy[y] = _rowy(y, Qy, Oy, E, W, zy, k, res, dx, rough, dt, fast)
        # no square may give more than it holds
        for y in nb.prange(ny): _share(y, V, Qx, Qy, share, area, dt)
        for y in nb.prange(ny):
            for x in range(nx - 1): Qx[y, x] *= share[y, x] if Qx[y, x] > 0 else share[y, x + 1]
        for y in nb.prange(ny - 1):
            for x in range(nx): Qy[y, x] *= share[y, x] if Qy[y, x] > 0 else share[y + 1, x]
        for y in nb.prange(ny): cap[y] = _update(y, V, E, W, Qx, Qy, s, rain[hr], sink, dx, dt, top, taken, edge_open)
        for i in range(len(pipes)):   # street drains and culverts: water goes in at one square and comes out at another
            a, b, c, d = pipes[i]; u = min(V[a, b], cap_m3s[i] * dt / area)
            if u > 0: V[a, b] -= u; V[c, d] += u; carried[i] += u * area; E[a, b], W[a, b] = level(V[a, b], s[a, b], n2); E[c, d], W[c, d] = level(V[c, d], s[c, d], n2)
        gone += cap.sum(); t += dt; h = min(int(t / 3600.), len(by_hour))
        if h > hr: by_hour[hr] = taken.sum() * area
    return gone, steps


def run(grid, rain, hours, *, sink=None, pipes=None, pipe_m3s=None, start=None, cfl=.45, open_edge=True, fast=99.):
    """pipes: [[from y, from x, to y, to x], ...] with the most each can carry, m3/s.
    -> dict: top (highest water level in every square, m), left (m of water at the end), taken (m by sinks), out_m3s (what all sinks took, hour by hour), carried (m3 by each pipe), balance (error as a share of the water)."""
    s = grid['s']; ny, nx = s.shape[:2]; V = np.zeros((ny, nx)) if start is None else np.array(start, float); V0 = V.sum(); land = s[..., 0] < 9000
    Qx = np.zeros((ny, nx - 1)); Qy = np.zeros((ny - 1, nx)); top = np.where(land, s[..., 0], -9999.).astype(float); taken = np.zeros((ny, nx)); rain = np.ascontiguousarray(rain, dtype='f4')
    sink = np.zeros((ny, nx), 'f4') if sink is None else np.asarray(sink, 'f4'); a = grid['dx'] ** 2; by_hour = np.zeros(max(int(np.ceil(hours)), 1))
    P = np.asarray(pipes if pipes is not None else [], np.int64).reshape(-1, 4); carried = np.zeros(len(P))
    gone, steps = _run(V, Qx, Qy, s, grid['zx'], grid['zy'], grid['rough'], grid['res'], grid['dx'], rain, sink, float(hours), cfl, top, taken, np.ones((ny, nx)), open_edge, P, np.asarray(pipe_m3s if len(P) else [], float).reshape(-1), carried, by_hour, float(fast)); by_hour[-1] = taken.sum() * a
    h = np.minimum(np.maximum(hours - np.arange(rain.shape[0]), 0), 1.); h[-1] += max(hours - rain.shape[0], 0); fell = float((rain * h[:, None, None]).sum(0)[land].sum()) * a / 1e3 + V0 * a
    return dict(top=top, left=V, taken=taken, out_m3s=np.diff(np.maximum.accumulate(by_hour), prepend=0) / 3600, carried=carried, Qx=Qx, Qy=Qy, gone=gone, steps=steps, fell=fell, balance=(fell - V.sum() * a - taken.sum() * a - gone) / max(fell, 1e-9))
