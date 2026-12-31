"""RIVER_BASE1 step 0 (docs/proto/calib/PREREG_RIVER_BASE1.md): count the cells whose start water LF_BASEFLOW_WATER=0 removes, split by
drainage area, from two finished zero-rain runs of the same box that differ only in that setting (START_POOL1 arms 1 and 1b).  No model run.

    python proto/river_base1.py turing <NAME>      # on Turing: results/<NAME>/river_base1.json (reads $LF_WORK run folders and channels30)
    python proto/river_base1.py selftest
"""
import gzip, json, os, sys
import numpy as np

ARMS = dict(with_water='run_ev20150531_proto_start_pool1_arm1', without='run_ev20150531_proto_start_pool1_arm1b')


def read_asc(p):
    if not os.path.exists(p) and os.path.exists(p + '.gz'): p = p + '.gz'
    op = gzip.open if p.endswith('.gz') else open
    with op(p, 'rt') as f: lines = f.read().splitlines()
    hdr = {}; i = 0
    while i < len(lines) and lines[i].split() and lines[i].split()[0].lower() in ('ncols', 'nrows', 'xllcorner', 'yllcorner', 'cellsize', 'nodata_value'):
        k, v = lines[i].split()[:2]; hdr[k.lower()] = float(v); i += 1
    a = np.array([[float(x) for x in l.split()] for l in lines[i:] if l.strip()], np.float32)
    if 'nodata_value' in hdr: a[a == hdr['nodata_value']] = np.nan
    return a, hdr


