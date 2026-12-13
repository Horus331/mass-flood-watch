"""Curbs as low walls at the road edge (opt-in LF_CURBS=1; docs/proto/curbs/PREREG_CURBS1.md). Fine grids only (RES <= 1 m).

Source: MassDOT Road Inventory `Curb` (0 none, 1 left side, 2 right side, 3 both sides; left/right of the line's own direction),
docs/proto/curbs/road_inventory_d3.json.gz. The paved half width is Surface_Wd (feet) x 0.3048 / 2.

Step (a) (docs/proto/curbs/RESULT_LIDAR.md) found that about 70 % of road edges already carry a rise of 0.10 m or more in the lidar,
curbed or not. So a curb is added only where the Road Inventory says curb AND the lidar shows no such ridge, decided on stretches of
STRETCH m along the road side. There the cells along the paved edge are raised to the road surface + h (never lowered). Road pieces stop
END_GAP m short of their ends, so intersections stay open. Cells in `keep` (channels, open water, crossing notches) are never raised.
Driveway cuts are not known and are not left open (a stated limit of PREREG_CURBS1).
"""
import gzip, json
import numpy as np

END_GAP, STRETCH, WIN_IN, WIN_OUT = 12.0, 5.0, 2.0, 4.0


def _stations(P, step, gap):
    seg = np.diff(P, axis=0); L = np.hypot(seg[:, 0], seg[:, 1]); cum = np.concatenate([[0], np.cumsum(L)]); tot = cum[-1]
    for s in np.arange(gap, tot - gap + 1e-9, step):
        i = min(np.searchsorted(cum, s, side='right') - 1, len(L) - 1)
        if L[i] > 0: t = seg[i] / L[i]; yield P[i] + t * (s - cum[i]), t


def burn(Z, roads, BOX, RES, keep, h=0.15, ridge=0.10):
    """Returns (Z, mask of raised cells, info)."""
    x0, y0, x1, y1 = BOX; ny, nx = Z.shape
    def rc(x, y): return np.floor((y1 - y) / RES).astype(int), np.floor((x - x0) / RES).astype(int)
    def zat(x, y):
        r, c = rc(x, y); ok = (r >= 0) & (r < ny) & (c >= 0) & (c < nx); o = np.full(np.shape(x), np.nan); o[ok] = Z[r[ok], c[ok]]; return o
    Znew = Z.copy(); M = np.zeros((ny, nx), bool); n_side = n_skip = n_out = 0; lifts = []
    for f in roads.get('features', []):
        a = f['a']; cl = a.get('Curb'); w = a.get('Surface_Wd') or 0
        sides = {1: (1,), 2: (-1,), 3: (1, -1)}.get(cl)
        if not sides or w <= 0: continue
        half = w * 0.3048 / 2
        for part in f['p']:
            P = np.asarray(part, float)
            if len(P) < 2 or P[:, 0].max() < x0 or P[:, 0].min() > x1 or P[:, 1].max() < y0 or P[:, 1].min() > y1: continue
            for p, t in _stations(P, STRETCH, END_GAP + STRETCH / 2):
                for sg in sides:
                    n = np.array([-t[1], t[0]]) * sg; n_side += 1
                    o = np.arange(half - WIN_IN, half + WIN_OUT + 1e-9, RES / 2); z = zat(p[0] + n[0] * o, p[1] + n[1] * o)
                    road = z[o <= half - 0.5]; edge = z[o >= half - 0.5]
                    if np.isnan(z).mean() > 0.2 or not np.isfinite(road).any(): n_out += 1; continue
                    zr = float(np.nanmedian(road))
                    if np.nanmax(edge) - zr >= ridge: n_skip += 1; continue      # the lidar already holds a ridge here
                    lvl = zr + h
                    for s in np.arange(-STRETCH / 2, STRETCH / 2 + 1e-9, RES / 2):   # the wall line along the paved edge, half-cell steps
                        q = p + t * s + n * half; r, c = rc(q[0], q[1])
                        if 0 <= r < ny and 0 <= c < nx and not keep[r, c] and Znew[r, c] < lvl:
                            lifts.append(lvl - Znew[r, c]); Znew[r, c] = lvl; M[r, c] = True
    info = dict(sides=n_side, skipped_ridge=n_skip, skipped_nodata=n_out, walled=n_side - n_skip - n_out, cells=int(M.sum()), h_m=h, ridge_m=ridge,
                mean_lift_m=round(float(np.mean(lifts)), 3) if lifts else 0.0)
    return Znew.astype(np.float32), M, info


def load(path):
    return json.load(gzip.open(path) if path.endswith('.gz') else open(path))


def selftest():
    """Flat road 10 m wide, no lidar ridge: a curbed road gets a 0.15 m wall on both edges, the no-curb road none; a road with a 0.2 m
    lidar ridge gets none; a channel cell under the wall stays as it is."""
    RES = 1.0; Z = np.zeros((100, 100), np.float32); box = (0, 0, 100, 100); keep = np.zeros_like(Z, bool); keep[50, 55] = True
    f = lambda c, x: dict(a=dict(Curb=c, Surface_Wd=10 / 0.3048), p=[[[x, 0.0], [x, 100.0]]])
    Z2, M, info = burn(Z, dict(features=[f(3, 30)]), box, RES, keep)
    cols = sorted(set(np.where(M)[1]))
    assert cols == [25, 35] and abs(float(Z2[M].max()) - 0.15) < 1e-6 and info['walled'] == info['sides'] > 0, (cols, info)
    rows = np.where(M[:, 25])[0]; assert rows.min() <= 13 and rows.max() >= 86 and len(rows) == rows.max() - rows.min() + 1, rows
    _, M0, _ = burn(Z, dict(features=[f(0, 30)]), box, RES, keep); assert not M0.any()
    Zr = Z.copy(); Zr[:, 36:40] = 0.2; _, M1, i1 = burn(Zr, dict(features=[f(2, 30)]), box, RES, keep)    # right of a northward line = east
    assert not M1.any() and i1['skipped_ridge'] == i1['sides'], i1
    _, Mk, _ = burn(Z, dict(features=[f(1, 60)]), box, RES, keep)                                        # left of northward = west, x = 55
    assert not Mk[50, 55] and Mk[49, 55], 'keep cell raised'
    return [f"curb walls: {info['cells']} cells on a 100 m street, none on a no-curb street or where the lidar ridge is 0.2 m"]


if __name__ == '__main__':
    print(selftest())
