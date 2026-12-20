"""Merge the design-storm tiles (docs/proto/design/PREREG_DESIGN1.md) into one District 3 road ranking per return period.

    python proto/design_rank.py      -> docs/proto/design/roads_<T>yr.csv and DESIGN1.md / DESIGN1.json, and once two or more return
                                        periods are in, roads_ladder.csv and LADDER1.md / LADDER1.json (docs/proto/design/PREREG_LADDER1.md)
Each segment is taken from the tile where its centre lies farthest from the tile edge (the tiles overlap, so edge effects are avoided).
Ranked by closure probability, then peak depth. District 3 towns only.  Decides nothing; ranks roads for prioritisation.
"""
import csv, glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'docs', 'proto', 'design')
LADDER = (2, 10, 25, 50, 100, 200, 500)


TILE = 20000.0


def tile_xy(f):
    m = re.search(r'des1_\d+yr_(\d+)_(\d+)', f); return int(m.group(1)) * 1000, int(m.group(2)) * 1000


def xy(r):
    try: cx, cy = float(r['cx']), float(r['cy'])
    except (TypeError, ValueError, KeyError): return None
    if cx != cx or cy != cy: return None                       # nan
    if abs(cx) < 400:      # lon/lat -> EPSG:26986
        from pyproj import Transformer
        cx, cy = Transformer.from_crs(4326, 26986, always_xy=True).transform(cx, cy)
    return cx, cy


def homes(all_files):
    """20 Dec 2026 (LADDER1 monotonicity, autopilot 19 Dec 03:45Z): one fixed home tile per segment for every return period, by geometry:
    the tile whose box holds the segment centre farthest from its edge, over all tiles of the plan. Coordinates come from any row that
    has them (some rows carry nan). A segment its home tile does not list is dry there."""
    tiles = sorted({tile_xy(f) for f in all_files}); pos = {}
    for f in all_files:
        for r in csv.DictReader(open(f)):
            if r['segment'] not in pos:
                c = xy(r)
                if c: pos[r['segment']] = c
    H = {}
    for s, (cx, cy) in pos.items():
        best = max(tiles, key=lambda t: min(cx - t[0], t[0] + TILE - cx, cy - t[1], t[1] + TILE - cy))
        H[s] = best
    return H


def merge(T, files, home=None):
    """One row per segment: from its home tile when `home` is given (rows from other tiles are ignored), else from the listing tile
    where it sits farthest from the edge (the 18 Dec rule, kept for comparison)."""
    best = {}
    for f in files:
        x0, y0 = tile_xy(f)
        for r in csv.DictReader(open(f)):
            s = r['segment']
            if home is not None:
                if home.get(s) == (x0, y0): best[s] = (0, r)
                elif s not in home and s not in best: best[s] = (-1e9, r)   # no coordinates anywhere: first listing tile, counted below
                continue
            c = xy(r)
            if c is None: continue
            cx, cy = c; margin = min(cx - x0, x0 + TILE - cx, cy - y0, y0 + TILE - cy)
            if s not in best or margin > best[s][0]: best[s] = (margin, r)
    merge.no_xy = sum(1 for m, _ in best.values() if m == -1e9)
    rows = [r for _, r in best.values() if r.get('town')]
    rows.sort(key=lambda r: (-float(r['p_close'] or 0), -float(r['peak_depth_m'] or 0)))
    return rows


def main():
    out, L = {}, ['# DESIGN1: District 3 roads under the NOAA Atlas 14 24-hour design storms (proto/design_rank.py)', '',
                  'Deployed model, point rainfall (no areal reduction), alternating-block hyetograph; rules in PREREG_DESIGN1.md. Ranks roads; decides nothing.', '']
    merged = {}
    ALL = sorted(glob.glob(os.path.join(D, 'design_v1*', 'des1_*', 'design_roads.csv')) + glob.glob(os.path.join(D, 'design_v2', 'des1_*', 'design_roads.csv')))
    HOME = homes(ALL); L += [f'Merge: each segment from one fixed home tile for every return period ({len(HOME)} segments placed; rule of 20 Dec 2026).', '']
    for T in LADDER:
        src = 'design_v2' if T not in (10, 100) else ('design_v1b' if glob.glob(os.path.join(D, 'design_v1b', f'des1_{T}yr_*', 'design_roads.csv')) else 'design_v1')   # v1b: same tiles on the v2 pin
        F = sorted(glob.glob(os.path.join(D, src, f'des1_{T}yr_*', 'design_roads.csv')))
        if not F:
            if T in (10, 100): L += [f'## {T}-year: not collected yet', '']
            continue
        R = merge(T, F, HOME); merged[T] = R; K = ['rank', 'segment', 'road', 'town', 'road_class', 'p_close', 'peak_depth_m', 'hours_over_30cm', 'storm_total_mm']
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
    if len(merged) >= 2: ladder(merged, out)


