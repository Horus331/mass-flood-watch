"""Merge the design-storm tiles (docs/proto/design/PREREG_DESIGN1.md) into one District 3 road ranking per return period.

    python proto/design_rank.py      -> docs/proto/design/roads_<T>yr.csv and DESIGN1.md / DESIGN1.json
Each segment is taken from the tile where its centre lies farthest from the tile edge (the tiles overlap, so edge effects are avoided).
Ranked by closure probability, then peak depth. District 3 towns only.  Decides nothing; ranks roads for prioritisation.
"""
import csv, glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'docs', 'proto', 'design')


def merge(T, files):
    best = {}
    for f in files:
        m = re.search(r'des1_\d+yr_(\d+)_(\d+)', f); x0, y0 = int(m.group(1)) * 1000, int(m.group(2)) * 1000
        for r in csv.DictReader(open(f)):
            try: cx, cy = float(r['cx']), float(r['cy'])
            except (TypeError, ValueError): continue
            if abs(cx) < 400:      # lon/lat -> EPSG:26986
                from pyproj import Transformer
                cx, cy = Transformer.from_crs(4326, 26986, always_xy=True).transform(cx, cy)
            margin = min(cx - x0, x0 + 20000 - cx, cy - y0, y0 + 20000 - cy)
            s = r['segment']
            if s not in best or margin > best[s][0]: best[s] = (margin, r)
    rows = [r for _, r in best.values() if r.get('town')]
    rows.sort(key=lambda r: (-float(r['p_close'] or 0), -float(r['peak_depth_m'] or 0)))
    return rows


def main():
    out, L = {}, ['# DESIGN1: District 3 roads under the NOAA Atlas 14 10-year and 100-year 24-hour storms (proto/design_rank.py)', '',
                  'Deployed model, point rainfall (no areal reduction), alternating-block hyetograph; rules in PREREG_DESIGN1.md. Ranks roads; decides nothing.', '']
    for T in (10, 100):
        F = sorted(glob.glob(os.path.join(D, 'design_v1', f'des1_{T}yr_*', 'design_roads.csv')))
        if not F: L += [f'## {T}-year: not collected yet', '']; continue
        R = merge(T, F); K = ['rank', 'segment', 'road', 'town', 'road_class', 'p_close', 'peak_depth_m', 'hours_over_30cm', 'storm_total_mm']
        with open(os.path.join(D, f'roads_{T}yr.csv'), 'w', newline='') as f:
            w = csv.writer(f); w.writerow(K)
            for i, r in enumerate(R, 1): w.writerow([i] + [r.get(k, '') for k in K[1:]])
        red = [r for r in R if float(r['p_close'] or 0) >= 0.5]; deep = [r for r in R if float(r['peak_depth_m'] or 0) >= 0.3]
        towns = {}
        for r in red: towns[r['town']] = towns.get(r['town'], 0) + 1
        out[T] = dict(tiles=len(F), segments=len(R), red_line=len(red), over_30cm=len(deep), towns=dict(sorted(towns.items(), key=lambda kv: -kv[1])))
        L += [f'## {T}-year, 24-hour', '', f'- {len(F)} tiles; {len(R)} segments wet or at risk; {len(red)} at the red line (p_close >= 0.5); {len(deep)} deeper than 30 cm.',
              f"- Red-line roads by town: {', '.join(f'{k} {v}' for k, v in list(out[T]['towns'].items())[:12]) or 'none'}.", '',
              '| rank | road | town | p_close | peak depth (m) |', '|---|---|---|---|---|']
        L += [f"| {i} | {r['road']} | {r['town']} | {float(r['p_close'] or 0):.2f} | {float(r['peak_depth_m'] or 0):.2f} |" for i, r in enumerate(R[:25], 1)]
        L.append('')
    json.dump(out, open(os.path.join(D, 'DESIGN1.json'), 'w'), indent=1); open(os.path.join(D, 'DESIGN1.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L[:12]))


if __name__ == '__main__':
    main()
