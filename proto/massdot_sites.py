"""MassDOT District 3 recurring flood sites (Joe Frawley, 29 Oct 2026) vs the deployed model: docs/proto/massdot_sites/PREREG.md.

    python proto/massdot_sites.py      # -> docs/proto/massdot_sites/result.json + RESULT.md

Reads only the whole-District 3 radar runs (docs/proto/turing/dm_<storm>_ref/seg.json). Reporting only.
"""
import json, math, os

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
D = os.path.join(ROOT, 'docs', 'proto', 'massdot_sites')
SITES = [dict(id='A1', label='Worcester, Route 20 at Grafton St', lat=42.23545, lon=-71.74868),
         dict(id='A2', label='Shrewsbury, Route 20 near Walnut St (culverts)', lat=42.27753, lon=-71.67570),
         dict(id='A3', label='Framingham, Route 9 at Route 126 (reported fixed)', lat=42.29828, lon=-71.40877)]
UNSCORED = 'A4 Route 2, several locations closed in Sept 2023: no locations given, listed, not scored'
HELDOUT = ['aug2023', 'aug2023b', 'aug2026', 'jul2021', 'jul2023', 'sep2021', 'sep2022']
DEV = ['aug2021', 'sep2023']
MATCH_M, CLOSE_P, SHARE, PMIN = 30.0, 0.5, 0.03, 0.001


def seg_d(px, py, ax, ay, bx, by):
    dx, dy = bx - ax, by - ay; L = dx * dx + dy * dy
    t = 0.0 if L == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / L))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)


def match(G, s):
    kx, ky = 111320.0 * math.cos(math.radians(s['lat'])), 110574.0
    out = []
    for i, g in enumerate(G['geo']):
        P = [((p[0] / 1e5 - s['lon']) * kx, (p[1] / 1e5 - s['lat']) * ky) for p in g]
        if not P or min(abs(x) for x, _ in P) > 2000 and min(abs(y) for _, y in P) > 2000: continue
        d = min(seg_d(0, 0, *P[k], *P[k + 1]) for k in range(len(P) - 1)) if len(P) > 1 else math.hypot(*P[0])
        if d <= MATCH_M: out.append(i)
    return out


def readout(storm, S):
    seg = json.load(open(os.path.join(ROOT, 'docs', 'proto', 'turing', f'dm_{storm}_ref', 'seg.json')))
    ids, p = seg['inbox'], seg['p_depth']; P = dict(zip(ids, p))
    order = sorted(((v, -i) for i, v in zip(ids, p) if v is not None and v >= PMIN), reverse=True)
    k = math.ceil(SHARE * len(ids)); top = {-i for _, i in order[:k]}
    rows = {}
    for s in S:
        v = [P[i] for i in s['segments'] if P.get(i) is not None]
        pm = max(v) if v else None
        rows[s['id']] = dict(p_max=None if pm is None else round(pm, 3), caught=bool(pm is not None and pm >= CLOSE_P),
                             top3=any(i in top for i in s['segments']), in_box=len(v))
    return dict(n_segments=len(ids), top_k=k, ranked=len(order), sites=rows)


def main():
    G = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json')))
    S = []
    for s in SITES:
        s = dict(s); s['segments'] = match(G, s); s['roads'] = sorted({G['props']['road'][i] or '(unnamed)' for i in s['segments']}); S.append(s)
    res = dict(prereg='docs/proto/massdot_sites/PREREG.md', sites=S, unscored=UNSCORED, heldout={}, development={})
    for st in HELDOUT: res['heldout'][st] = readout(st, S)
    for st in DEV: res['development'][st] = readout(st, S)
    tot = {s['id']: dict(caught=sum(res['heldout'][st]['sites'][s['id']]['caught'] for st in HELDOUT),
                         top3=sum(res['heldout'][st]['sites'][s['id']]['top3'] for st in HELDOUT)) for s in S}
    res['heldout_totals'] = tot
    os.makedirs(D, exist_ok=True); json.dump(res, open(os.path.join(D, 'result.json'), 'w'), indent=1)
    L = ['# MassDOT District 3 recurring flood sites: deployed-model readout (reporting only)', '',
         'Rules `PREREG.md` (frozen before this readout). Whole-District 3 radar runs with live settings. Cell = max P (C = P ≥ 0.5; T = in the top 3 %).', '',
         '| Site | Segments (roads) | ' + ' | '.join(HELDOUT) + ' | Held-out: caught / top 3 % | ' + ' | '.join(f'{d} (dev)' for d in DEV) + ' |',
         '|---|---|' + '---|' * (len(HELDOUT) + 1 + len(DEV))]
    def cell(r): return 'outside' if r['p_max'] is None else f"{r['p_max']}{' C' if r['caught'] else ''}{' T' if r['top3'] else ''}"
    for s in S:
        L.append(f"| {s['id']} {s['label']} | {len(s['segments'])} ({', '.join(s['roads'])}) | "
                 + ' | '.join(cell(res['heldout'][st]['sites'][s['id']]) for st in HELDOUT)
                 + f" | {tot[s['id']]['caught']} / {tot[s['id']]['top3']} of {len(HELDOUT)} | "
                 + ' | '.join(cell(res['development'][st]['sites'][s['id']]) for st in DEV) + ' |')
    L += ['', f'Listed, not scored: {UNSCORED}.', '',
          'No pass/fail: the sites have no dates, so a storm without a hit is not a miss.', '',
          '"outside" = none of the matched segments is inside the District 3 run box (A3 Framingham lies east of it).',
          'On light storms few segments get wet, so a site can rank in the top 3 % with a very small P (e.g. 0.003); the P ≥ 0.5 column is the',
          'deployed closure rule.']
    open(os.path.join(D, 'RESULT.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))


if __name__ == '__main__':
    main()