def water_masks(x0, y1, nx, ny, res, path=None):
    """docs/water.json 'lakes' and 'areas' polygons rasterised on the run grid (Amendment 1): returns (lake, areas) bool arrays."""
    from pyproj import Transformer
    W = json.load(open(path or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'docs', 'water.json')))
    from matplotlib.path import Path
    OX, OY, Q = -73.6, 41.1, 100000.0; tr = Transformer.from_crs(4326, 26986, always_xy=True); out = []
    for k in ('lakes', 'areas'):
        M = np.zeros((ny, nx), bool)
        for a in W.get(k, []):
            if len(a) < 6: continue
            v = np.asarray(a, np.int64); x, y = tr.transform(OX + np.cumsum(v[0::2]) / Q, OY + np.cumsum(v[1::2]) / Q); x, y = np.asarray(x), np.asarray(y)
            c0, c1 = max(0, int((x.min() - x0) // res)), min(nx, int((x.max() - x0) // res) + 1)
            r0, r1 = max(0, int((y1 - y.max()) // res)), min(ny, int((y1 - y.min()) // res) + 1)
            if c0 >= c1 or r0 >= r1: continue
            cc, rr = np.meshgrid(np.arange(c0, c1), np.arange(r0, r1))
            inside = Path(np.c_[x, y]).contains_points(np.c_[x0 + (cc.ravel() + 0.5) * res, y1 - (rr.ravel() + 0.5) * res]).reshape(cc.shape)
            M[r0:r1, c0:c1] ^= inside      # even-odd: a ring inside a ring (an island) toggles back, as the map draws it
        out.append(M)
    return out


def split4(st1, st0, area, lake, areas, res):
    """Amendment 1: (a) in a lake polygon, (b) in a river-area polygon not (a), (c) over 50 km2 outside both, (d) the rest; cells and m3."""
    s1 = np.nan_to_num(st1); rem = (s1 > 0) & (np.nan_to_num(st0) <= 0)
    a = rem & lake; b = rem & areas & ~lake; c = rem & ~lake & ~areas & (area > 50); d = rem & ~a & ~b & ~c
    return {k: dict(cells=int(m.sum()), m3=round(float(s1[m].sum() * res * res), 0), mean_start_m=round(float(s1[m].mean()), 3) if m.any() else None)
            for k, m in (('a_lake', a), ('b_river_area', b), ('c_channel_over_50km2', c), ('d_rest', d))}


def split(st1, st0, area, width, res):
    """Cells with start water in the 'with' arm and none in the 'without' arm, by drainage area and by modelled channel width."""
    rem = (np.nan_to_num(st1) > 0) & (np.nan_to_num(st0) <= 0)
    big = rem & (area > 50); small = rem & ~(area > 50)
    return dict(removed=int(rem.sum()), area_over_50km2=int(big.sum()), area_50km2_or_less=int(small.sum()),
                of_which_wider_than_cell=int((small & (width > res)).sum()), channel_cells_with_water=int((np.nan_to_num(st1) > 0).sum()),
                removed_volume_m3=round(float(np.nan_to_num(st1)[rem].sum() * res * res), 0),
                removed_volume_over_50km2_m3=round(float(np.nan_to_num(st1)[big].sum() * res * res), 0))


ROADS20 = [297, 300, 302, 13823, 15393, 15405, 16329, 20776, 27813, 28034, 30342, 33711, 45459, 45501, 45502, 46341, 46350, 46356, 52428, 52497]


def road_lines(ids, path=None):
    """network.json lines (cumulative lon/lat steps / 1e5) -> {id: [(x, y) arrays in EPSG:26986], one per piece}.  ROAD_LINES1 (31 Dec):
    an id can have many pieces (26,374 of 45,148 roads); all are kept (the first version kept only the last piece of each id)."""
    from pyproj import Transformer
    N = json.load(open(path or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'docs', 'site', 'data', 'forecast_d3', 'network.json')))
    tr = Transformer.from_crs(4326, 26986, always_xy=True); want = set(ids); out = {}
    for sid, g in zip(N['id'], N['g']):
        if int(sid) not in want: continue
        v = np.asarray(g, np.int64); x, y = tr.transform(np.cumsum(v[0::2]) / 1e5, np.cumsum(v[1::2]) / 1e5)
        out.setdefault(int(sid), []).append((np.atleast_1d(x), np.atleast_1d(y)))
    return out


def dist_to_pieces(px, py, pieces):
    """ROAD_LINES1: the smallest distance over all pieces; the end of one piece is never joined to the start of the next."""
    return np.min([dist_to_line(px, py, lx, ly) for lx, ly in pieces], axis=0)


def bbox(pieces):
    return (min(lx.min() for lx, _ in pieces), min(ly.min() for _, ly in pieces), max(lx.max() for lx, _ in pieces), max(ly.max() for _, ly in pieces))


def dist_to_line(px, py, lx, ly):
    if len(lx) == 1: return np.hypot(px - lx[0], py - ly[0])
    d = np.full(px.shape, np.inf)
    for i in range(len(lx) - 1):
        ax, ay, bx, by = lx[i], ly[i], lx[i + 1], ly[i + 1]; dx, dy = bx - ax, by - ay; L2 = dx * dx + dy * dy
        t = np.clip(((px - ax) * dx + (py - ay) * dy) / L2, 0, 1) if L2 > 0 else 0.0
        d = np.minimum(d, np.hypot(ax + t * dx - px, ay + t * dy - py))
    return d


def per_road(st1, st0, area, lake, areas, x0, y1, res, lines, r_m=100.0):
    """Amendment 2 (i): per road, removed start water within r_m by class a-d ((d) split at 5 km2) and the largest start depth there."""
    s1 = np.nan_to_num(st1); rem = (s1 > 0) & (np.nan_to_num(st0) <= 0)
    cls = np.full(rem.shape, '', object); cls[rem & lake] = 'a'; cls[rem & areas & ~lake] = 'b'
    cls[rem & ~lake & ~areas & (area > 50)] = 'c'; cls[rem & (cls == '') & (area > 5)] = 'd_over_5km2'; cls[rem & (cls == '')] = 'd_5km2_or_less'
    out = {}
    for sid, pcs in lines.items():
        if isinstance(pcs, tuple): pcs = [pcs]
        bx0, by0, bx1, by1 = bbox(pcs)
        c0, c1 = max(0, int((bx0 - r_m - x0) // res)), int((bx1 + r_m - x0) // res) + 1
        r0, r1 = max(0, int((y1 - by1 - r_m) // res)), int((y1 - by0 + r_m) // res) + 1
        rr, cc = np.meshgrid(np.arange(r0, min(r1, rem.shape[0])), np.arange(c0, min(c1, rem.shape[1])), indexing='ij')
        if rr.size == 0: out[sid] = dict(outside_box=True); continue
        m = rem[rr, cc] & (dist_to_pieces(x0 + (cc + 0.5) * res, y1 - (rr + 0.5) * res, pcs) <= r_m)
        R = dict(max_start_m=round(float(s1[rr, cc][m].max()), 3) if m.any() else 0.0)
        for k in ('a', 'b', 'c', 'd_over_5km2', 'd_5km2_or_less'):
            q = m & (cls[rr, cc] == k); R[k] = dict(cells=int(q.sum()), m3=round(float(s1[rr, cc][q].sum() * res * res), 0))
        out[sid] = R
    return out


def turing(name):
    from huggingface_hub import hf_hub_download
    W = os.environ['LF_WORK']; REPO = 'mohabeldokla/mass-flood-watch-tiles'; TOK = os.environ.get('HF_TOKEN')
    st1, h = read_asc(os.path.join(W, ARMS['with_water'], 'start.wd')); st0, _ = read_asc(os.path.join(W, ARMS['without'], 'start.wd'))
    D = np.load(hf_hub_download(REPO, 'data/channels30/channels30.npz', repo_type='dataset', token=TOK))
    M = json.load(open(hf_hub_download(REPO, 'data/channels30/channels30_meta.json', repo_type='dataset', token=TOK)))
    res = h['cellsize']; ny, nx = st1.shape; x0, y0 = h['xllcorner'], h['yllcorner']; y1 = y0 + ny * res
    sx0, sy0, sx1, sy1 = M['box']; sres = M['res_m']
    rr = np.clip(((sy1 - (y1 - (np.arange(ny) + 0.5) * res)) / sres).astype(int), 0, M['shape'][0] - 1)
    cc = np.clip(((x0 + (np.arange(nx) + 0.5) * res - sx0) / sres).astype(int), 0, M['shape'][1] - 1)
    area = D['area'][rr][:, cc].astype(np.float32); width = D['width'][rr][:, cc].astype(np.float32)
    out = dict(rule='RIVER_BASE1 step 0 (proto/river_base1.py)', box=[x0, y0, x0 + nx * res, y1], res_m=res, arms=ARMS,
               lake_polygons='not used: no NHDPlus HR waterbody layer on this path; cells 50 km2 or less are lakes, ponds or wide-water buffers',
               **split(st1, st0, area, width, res))
    try:
        lake, areas = water_masks(x0, y1, nx, ny, res); out['amendment1'] = split4(st1, st0, area, lake, areas, res)
        out['amendment2_roads'] = per_road(st1, st0, area, lake, areas, x0, y1, res, road_lines(ROADS20))
        out['lake_polygons'] = 'docs/water.json lakes / areas (stand-in for NHDPlus HR waterbodies; Amendment 1)'
    except Exception as e: out['amendment1_error'] = repr(e)[:200]
    R = os.path.join('results', name); os.makedirs(R, exist_ok=True); json.dump(out, open(os.path.join(R, 'river_base1.json'), 'w'), indent=1)
    print(json.dumps(out))


def selftest():
    st1 = np.array([[0.3, 0.3, 0], [0.2, 0.1, 0]], np.float32); st0 = np.array([[0, 0.3, 0], [0, 0.1, 0]], np.float32)
    area = np.array([[60, 60, 0], [10, 10, 0]], np.float32); width = np.array([[30, 30, 0], [25, 5, 0]], np.float32)
    s = split(st1, st0, area, width, 20.0)
    assert s['removed'] == 2 and s['area_over_50km2'] == 1 and s['area_50km2_or_less'] == 1 and s['of_which_wider_than_cell'] == 1, s
    assert s['channel_cells_with_water'] == 4 and s['removed_volume_m3'] == round(0.5 * 400, 0), s
    q = split4(st1, st0, area, np.array([[1, 0, 0], [0, 0, 0]], bool), np.zeros((2, 3), bool), 20.0)
    assert q['a_lake']['cells'] == 1 and q['d_rest']['cells'] == 1 and q['c_channel_over_50km2']['cells'] == 0, q
    st1b = np.zeros((10, 10), np.float32); st1b[5, 5] = 0.3; st1b[0, 0] = 0.3; st0b = np.zeros((10, 10), np.float32)
    ar = np.full((10, 10), 3.0, np.float32); z = np.zeros((10, 10), bool)
    pr = per_road(st1b, st0b, ar, z, z, 0.0, 200.0, 20.0, {1: (np.array([90.0, 130.0]), np.array([90.0, 90.0]))}, r_m=30.0)
    assert pr[1]['d_5km2_or_less']['cells'] == 1 and pr[1]['max_start_m'] == 0.3, pr
    two = per_road(st1b, st0b, ar, z, z, 0.0, 200.0, 20.0, {1: [(np.array([90.0, 130.0]), np.array([90.0, 90.0])), (np.array([0.0, 20.0]), np.array([190.0, 190.0]))]}, r_m=30.0)
    assert two[1]['d_5km2_or_less']['cells'] == 2, two                       # ROAD_LINES1: both pieces count
    gap = dist_to_pieces(np.array([60.0]), np.array([140.0]), [(np.array([0.0, 20.0]), np.array([190.0, 190.0])), (np.array([90.0, 130.0]), np.array([90.0, 90.0]))])
    assert abs(gap[0] - min(np.hypot(40, 50), np.hypot(30, 50))) < 1e-6, gap   # no segment joins one piece's end to the next one's start
    print('selftest ok')


if __name__ == '__main__':
    turing(sys.argv[2]) if sys.argv[1] == 'turing' else selftest()
