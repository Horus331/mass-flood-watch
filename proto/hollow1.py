"""HOLLOW1 (docs/proto/hollow/PREREG_HOLLOW1.md): scored road segments in closed hollows deeper than the 4 m breaching cap. Reads only.

    python proto/hollow1.py run --out docs/proto/hollow      (GitHub Actions: needs HF_TOKEN for data/dem10)
    python proto/hollow1.py selftest
"""
import os, sys, json, math, argparse, gzip, csv
import numpy as np

REPO = 'mohabeldokla/mass-flood-watch-tiles'
RES = 20.0
FILL_MIN, ROAD_MIN, CAP, XING_M, RUNOFF_MM, RIVER_KM2 = 0.05, 0.30, 4.0, 50.0, 30.0, 5.0
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')


def seg_points(geo):
    """graph_segments geo: [x0, y0, dx, dy, ...] in 1e-5 degrees -> list of (lon, lat)."""
    pts = []
    for g in geo:
        x, y = g[0], g[1]; pts.append((x / 1e5, y / 1e5))
        for i in range(2, len(g) - 1, 2):
            x += g[i]; y += g[i + 1]; pts.append((x / 1e5, y / 1e5))
    return pts


def load_dem20(box):
    from huggingface_hub import hf_hub_download
    TOK = os.environ.get('HF_TOKEN'); T = 20000
    x0, y0, x1, y1 = box
    idx = json.load(open(hf_hub_download(REPO, 'data/dem10/index.json', repo_type='dataset', token=TOK)))
    nx10, ny10 = int((x1 - x0) / 10), int((y1 - y0) / 10)
    Z10 = np.full((ny10, nx10), np.nan, np.float32); n = 0
    for key, v in idx.items():
        if v['valid'] > 0 and v['x'] < x1 and v['x'] + T > x0 and v['y'] < y1 and v['y'] + T > y0:
            a = np.load(hf_hub_download(REPO, f'data/dem10/{key}.npy', repo_type='dataset', token=TOK)); n += 1
            c0 = int((v['x'] - x0) / 10); r0 = int((y1 - (v['y'] + T)) / 10)
            rs, cs = max(r0, 0), max(c0, 0); re_, ce = min(r0 + a.shape[0], ny10), min(c0 + a.shape[1], nx10)
            Z10[rs:re_, cs:ce] = a[rs - r0:re_ - r0, cs - c0:ce - c0]
    print(f'elevation: {n} tiles of 10 m', flush=True)
    ny, nx = ny10 // 2, nx10 // 2
    Z = np.nanmean(Z10[:ny * 2, :nx * 2].reshape(ny, 2, nx, 2), axis=(1, 3)).astype(np.float32)
    return Z


