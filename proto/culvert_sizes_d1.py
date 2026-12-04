"""D1: fill culvert sizes of the deployed (v1) crossings from the NAACC 30 Nov 2026 snapshot and the Marlborough hydraulic vulnerability
points.  Rules: docs/proto/culvert_sizes/PREREG_D1.md (frozen first).  Positions are never changed and no row is added.

    python proto/culvert_sizes_d1.py build    # -> docs/network/crossings_d1.json + docs/proto/culvert_sizes/BUILD.md
"""
import os, sys, json, re, zipfile, io, argparse
from collections import Counter

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(ROOT, 'proto'))
D = os.path.join(ROOT, 'docs', 'proto', 'culvert_sizes')
V1 = os.path.join(ROOT, 'docs', 'network', 'crossings_all.json')
OUT = os.path.join(ROOT, 'docs', 'network', 'crossings_d1.json')
SNAP = os.path.join(ROOT, 'data', 'naacc', '2026-11-30', 'naacc-crossings-detailed.zip')
HVP = os.path.join(ROOT, 'docs', 'proto', 'marlborough', 'hvp_match.json')
BARREL = ('shape', 'span_m', 'rise_m', 'material', 'inlet', 'n_barrels', 'fill_m', 'slope_pct', 'length_m')
IN, FT = 0.0254, 0.3048


def has_size(r, ix):
    sh, ri, sp = r[ix['shape']], r[ix['rise_m']], r[ix['span_m']]
    return bool(sh) and bool(ri) and ri > 0 and (sh == 'circular' or bool(sp))


def parse_city(size):
    """'24' / '24 in' / '24"' -> circular; 'W x H' (ft) -> box.  Anything else -> None (no guess)."""
    if size is None: return None
    s = str(size).strip().lower().replace('"', ' in').replace("'", ' ft')
    m = re.fullmatch(r'(\d+(?:\.\d+)?)\s*(in|inch|inches)?(\s*(rcp|cmp|pipe|dia\.?|diameter))?', s)
    if m:
        d = float(m.group(1)) * IN
        return dict(shape='circular', span_m=round(d, 3), rise_m=round(d, 3)) if 0.1 <= d <= 4.0 else None
    m = re.fullmatch(r'(\d+(?:\.\d+)?)\s*(ft)?\s*[x×]\s*(\d+(?:\.\d+)?)\s*(ft)?', s)
    if m:
        w, h = float(m.group(1)) * FT, float(m.group(3)) * FT
        return dict(shape='box', span_m=round(w, 3), rise_m=round(h, 3)) if 0.2 <= w <= 12 and 0.2 <= h <= 6 else None
    return None


def build():
    import naacc_merge as NM
    X = json.load(open(V1)); C = X['columns']; R = X['rows']
    if 'size_src' not in C: C.append('size_src'); [r.append(None) for r in R]
    ix = {c: i for i, c in enumerate(C)}
    for r in R:
        if has_size(r, ix): r[ix['size_src']] = 'v1'
    with zipfile.ZipFile(SNAP) as z: S = NM.clean_naacc(io.BytesIO(z.read('naacc-crossings-detailed.csv')))
    n = Counter(); skipped = Counter()
    for r in R:                                             # source 1: existing NAACC link only
        code = r[ix['naacc_code']]
        if not code or code not in S: continue
        s = S[code]; n['linked_in_snapshot'] += 1
        newer = (s.get('date') or '') > str(r[ix['naacc_date']] or '')
        if not s.get('shape') or not s.get('rise_m'): skipped['naacc_no_barrel'] += 1; continue
        if has_size(r, ix) and not newer: continue
        for f in BARREL:
            if s.get(f) is not None: r[ix[f]] = s[f]
        r[ix['naacc_date']] = s.get('date'); r[ix['size_src']] = 'naacc_2026-11-30'; n['naacc_filled_or_newer'] += 1
    H = json.load(open(HVP)); byid = {r[ix['id']]: r for r in R}
    for h in H['rows']:                                     # source 2: Marlborough city layer, nearest v1 crossing within 30 m
        if h.get('near_id') is None or (h.get('near_m') or 99) > 30: continue
        r = byid.get(h['near_id'])
        if r is None: continue
        if h.get('type', '').upper() == 'BRIDGE': skipped['city_bridge'] += 1; continue
        if r[ix['size_src']] in ('v1', 'naacc_2026-11-30'): skipped['city_has_naacc_or_v1'] += 1; continue
        z = parse_city(h.get('size'))
        if z is None: skipped['city_no_size'] += 1; continue
        if r[ix['size_src']] == 'city_marlborough': skipped['city_duplicate'] += 1; continue
        for f, v in z.items(): r[ix[f]] = v
        r[ix['size_src']] = 'city_marlborough'; n['city_filled'] += 1
    d3 = [r for r in R if r[ix['d3']]]
    cnt = Counter(r[ix['size_src']] or 'none' for r in d3)
    X['columns'] = C; X['rows'] = R
    X.setdefault('sources', {})['d1'] = dict(prereg='docs/proto/culvert_sizes/PREREG_D1.md', naacc_snapshot='data/naacc/2026-11-30', city=HVP, counts=dict(n), skipped=dict(skipped))
    json.dump(X, open(OUT, 'w'), separators=(',', ':'), default=str)
    os.makedirs(D, exist_ok=True)
    L = ['# D1 build: crossings_d1.json', '', 'Rules `PREREG_D1.md` §2. Positions unchanged; no row added; ' + f'{len(R)} rows (v1 {len(json.load(open(V1))["rows"])}).', '',
         '| District 3 crossings by size source | n |', '|---|---|'] + [f'| {k} | {v} |' for k, v in sorted(cnt.items())] + \
        [f'| **sized in total** | **{sum(v for k, v in cnt.items() if k != "none")}** of {len(d3)} |', '',
         'All rows: ' + ', '.join(f'{k} {v}' for k, v in sorted(n.items())) + '; skipped: ' + ', '.join(f'{k} {v}' for k, v in sorted(skipped.items())) + '.']
    open(os.path.join(D, 'BUILD.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cmd', choices=['build']); a = ap.parse_args()
    build()