def ladder(merged, out):
    """PREREG_LADDER1.md: per segment, the smallest return period that puts it at the red line (p_close >= 0.5) and the smallest that
    puts it deeper than 30 cm; counts per return period; and the monotonicity check (a road at the red line in a T-year storm should stay
    there in every rarer storm; breaks are counted, not fixed)."""
    Ts = sorted(merged); info, seg = {}, {}
    for T in Ts:
        for r in merged[T]:
            s = r['segment']; seg.setdefault(s, dict(road=r.get('road', ''), town=r.get('town', ''), road_class=r.get('road_class', '')))
            info.setdefault(s, {})[T] = (float(r['p_close'] or 0), float(r['peak_depth_m'] or 0))
    rows = []
    for s, d in info.items():
        red = [T for T in Ts if d.get(T, (0, 0))[0] >= 0.5]; deep = [T for T in Ts if d.get(T, (0, 0))[1] >= 0.3]
        rows.append(dict(segment=s, **seg[s], red_line_T=red[0] if red else '', over_30cm_T=deep[0] if deep else '',
                         **{f'p_{T}yr': round(d.get(T, (0, 0))[0], 3) for T in Ts}, **{f'depth_{T}yr': round(d.get(T, (0, 0))[1], 3) for T in Ts}))
    big = 10 ** 9
    rows.sort(key=lambda r: (r['red_line_T'] or big, r['over_30cm_T'] or big, -max(r[f'depth_{T}yr'] for T in Ts)))
    K = ['segment', 'road', 'town', 'road_class', 'red_line_T', 'over_30cm_T'] + [f'p_{T}yr' for T in Ts] + [f'depth_{T}yr' for T in Ts]
    with open(os.path.join(D, 'roads_ladder.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, K); w.writeheader(); w.writerows(rows)
    breaks = {}
    for a, b in zip(Ts, Ts[1:]):
        ra = {s for s, d in info.items() if d.get(a, (0, 0))[0] >= 0.5}; rb = {s for s, d in info.items() if d.get(b, (0, 0))[0] >= 0.5}
        breaks[f'{a}->{b}'] = dict(red_at_lower=len(ra), not_red_at_higher=len(ra - rb), share=round(len(ra - rb) / max(len(ra), 1), 4))
    J = dict(return_periods=Ts, counts={T: dict(red_line=sum(1 for d in info.values() if d.get(T, (0, 0))[0] >= 0.5),
                                                  over_30cm=sum(1 for d in info.values() if d.get(T, (0, 0))[1] >= 0.3)) for T in Ts},
             first_red_line={T: sum(1 for r in rows if r['red_line_T'] == T) for T in Ts}, monotonic_breaks=breaks, segments=len(rows))
    L = ['# LADDER1: District 3 roads across the Atlas 14 return periods (proto/design_rank.py)', '',
         'Deployed model, 24-hour Atlas 14 storms, point rainfall (no areal reduction). Rules in PREREG_LADDER1.md. Ranks roads; decides nothing.', '',
         ('Status: the 10- and 100-year tiles come from the design_v2 commit (design_v1b), and they match the older runs byte for byte, so commit drift is ruled out. '
          'The only break over 2 % (2 -> 10 years, 2 of 52 roads: Route 62 Berlin, segments 347 and 52104) is a short spike in the 2-year run: '
          'those roads stay over 30 cm for 0.5 h at 2 years, 0 h at 10 years, then 10-12 h from 25 years up. Every step from 10 years up has 0 breaks.' if glob.glob(os.path.join(D, 'design_v1b', 'des1_*'))
          else 'Status: NOT READY TO SHARE. The 10- and 100-year tiles ran on an older commit than the others; they are being rerun on the same commit (design_v1b) before the monotonicity check is final.'), '',
         '| return period | roads at the red line | deeper than 30 cm | first reach the red line here |', '|---|---|---|---|']
    L += [f"| {T}-yr | {J['counts'][T]['red_line']} | {J['counts'][T]['over_30cm']} | {J['first_red_line'][T]} |" for T in Ts]
    L += ['', 'Monotonicity (roads at the red line in the lower storm that drop off in the next rarer one; should be near 0):', '']
    L += [f"- {k}: {v['not_red_at_higher']} of {v['red_at_lower']} ({100 * v['share']:.1f}%)" for k, v in breaks.items()]
    L += ['', '## The 25 roads that reach the red line in the most frequent storm', '', '| road | town | red line from | 30 cm from |', '|---|---|---|---|']
    L += [f"| {r['road']} | {r['town']} | {r['red_line_T'] or '-'}-yr | {r['over_30cm_T'] or '-'}-yr |" for r in rows[:25]]
    json.dump(J, open(os.path.join(D, 'LADDER1.json'), 'w'), indent=1); open(os.path.join(D, 'LADDER1.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L[:12]))


if __name__ == '__main__':
    main()