def notch(Z, xy, box, kw=2, nh=1):
    """open_crossings default (no LF_NOTCH_FIX path): 3x3 notch at each crossing cut to the lowest ground within kw cells."""
    x0, y0, x1, y1 = box; ny, nx = Z.shape; Z = Z.copy(); n = 0
    for xq, yq in xy:
        if not (x0 <= xq < x1 and y0 <= yq < y1): continue
        rq, cq = int((y1 - yq) // RES), int((xq - x0) // RES)
        win = Z[max(0, rq - kw):rq + kw + 1, max(0, cq - kw):cq + kw + 1]
        if not np.isfinite(win).any(): continue
        b = (slice(max(0, rq - nh), rq + nh + 1), slice(max(0, cq - nh), cq + nh + 1))
        Z[b] = np.fmin(Z[b], np.nanmin(win)); n += 1
    return Z, n


def fill(Z):
    """Depression fill by grayscale reconstruction; cells outside the data (NaN) are outlets."""
    from skimage.morphology import reconstruction
    lo = float(np.nanmin(Z)) - 1.0
    Zf = np.where(np.isfinite(Z), Z, lo).astype(np.float64)
    seed = np.full_like(Zf, Zf.max()); seed[0, :] = Zf[0, :]; seed[-1, :] = Zf[-1, :]; seed[:, 0] = Zf[:, 0]; seed[:, -1] = Zf[:, -1]
    nan = ~np.isfinite(Z); seed[nan] = lo
    F = reconstruction(seed, Zf, method='erosion')
    return Zf, F


def sink_labels(Zf):
    """Index of the pit each cell's steepest-descent path ends in (int32 pointer jumping)."""
    ny, nx = Zf.shape; nxt = np.arange(ny * nx, dtype=np.int64).reshape(ny, nx)
    pad = np.pad(Zf, 1, constant_values=np.inf); best = np.zeros(Zf.shape, np.float32)
    rr, cc = np.indices(Zf.shape)
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if not (dr or dc): continue
            s = (Zf - pad[1 + dr:1 + dr + ny, 1 + dc:1 + dc + nx]) / (math.sqrt(2) if dr and dc else 1.0)
            m = s > best; best[m] = s[m]; nxt[m] = ((rr + dr) * nx + (cc + dc))[m]
    del rr, cc, pad, best
    lab = nxt.ravel()
    for _ in range(64):
        n2 = lab[lab]
        if np.array_equal(n2, lab): break
        lab = n2
    return lab.reshape(Zf.shape)


def bathtub(zcells, V):
    lo, hi = float(zcells.min()), float(zcells.min()) + 50.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if float(np.clip(mid - zcells, 0, None).sum() * RES * RES) < V else (lo, mid)
    return lo


def analyse(Z, box, segs, xings_xy, log=print):
    """segs: {id: (name, town, [(x, y), ...])} in EPSG:26986. Returns (rows, summary)."""
    from scipy import ndimage
    x0, y0, x1, y1 = box; ny, nx = Z.shape
    Zn, nn = notch(Z, xings_xy, box); log(f'crossings notched: {nn}')
    Zf, F = fill(Zn); D = F - Zf; D[~np.isfinite(Zn)] = 0
    log(f'fill done: {(D > FILL_MIN).sum():,} cells filled by > {FILL_MIN} m')
    lab, nl = ndimage.label(D > FILL_MIN, structure=np.ones((3, 3)))
    floor = ndimage.minimum(Zf, lab, np.arange(1, nl + 1)); spill = ndimage.maximum(F, lab, np.arange(1, nl + 1))
    depth = spill - floor
    deep = set((np.nonzero(depth > CAP)[0] + 1).tolist())
    log(f'hollows: {nl:,}; deeper than {CAP} m: {len(deep):,}')
    from scipy.spatial import cKDTree
    XT = cKDTree(np.array(xings_xy)) if len(xings_xy) else None
    rows = []; hollow_cache = {}; sinks = None
    for sid, (name, town, pts) in segs.items():
        cells = {(int((y1 - y) // RES), int((x - x0) // RES)) for x, y in pts if x0 <= x < x1 and y0 <= y < y1}
        if not cells: continue
        r, c = min(cells, key=lambda t: Zf[t])
        L = int(lab[r, c])
        if L == 0 or L not in deep or D[r, c] < ROAD_MIN: continue
        P = np.array(pts)
        if XT is not None and np.isfinite(XT.query(P, k=1)[0]).any() and XT.query(P, k=1)[0].min() <= XING_M: continue
        if L not in hollow_cache:
            if sinks is None: sinks = sink_labels(Zn if np.isfinite(Zn).all() else Zf); log('drainage labels done')
            m = lab == L
            pits = np.unique(sinks[m]); catch = float(np.isin(sinks, pits).sum() * RES * RES)
            wl = bathtub(Zf[m], catch * RUNOFF_MM / 1000.0)
            hollow_cache[L] = dict(depth_m=round(float(depth[L - 1]), 2), area_m2=float(m.sum() * RES * RES), catch_km2=round(catch / 1e6, 3),
                                   spill_m=round(float(spill[L - 1]), 2), floor_m=round(float(floor[L - 1]), 2), level_30mm_m=round(wl, 2))
        h = hollow_cache[L]
        rows.append(dict(segment=int(sid), road=name, town=town, hollow=L, fill_at_road_m=round(float(D[r, c]), 2), hollow_depth_m=h['depth_m'],
                         hollow_area_ha=round(h['area_m2'] / 1e4, 1), drains_km2=h['catch_km2'], river_like=h['catch_km2'] > RIVER_KM2,
                         depth_30mm_runoff_m=round(max(h['level_30mm_m'] - float(Zf[r, c]), 0.0), 2), cx=round(float(np.mean(P[:, 0])), 1),
                         cy=round(float(np.mean(P[:, 1])), 1)))
    return rows, dict(hollows=nl, deep_hollows=len(deep), crossings_notched=nn)


def records(root, tf):
    """Written records for check (c): placed reports (frozen storms left out) and the town plans' repeat-flood roads."""
    F = set(json.load(open(os.path.join(root, 'docs/proto/events/FROZEN_FINAL.json')))['storms'])
    F = {s if isinstance(s, str) else s.get('storm') for s in F} if F else set()
    pts = []; nfrozen = 0
    for r in csv.DictReader(open(os.path.join(root, 'docs/proto/events/sites.csv'))):
        if r['storm'] in F: nfrozen += 1; continue
        if r['coord_quality'] not in ('exact', 'segment', 'approx') or not r['lon']: continue
        x, y = tf.transform(float(r['lon']), float(r['lat'])); pts.append((x, y))
    plans = set()
    for r in csv.DictReader(open(os.path.join(root, 'docs/proto/events/known_sites/townplans_recurring.csv'))):
        plans.add((norm(r['town']), norm(r['road'])))
    return pts, plans, nfrozen


def norm(s):
    s = (s or '').lower().strip()
    for a, b in ((' street', ' st'), (' road', ' rd'), (' avenue', ' ave'), (' drive', ' dr'), (' lane', ' ln'), ('.', '')):
        s = s.replace(a, b)
    return s


def cmd_run(a):
    from pyproj import Transformer
    tf = Transformer.from_crs(4326, 26986, always_xy=True)
    S = json.load(open(os.path.join(ROOT, 'docs/graph_segments.json'))); P = S['props']
    segs = {}
    for i, g in enumerate(S['geo']):
        ll = seg_points(g)
        if not ll: continue
        xs, ys = tf.transform([p[0] for p in ll], [p[1] for p in ll])
        segs[i] = (P['road'][i], P['town'][i], list(zip(xs, ys)))
    allx = np.concatenate([[p[0] for p in v[2]] for v in segs.values()]); ally = np.concatenate([[p[1] for p in v[2]] for v in segs.values()])
    box = [math.floor(allx.min() / 1000 - 3) * 1000, math.floor(ally.min() / 1000 - 3) * 1000, math.ceil(allx.max() / 1000 + 3) * 1000, math.ceil(ally.max() / 1000 + 3) * 1000]
    print('segments', len(segs), 'box', box, flush=True)
    X = json.load(open(os.path.join(ROOT, 'docs/network/crossings_all.json'))); C = X['columns']; il, ia = C.index('lon'), C.index('lat')
    xl = [(r[il], r[ia]) for r in X['rows'] if r[il] is not None]
    xx, yy = tf.transform([p[0] for p in xl], [p[1] for p in xl]); xy = list(zip(xx, yy))
    Z = load_dem20(box)
    rows, summ = analyse(Z, box, segs, xy)
    pts, plans, nfrozen = records(ROOT, tf)
    from scipy.spatial import cKDTree
    RT = cKDTree(np.array(pts))
    for r in rows:
        P_ = np.array(segs[r['segment']][2]); d = RT.query(P_, k=1)[0].min()
        r['report_within_100m'] = bool(d <= 100.0); r['in_town_plan'] = (norm(r['town']), norm(r['road'])) in plans
        r['written_record'] = r['report_within_100m'] or r['in_town_plan']
    ash = [r for r in rows if r['segment'] in (25330, 25331)]
    nr = len(rows); share = nr / len(segs); rec = sum(r['written_record'] for r in rows)
    nonriver = [r for r in rows if not r['river_like']]
    out = dict(prereg='docs/proto/hollow/PREREG_HOLLOW1.md', box=box, segments_scored=len(segs), **summ,
               listed=nr, listed_share=round(share, 5), listed_not_river_like=len(nonriver),
               check_a=dict(ash_street_listed=bool(ash), rows=ash),
               check_b=dict(share=round(share, 5), over_1pct=share > 0.01),
               check_c=dict(with_record=rec, share=round(rec / nr, 3) if nr else None, under_10pct=(rec / nr < 0.10) if nr else None,
                            nonriver_with_record=sum(r['written_record'] for r in nonriver)),
               check_d=dict(frozen_storm_rows_skipped=nfrozen, frozen_storms_read=0),
               towns=sorted({r['town'] for r in rows}))
    os.makedirs(a.out, exist_ok=True)
    json.dump(out, open(os.path.join(a.out, 'HOLLOW1.json'), 'w'), indent=1)
    with open(os.path.join(a.out, 'HOLLOW1.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]) if rows else ['segment']); w.writeheader()
        for r in sorted(rows, key=lambda r: -r['depth_30mm_runoff_m']): w.writerow(r)
    print(json.dumps({k: v for k, v in out.items() if k != 'towns'}, indent=1))
    try:
        picture(rows, segs, Z, box, a.out)
    except Exception as e:
        print('picture failed', repr(e))


def picture(rows, segs, Z, box, out):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    x0, y0, x1, y1 = box
    fig, ax = plt.subplots(1, 2, figsize=(14, 6.5))
    ax[0].imshow(Z[::5, ::5], cmap='terrain', extent=[x0, x1, y0, y1], alpha=0.6)
    for r in rows:
        col = 'tab:red' if r['written_record'] else ('tab:blue' if r['river_like'] else 'k')
        ax[0].plot(r['cx'], r['cy'], 'o', ms=3 + 2 * min(r['depth_30mm_runoff_m'], 3), color=col, alpha=0.8)
    ax[0].set_title('Roads in closed hollows deeper than 4 m (no crossing within 50 m)\nred: written flood record; blue: river-size drainage (>5 km2); black: neither')
    ax[0].set_xticks([]); ax[0].set_yticks([])
    d = np.array([r['depth_30mm_runoff_m'] for r in rows]) if rows else np.zeros(0)
    ax[1].hist([d[[not r['written_record'] for r in rows]], d[[r['written_record'] for r in rows]]], bins=np.arange(0, 5.25, 0.25),
               stacked=True, label=['no written record', 'written record'], color=['0.5', 'tab:red'])
    ax[1].set_xlabel('water on the road if 2-yr runoff (30 mm) pools in the hollow (m)'); ax[1].set_ylabel('road segments'); ax[1].legend()
    ax[1].set_title(f'{len(rows)} road segments listed')
    fig.tight_layout(); fig.savefig(os.path.join(out, 'HOLLOW1.png'), dpi=110)


def cmd_selftest(a):
    n = 300; yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    Z = (100 + 0.02 * xx).astype(np.float32)
    Z[100:140, 100:140] -= 6.0                                      # 6 m hollow
    Z[200:210, 200:210] -= 2.0                                      # 2 m hollow (under the cap)
    Z[50:60, 50:60] -= 6.0                                          # 6 m hollow with a crossing next to the road
    box = [0.0, 0.0, n * RES, n * RES]
    cxy = lambda r, c: ((c + 0.5) * RES, n * RES - (r + 0.5) * RES)
    segs = {1: ('Deep Rd', 'T', [cxy(120, 110), cxy(120, 125)]), 2: ('Shallow Rd', 'T', [cxy(205, 205)]), 3: ('Crossed Rd', 'T', [cxy(55, 55)]),
            4: ('High Rd', 'T', [cxy(10, 10)])}
    rows, s = analyse(Z, box, segs, [cxy(55, 57)], log=lambda *x: None)
    ids = [r['segment'] for r in rows]
    assert ids == [1], (ids, s)
    r = rows[0]; assert r['hollow_depth_m'] > 4.0 and abs(r['fill_at_road_m'] - 6.0) < 0.5, r
    # drainage: the hollow (1600 cells) collects its own rain plus some slope; 30 mm on >= 1600 cells of 400 m2 in a 6 m deep pit -> >= 0.03 m
    assert r['drains_km2'] >= 0.64 and r['depth_30mm_runoff_m'] >= 0.03, r
    assert norm('Ash Street') == 'ash st'
    pts = seg_points([[-7168667, 4241907, 56, -2, 1, 32]]); assert len(pts) == 3 and abs(pts[1][0] + 71.68611) < 1e-6, pts
    print('selftest ok', s)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('run'); p.add_argument('--out', default='docs/proto/hollow')
    sp.add_parser('selftest')
    a = ap.parse_args(); {'run': cmd_run, 'selftest': cmd_selftest}[a.cmd](a)
