"""Design storms from NOAA Atlas 14 (docs/proto/design/PREREG_DESIGN1.md): hourly rain grids for a T-year, 24-hour storm.

Depths come only from the repo's Atlas 14 grids (data/atlas14/na14_d3_pds.npz: partial-duration depths at 1, 2, 3, 6, 12 and 24 h,
mm, 30" grid). Hyetograph: alternating block method (Chow, Maidment and Mays 1988, Applied Hydrology, sec. 14.4), cell by cell: the
cumulative depth for every whole hour 1..24 is interpolated log-log between the Atlas 14 durations, the hourly increments are ranked, the
largest goes to hour 12 and the rest alternate right and left of it. Point depths, no areal reduction (the run ranks roads, it does not
forecast a real storm). After the 24 rain hours, dry drain-down hours to the run length.

    python sim/colab/lf_design.py selftest
"""
import math, os, sys
import numpy as np
DURS = [(1, '60m'), (2, '02h'), (3, '03h'), (6, '06h'), (12, '12h'), (24, '24h')]
NPZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'atlas14', 'na14_d3_pds.npz')


def cumulative(dd):
    """dd: depths (mm) at the 6 Atlas 14 durations -> cumulative depth at hours 0..24 (log-log interpolation)."""
    h = np.array([d for d, _ in DURS], float); v = np.asarray(dd, float)
    out = [0.0]
    for k in range(1, 25):
        out.append(float(np.exp(np.interp(math.log(k), np.log(h), np.log(v)))))
    return np.maximum.accumulate(np.array(out))


def alternating(inc):
    """Hourly increments -> alternating-block order, largest at index 11 (hour 12)."""
    order = np.argsort(-np.asarray(inc), kind='stable'); out = np.zeros(len(inc)); c = 11; pos = [c]
    for i in range(1, len(inc)):
        pos.append(c + (i + 1) // 2 if i % 2 else c - i // 2)
    for p, j in zip(pos, order): out[p] = inc[j]
    return out


def hyetograph(dd):
    return alternating(np.diff(cumulative(dd)))


def design_rain(T, lat_c, lon_c, hours, npz=NPZ, log=print):
    """List of `hours` (ny, nx) float32 hourly rain grids: T-year 24-h Atlas 14 storm at each model cell (nearest Atlas 14 cell), then dry."""
    Z = np.load(npz); cs = float(Z['cellsize_deg']); lon0 = float(Z['lon0']); lat_top = float(Z['lat_top'])
    G = np.stack([Z[f'p{int(T)}yr_{k}'] for _, k in DURS])           # (6, ar, ac)
    ar, ac = G.shape[1:]
    ri = np.clip(((lat_top - np.asarray(lat_c)) / cs).astype(int), 0, ar - 1); ci = np.clip(((np.asarray(lon_c) - lon0) / cs).astype(int), 0, ac - 1)
    cells = {}
    ny, nx = len(ri), len(ci); R = np.zeros((max(hours, 24), ny, nx), np.float32)
    for a in np.unique(ri):
        rows = np.nonzero(ri == a)[0]
        for b in np.unique(ci):
            cols = np.nonzero(ci == b)[0]
            key = (int(a), int(b))
            if key not in cells:
                dd = G[:, a, b]
                if not np.all(np.isfinite(dd)): dd = np.nanmean(G.reshape(6, -1), axis=1)
                cells[key] = hyetograph(dd).astype(np.float32)
            R[:24, rows[0]:rows[-1] + 1, cols[0]:cols[-1] + 1] = cells[key][:, None, None]
    log(f'design storm: Atlas 14 {T}-yr 24-h, alternating block, {len(cells)} Atlas 14 cells, '
        f'24-h total {R[:24].sum(0).min():.0f}-{R[:24].sum(0).max():.0f} mm, peak hour {R.max():.0f} mm, {max(hours, 24) - 24} dry hours')
    return [R[k] for k in range(hours)]


def selftest():
    dd = [40, 50, 57, 70, 85, 100]
    c = cumulative(dd); assert abs(c[1] - 40) < 1e-6 and abs(c[24] - 100) < 1e-6 and abs(c[6] - 70) < 1e-6 and np.all(np.diff(c) >= 0)
    hy = hyetograph(dd); assert abs(hy.sum() - 100) < 1e-6 and int(np.argmax(hy)) == 11 and abs(hy[11] - 40) < 1e-6
    assert hy[12] >= hy[10] >= hy[13] >= hy[9]            # next largest right, then left, alternating
    if os.path.exists(NPZ):
        R = design_rain(100, np.linspace(42.45, 42.40, 5), np.linspace(-71.85, -71.80, 4), 36, log=lambda *a: None)
        tot = np.stack(R).sum(0); assert len(R) == 36 and np.all(np.stack(R)[24:] == 0) and 150 < tot.min() and tot.max() < 220, tot
    print('selftest ok')


if __name__ == '__main__':
    selftest() if sys.argv[1:] == ['selftest'] else None
