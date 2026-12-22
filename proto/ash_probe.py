"""ASH1 probe (22 Dec 2026): where does the design-storm water on Ash Street, Clinton (segments 25330-25331) come from?

DESIGN3 check (a) failed: Ash Street stays at 0.9-1.2 m in the 2-year design storm with no start water on lake cells. This reads the
same 10 m elevation the model uses (HF data/dem10) in a 4 km window and answers, without touching any run:
  1. Is Ash Street in a closed hollow (a pit that water can only leave by filling up)? How deep, how big, where does it spill?
  2. How much ground drains into that hollow, and can 2-year design rain on that ground alone fill it to the model's depth?
  3. Is the hollow's floor below the Wachusett Reservoir's water surface (so reservoir water could reach it)?
  4. What is on the ground there (railway, bridges, culverts, water) per OpenStreetMap?
Outputs: docs/proto/design/ASH1.json and ASH1.png. Reads only; changes nothing.
"""
import os, json, heapq, argparse
import numpy as np

REPO = 'mohabeldokla/mass-flood-watch-tiles'
SEG = {25330: (184675.956, 907633.999), 25331: (184625.724, 907682.095)}
HALF = 2000.0


def load_dem(x0, y0, x1, y1):
    from huggingface_hub import hf_hub_download
    TOK = os.environ.get('HF_TOKEN'); T = 20000
    idx = json.load(open(hf_hub_download(REPO, 'data/dem10/index.json', repo_type='dataset', token=TOK)))
    nx, ny = int((x1 - x0) / 10), int((y1 - y0) / 10)
    Z = np.full((ny, nx), np.nan, np.float32)
    for key, v in idx.items():
        if v['valid'] > 0 and v['x'] < x1 and v['x'] + T > x0 and v['y'] < y1 and v['y'] + T > y0:
            a = np.load(hf_hub_download(REPO, f'data/dem10/{key}.npy', repo_type='dataset', token=TOK))
            c0 = int((v['x'] - x0) / 10); r0 = int((y1 - (v['y'] + T)) / 10)
            rs, cs = max(r0, 0), max(c0, 0); re_, ce = min(r0 + a.shape[0], ny), min(c0 + a.shape[1], nx)
            Z[rs:re_, cs:ce] = a[rs - r0:re_ - r0, cs - c0:ce - c0]
    return Z


def priority_fill(Z):
    """Priority-flood: lowest level each cell can drain to the window edge over."""
    ny, nx = Z.shape; F = np.full_like(Z, np.inf); done = np.zeros(Z.shape, bool); h = []
    for r in range(ny):
        for c in (0, nx - 1):
            heapq.heappush(h, (float(Z[r, c]), r, c))
    for c in range(nx):
        for r in (0, ny - 1):
            heapq.heappush(h, (float(Z[r, c]), r, c))
    while h:
        z, r, c = heapq.heappop(h)
        if done[r, c]:
            continue
        done[r, c] = True; F[r, c] = z
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                rr, cc = r + dr, c + dc
                if (dr or dc) and 0 <= rr < ny and 0 <= cc < nx and not done[rr, cc]:
                    heapq.heappush(h, (max(z, float(Z[rr, cc])), rr, cc))
    return F


def steepest_sink(Z):
    """Label of the local pit each cell's steepest-descent path ends in (raw DEM)."""
    ny, nx = Z.shape; nxt = np.arange(Z.size).reshape(Z.shape)
    pad = np.pad(Z, 1, constant_values=np.inf); best = np.zeros(Z.shape, np.float32)
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if not (dr or dc):
                continue
            s = (Z - pad[1 + dr:1 + dr + ny, 1 + dc:1 + dc + nx]) / (14.142 if dr and dc else 10.0)
            m = s > best; best[m] = s[m]
            rr, cc = np.indices(Z.shape); nxt[m] = ((rr + dr) * nx + (cc + dc))[m]
    nxt = nxt.ravel(); lab = nxt.copy()
    for _ in range(4000):
        n2 = lab[lab]
        if np.array_equal(n2, lab):
            break
        lab = n2
    return lab.reshape(Z.shape)


