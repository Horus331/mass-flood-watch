"""LABEL_AUDIT1 (31 Dec 2026, docs/proto/rank/LABEL_AUDIT1.md): the practice key (official sites of the open storms behind the 11 / 40
practice number: base_v1, the 15 start-in-rain storms from bw0_v1) re-read with the FROZEN rules of docs/proto/rank/LABELS_OPEN_AUDIT.md
Amendments 1-2 (25 Dec), the same rules as the rebuild's key (proto/rank/learn1_key.py). Open storms only; no held-out or frozen-38 file.

  A1 (by script): a seeclickfix.com link makes a row crowd; an NWS / NOAA row counts only if its type is FLOOD, FLASH FLOOD or HEAVY RAIN;
     water-main text is out.
  A2 (from the two blind readers of docs/proto/rank/learn1_key/changes.csv, no new reading): 'moved' rows are matched again at the readers'
     point (roads within 30 m of docs/graph_segments.json lines, as learn1_key.py), 'road_only' rows leave the point key. Rows A2 would cover that the readers
     never saw are listed as 'unreviewed' and kept as they are.
Old and new counts side by side; nothing is changed in any label file.

    python proto/label_audit1.py [swap_dest [base_dest]]      # default swap bw0_v1, base base_v1 -> docs/proto/rank/label_audit1/{summary.json, rows.csv}
"""
import csv, json, os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import score_v2 as SV
EO = os.path.join(ROOT, 'docs', 'proto', 'events_open'); LAB = os.path.join(ROOT, 'proto', 'data'); OUT = os.path.join(ROOT, 'docs', 'proto', 'rank', 'label_audit1')
FLOOD_TYPE = re.compile(r'^\s*(FLASH FLOOD|FLOOD|HEAVY RAIN)\b', re.I)
WATER_MAIN = re.compile(r'water main|main break|water line|broken pipe|hydrant|leak', re.I)


def a1(r):
    if 'seeclickfix.com' in (r.get('source_url') or ''): return 'A1a SeeClickFix link: crowd'
    if (r.get('source') or '').upper().startswith(('NWS', 'NOAA')) and not FLOOD_TYPE.match(r.get('quote') or ''):
        return 'A1b NWS type not flood: ' + (r.get('quote') or '').split(':')[0][:30]
    if WATER_MAIN.search(r.get('quote') or ''): return 'A1c water main'
    return None


def runs(swap, base='base_v1'):
    """{storm: run folder}: every storm of the named base set, and for the storms of the named swap set the swap's run instead (the 15
    start-in-rain storms). REF_CHECK1 (1 Jan 2027): named sets only, never the newest or the last folder; a storm twice in one set stops it."""
    out = {}
    for d in (base, swap):
        seen = set()
        for t in sorted(os.listdir(os.path.join(EO, d))):
            p = os.path.join(EO, d, t, 'score_v2.json')
            if not os.path.exists(p): continue
            st = json.load(open(p))['storm']
            if st in seen: raise SystemExit(f'{d}: storm {st} appears twice; name the run to use')
            seen.add(st); out[st] = os.path.join(EO, d, t)
    return out


def road_index():
    """the road lines learn1_key.py matches re-placed labels to (docs/graph_segments.json, densified to 2 m)"""
    from pyproj import Transformer
    sys.path.insert(0, os.path.join(HERE, 'rank')); import learn1_key as LK
    T, I = LK.line_index(); return T, I, Transformer.from_crs(4326, 26986, always_xy=True)

def main(swap='bw0_v1', base='base_v1'):
    CH = {}
    for r in csv.DictReader(open(os.path.join(ROOT, 'docs', 'proto', 'rank', 'learn1_key', 'changes.csv'))): CH.setdefault(r['id'], []).append(r)
    RB = json.load(open(os.path.join(OUT, 'rebuild_readers_4.json')))['rows'] if os.path.exists(os.path.join(OUT, 'rebuild_readers_4.json')) else {}
    T = I = tr = None; rows = []; old = dict(sites=0, h3=0.0, rh=0.0); new = dict(sites=0, h3=0.0, rh=0.0)
    for storm, D in sorted(runs(swap, base).items()):
        d = json.load(open(os.path.join(D, 'score_v2.json'))); b = d['domains']['box']; h3 = b['shares']['0.03']['_hits']; rh = b['rule']['_hits']
        L = {r['id']: r for f in d['label_files'] for r in csv.DictReader(open(os.path.join(LAB, f)))}
        g = json.load(open(os.path.join(D, 'segpd.json'))); n = b['n_segments']; k = int(round(0.03 * n))
        key = SV.rank_key(g['p'], np.asarray(g['depth'], float)); o = np.argsort(-key, kind='mergesort'); top = {int(g['segment'][i]) for i in o[:k]}
        flag = {int(s) for s, p in zip(g['segment'], g['p']) if p >= 0.5}
        for i, s in enumerate(b['sites']):
            r = L.get(s['id'], {})
            if r.get('src_class') != 'official': continue
            old['sites'] += 1; old['h3'] += float(h3[i]); old['rh'] += float(rh[i])
            why = a1(r); act = 'kept'; nh3, nrh = float(h3[i]), float(rh[i])
            ch = [c for c in CH.get(s['id'], []) if c['action'] in ('dropped', 'road_only', 'moved')]
            if why: act = 'out'
            elif any(c['action'] in ('dropped', 'road_only') for c in ch): act, why = 'out', 'A2 ' + [c for c in ch if c['action'] != 'moved'][0]['reason'][3:]
            elif ch:
                c = ch[0]
                if T is None: T, I, tr = road_index()
                x, y = tr.transform(float(c['new_lon']), float(c['new_lat'])); segs = {int(I[j]) for j in T.query_ball_point((x, y), 30)}
                nh3, nrh = float(bool(segs & top)), float(bool(segs & flag)); act, why = 'moved', f"A2 moved {c['moved_m']} m to roads {sorted(segs)}"
            elif (r.get('coord_quality') or '') == 'approx' and s['id'] not in CH:     # the rebuild's readers' answer (rebuild_readers_4.json)
                k_ = RB.get(s['id'])
                if k_ == 'point': why, act = 'rebuild readers: point as stored', 'kept'
                elif k_ is not None: act, why = 'out', f'rebuild readers: {k_}'
                else: why, act = 'not seen by any reader (kept as stored)', 'kept_unreviewed'
            if act != 'out': new['sites'] += 1; new['h3'] += nh3; new['rh'] += nrh
            rows.append(dict(storm=storm, id=s['id'], action=act, reason=why or '', old_h3=round(float(h3[i]), 2), new_h3=round(nh3, 2) if act != 'out' else '',
                             old_redline=round(float(rh[i]), 2), new_redline=round(nrh, 2) if act != 'out' else '', quote=(r.get('quote') or '')[:90]))
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, 'rows.csv' if base == 'base_v1' and swap == 'bw0_v1' else f'rows_{base}_{swap}.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    P = {}                                  # sites as flood/truth/build.py: rows moved to the same place in one storm are one site (max hit)
    for r_ in rows:
        if r_['action'] == 'out': continue
        kk = (r_['storm'], r_['reason'].split(' to roads ')[-1]) if r_['action'] == 'moved' else (r_['storm'], r_['id'])
        P[kk] = max(P.get(kk, 0.0), float(r_['new_h3']))
    new['places'] = len(P); new['places_h3'] = round(sum(P.values()), 1)
    S = dict(rule='LABEL_AUDIT1: LABELS_OPEN_AUDIT Amendments 1-2 (frozen 25 Dec) on the practice key', swap=swap, base=base,
             old=dict(official_sites=old['sites'], h3=round(old['h3'], 1), redline=round(old['rh'], 1)),
             new=dict(official_sites=new['sites'], h3=round(new['h3'], 1), redline=round(new['rh'], 1), places=new['places'], places_h3=new['places_h3']),
             out=sum(r['action'] == 'out' for r in rows), moved=sum(r['action'] == 'moved' for r in rows), unreviewed=sum(r['action'] == 'kept_unreviewed' for r in rows))
    json.dump(S, open(os.path.join(OUT, f'summary_{base}_{swap}.json'), 'w'), indent=1); print(json.dumps(S))


if __name__ == '__main__':
    main(*sys.argv[1:])