def osm(lat, lon):
    import requests
    q = (f'[out:json][timeout:60];(way(around:600,{lat},{lon})[railway];way(around:600,{lat},{lon})[bridge];'
         f'way(around:600,{lat},{lon})[tunnel];way(around:600,{lat},{lon})[waterway];way(around:600,{lat},{lon})[natural=water];'
         f'way(around:400,{lat},{lon})[highway];node(around:600,{lat},{lon})[man_made];);out tags geom;')
    for url in ('https://overpass-api.de/api/interpreter', 'https://overpass.kumi.systems/api/interpreter'):
        try:
            r = requests.post(url, data={'data': q}, timeout=90, headers={'User-Agent': 'mfw-research-probe'})
            if r.ok:
                return r.json().get('elements', [])
        except Exception as e:
            print('overpass', url, e)
    return None


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', default='docs/proto/design'); a = ap.parse_args()
    from pyproj import Transformer
    to_ll = Transformer.from_crs(26986, 4326, always_xy=True); to_xy = Transformer.from_crs(4326, 26986, always_xy=True)
    cx, cy = SEG[25330]; x0, y0, x1, y1 = cx - HALF, cy - HALF, cx + HALF, cy + HALF
    Z = load_dem(x0, y0, x1, y1); ny, nx = Z.shape
    nanfrac = float(np.isnan(Z).mean()); Z = np.where(np.isnan(Z), np.nanmax(Z), Z).astype(np.float64)
    F = priority_fill(Z); D = F - Z
    rc = lambda x, y: (int((y1 - y) / 10), int((x - x0) / 10))
    out = {'window_m': [x0, y0, x1, y1], 'dem_nan_share': nanfrac, 'segments': {}}
    from scipy import ndimage
    lab, _ = ndimage.label(D > 0.05, structure=np.ones((3, 3)))
    sinks = steepest_sink(Z)
    for s, (x, y) in SEG.items():
        r, c = rc(x, y)
        # the road's own cell and its 3x3 neighbourhood (the model works on 20 m cells)
        win = (slice(max(r - 1, 0), r + 2), slice(max(c - 1, 0), c + 2))
        L = lab[r, c] if lab[r, c] else (np.bincount(lab[win].ravel())[1:].argmax() + 1 if lab[win].max() else 0)
        rec = {'z_m': round(float(Z[r, c]), 2), 'z_min_3x3_m': round(float(Z[win].min()), 2), 'fill_m': round(float(F[r, c]), 2),
               'hollow_depth_m': round(float(D[r, c]), 2), 'hollow_depth_max_3x3_m': round(float(D[win].max()), 2)}
        if L:
            m = lab == L; rec.update(hollow_area_m2=float(m.sum() * 100), hollow_volume_m3=round(float(D[m].sum() * 100), 0),
                                     hollow_max_depth_m=round(float(D[m].max()), 2), spill_level_m=round(float(F[m].max()), 2),
                                     hollow_floor_m=round(float(Z[m].min()), 2))
            pits = np.unique(sinks[m]); catch = np.isin(sinks, pits)
            rec['catchment_m2'] = float(catch.sum() * 100)
            rec['catchment_touches_window_edge'] = bool(catch[0].any() or catch[-1].any() or catch[:, 0].any() or catch[:, -1].any())
            # 2-yr design storm in the run: 84 mm, excess kept share 0.355 (flood_meta des3_2yr_176_904) -> about 30 mm of runoff
            for mm in (30.0, 84.0):
                rec[f'fill_depth_from_{int(mm)}mm_on_catchment_m'] = None
                V = rec['catchment_m2'] * mm / 1000.0
                lv = np.sort(np.unique(np.round(F[m], 2)))
                # depth at the hollow's lowest point when V m3 sits in it (bathtub)
                zf = Z[m]; lo, hi = float(zf.min()), float(F[m].max())
                for _ in range(40):
                    mid = (lo + hi) / 2; vol = float(np.clip(mid - zf, 0, None).sum() * 100)
                    lo, hi = (mid, hi) if vol < V else (lo, mid)
                rec[f'fill_depth_from_{int(mm)}mm_on_catchment_m'] = round(max(lo - float(Z[r, c]), 0.0), 2)
                rec[f'water_level_from_{int(mm)}mm_m'] = round(lo, 2)
        out['segments'][s] = rec
    # Wachusett Reservoir surface: lowest large flat (water) area in the window (lidar water is flattened)
    gy, gx = np.gradient(Z, 10.0); flat = np.hypot(gx, gy) < 0.002
    fl, n = ndimage.label(flat); sizes = ndimage.sum(np.ones_like(Z), fl, range(1, n + 1))
    big = [(float(np.median(Z[fl == i + 1])), float(sizes[i] * 100)) for i in np.argsort(-sizes)[:6] if sizes[i] * 100 > 2e4]
    out['flat_water_like_areas'] = [{'level_m': round(z, 2), 'area_m2': ar} for z, ar in big]
    lon, lat = to_ll.transform(cx, cy); el = osm(lat, lon)
    feats = []
    if el is not None:
        for e in el:
            t = e.get('tags', {}); g = e.get('geometry') or ([{'lon': e['lon'], 'lat': e['lat']}] if 'lon' in e else [])
            if not g:
                continue
            xs, ys = to_xy.transform([p['lon'] for p in g], [p['lat'] for p in g])
            d = float(np.min(np.hypot(np.array(xs) - cx, np.array(ys) - cy)))
            kind = ('railway' if 'railway' in t else 'water' if t.get('natural') == 'water' or 'waterway' in t else
                    'man_made' if 'man_made' in t else 'highway')
            feats.append({'kind': kind, 'name': t.get('name', ''), 'bridge': t.get('bridge', ''), 'tunnel': t.get('tunnel', ''),
                          'layer': t.get('layer', ''), 'type': t.get('railway') or t.get('waterway') or t.get('highway') or t.get('man_made') or t.get('natural'),
                          'dist_m': round(d, 0), 'x': list(map(float, xs)), 'y': list(map(float, ys))})
    out['osm'] = None if el is None else [{k: v for k, v in f.items() if k not in ('x', 'y')} for f in sorted(feats, key=lambda f: f['dist_m'])[:60]]
    os.makedirs(a.out, exist_ok=True)
    json.dump(out, open(os.path.join(a.out, 'ASH1.json'), 'w'), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != 'osm'}, indent=1))
    # picture
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.colors import LightSource
    k = 80; r, c = rc(cx, cy); sl = (slice(max(r - k, 0), r + k), slice(max(c - k, 0), c + k))
    ext = [x0 + sl[1].start * 10, x0 + sl[1].stop * 10, y1 - sl[0].stop * 10, y1 - sl[0].start * 10]
    fig, ax = plt.subplots(1, 2, figsize=(13, 6.2))
    hs = LightSource(315, 35).hillshade(Z[sl], dx=10, dy=10, vert_exag=3)
    ax[0].imshow(hs, cmap='gray', extent=ext); im = ax[0].imshow(np.ma.masked_less(D[sl], 0.05), cmap='Blues', vmin=0, vmax=3, extent=ext, alpha=0.85)
    plt.colorbar(im, ax=ax[0], shrink=0.7, label='closed hollow depth in the elevation map (m)')
    for f in feats:
        col = {'railway': 'k', 'water': 'tab:cyan', 'highway': 'tab:orange', 'man_made': 'm'}[f['kind']]
        ls = '--' if f['bridge'] or f['tunnel'] else '-'
        ax[0].plot(f['x'], f['y'], ls, color=col, lw=2 if f['kind'] == 'railway' else 1)
    for s, (x, y) in SEG.items():
        ax[0].plot(x, y, 'r*', ms=14)
    ax[0].set_xlim(ext[:2]); ax[0].set_ylim(ext[2:]); ax[0].set_title('Ash Street, Clinton (red stars): ground shading, closed hollows (blue)\n'
                                                                    'black rail, orange roads, cyan water, dashed = bridge/tunnel')
    ax[0].set_xticks([]); ax[0].set_yticks([])
    # profile west-east and south-north through the road
    for lab_, prof, col in (('west to east', Z[r, max(c - k, 0):c + k], 'tab:brown'), ('south to north', Z[max(r - k, 0):r + k, c][::-1], 'tab:green')):
        ax[1].plot(np.arange(len(prof)) * 10 - k * 10, prof, color=col, label=lab_ + ' (ground)')
    sr = out['segments'][25330]
    if 'spill_level_m' in sr:
        ax[1].axhline(sr['spill_level_m'], color='b', ls=':', label=f"hollow spills at {sr['spill_level_m']} m")
        ax[1].axhline(sr['water_level_from_30mm_m'], color='b', label=f"water level if 2-yr runoff (30 mm) from its {sr['catchment_m2']/1e4:.0f} ha drains in")
    for w in out['flat_water_like_areas'][:2]:
        ax[1].axhline(w['level_m'], color='tab:cyan', ls='--', label=f"flat water-like area {w['area_m2']/1e4:.0f} ha at {w['level_m']} m")
    ax[1].axvline(0, color='r', lw=0.8); ax[1].set_xlabel('distance from Ash Street (m)'); ax[1].set_ylabel('ground elevation (m)')
    ax[1].legend(fontsize=8); ax[1].set_title('Ground profiles through Ash Street')
    fig.tight_layout(); fig.savefig(os.path.join(a.out, 'ASH1.png'), dpi=110)


if __name__ == '__main__':
    main()
