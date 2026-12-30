"""BOX_FALLEN1 (docs/agent/BACKLOG.md 06:50Z 29 Dec; 28 Dec PREREG Op note 68): shadow replay of the forecast box placement with the measured
rain of the 24 h before issue added for the box score only (forecast.evaluate fallen=...).  Coverage only: no live change, no 3 % gain claimed.

    python proto/box_fallen1.py run      -> docs/proto/forecast/BOX_FALLEN1.json and .md (needs HRRR and MRMS on AWS)
Cycles: every archived gate cycle that fired (docs/proto/archive/*/forecast/*/gate.json, trigger true) and the Sept 2023 Leominster cycles
2023-09-11 12Z and 18Z.  Issue member only (the live lagged members are not replayed).  Measured rain: MRMS 1 h QPE (Pass 2, else Pass 1,
else radar only) for the 24 hours ending at issue, nearest 0.01 degree cell to each HRRR gate point.
Checks (fixed before running): (a) cycles with no measured rain -> boxes identical to the live rule (selftest also); (b) mean over the
boxes of measured + forecast rain (box mean of the gate points inside D3, then averaged over the boxes) never lower than with the live
rule's boxes, and higher in at least half of the cycles issued after onset (District-mean measured rain of the 24 h 1 mm or more);
(c) same number of boxes and flood jobs in every cycle; (d) Sept 2023: the Leominster core (42.525 N, 71.760 W) stays inside a box;
(e) nothing is tuned (no held-out storm is read).  The live replay is also checked against the archived issue-member boxes.
"""
import glob, json, os, sys, time
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'proto')); sys.path.insert(0, os.path.join(ROOT, 'sim', 'colab')); sys.path.insert(0, os.path.join(ROOT, 'docs', 'site'))
OUT = os.path.join(ROOT, 'docs', 'proto', 'forecast', 'BOX_FALLEN1')
CORE = (-71.760, 42.525)


def cycles():
    C = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'docs', 'proto', 'archive', '*', 'forecast', '*', 'gate.json'))):
        d = json.load(open(f))
        if d.get('trigger'): C.append(dict(issued=d['issued'], file=os.path.relpath(f, ROOT), boxes_issue=[b['box'] for b in d.get('boxes_issue', d['boxes'])]))
    return C + [dict(issued='2023-09-11T12:00Z', file=None, boxes_issue=None), dict(issued='2023-09-11T18:00Z', file=None, boxes_issue=None)]


def box_mean(boxes, g, tot):
    vals = []
    for b in boxes:
        x0, y0, x1, y1 = b['box']; m = (g.X >= x0) & (g.X < x1) & (g.Y >= y0) & (g.Y < y1) & g.inside
        if m.any(): vals.append(float(tot[m].mean()))
    return float(np.mean(vals)) if vals else 0.0


def run():
    import pandas as pd, forecast as FC, hrrr_rain, rain_timeline as RT
    wesn, bounds, lons, lats = RT.grid(); shape = (len(lats), len(lons)); cache = {}; rows = []
    for c in cycles():
        T = pd.Timestamp(c['issued'].replace('Z', '')).tz_localize(None); t_ = time.time()
        try:
            H = hrrr_rain.horizon(T.to_pydatetime()); R, g, miss = FC.fetch_gate(T.to_pydatetime(), H)
        except (Exception, SystemExit) as e:
            rows.append(dict(issued=c['issued'], skip=f'HRRR: {e!r}'[:160])); continue
        hrs = [(T - pd.Timedelta(hours=k)).to_pydatetime() for k in range(23, -1, -1)]
        need = [t for t in hrs if t not in cache]
        if need: cache.update(RT.fetch_mrms(need, wesn, shape))
        jj = np.clip(np.round((g.lon.ravel() - lons[0]) / 0.01).astype(int), 0, len(lons) - 1)
        ii = np.clip(np.round((lats[0] - g.lat.ravel()) / 0.01).astype(int), 0, len(lats) - 1)
        F = np.stack([cache[t][0][ii, jj] if t in cache else np.zeros(len(jj), np.float32) for t in hrs]).astype(np.float32)
        n_mrms = sum(t in cache for t in hrs)
        E0 = FC.evaluate(T, H, R, g); E1 = FC.evaluate(T, H, R, g, fallen=F)
        tot = F.sum(0) + R.sum(0); fallen_mean = float(F[:, g.inside].sum(0).mean())
        b0, b1 = [b['box'] for b in E0['boxes']], [b['box'] for b in E1['boxes']]
        core_in = None
        if c['issued'].startswith('2023-09'):
            from pyproj import Transformer
            cx, cy = Transformer.from_crs(4326, 26986, always_xy=True).transform(*CORE)
            core_in = dict(live=any(b[0] <= cx < b[2] and b[1] <= cy < b[3] for b in b0), fallen=any(b[0] <= cx < b[2] and b[1] <= cy < b[3] for b in b1))
        rows.append(dict(issued=c['issued'], hours=H, mrms_hours=n_mrms, fallen_district_mean_mm=round(fallen_mean, 1), trigger=E0['trigger'],
                         boxes_live=b0, boxes_fallen=b1, same=b0 == b1, archived_issue_boxes=c['boxes_issue'],
                         replay_matches_archive=None if c['boxes_issue'] is None else sorted(b0) == sorted(c['boxes_issue']),
                         box_mean_live_mm=round(box_mean(E0['boxes'], g, tot), 1), box_mean_fallen_mm=round(box_mean(E1['boxes'], g, tot), 1),
                         n_boxes_live=len(b0), n_boxes_fallen=len(b1), core_in=core_in, s=round(time.time() - t_)))
        print(json.dumps(rows[-1])[:400], flush=True)
        json.dump(dict(partial=True, rows=rows), open(OUT + '.json', 'w'), indent=1)
    ok = [r for r in rows if 'skip' not in r]; after = [r for r in ok if r['fallen_district_mean_mm'] >= 1.0]
    A = all(r['same'] for r in ok if r['fallen_district_mean_mm'] == 0 and r['mrms_hours'])
    B1 = all(r['box_mean_fallen_mm'] >= r['box_mean_live_mm'] - 0.05 for r in ok)
    B2 = sum(r['box_mean_fallen_mm'] > r['box_mean_live_mm'] + 0.05 for r in after) >= 0.5 * len(after) if after else None
    Cc = all(r['n_boxes_live'] == r['n_boxes_fallen'] for r in ok)
    D = all(r['core_in']['fallen'] for r in ok if r['core_in'])
    res = dict(rule='BOX_FALLEN1 (BACKLOG 29 Dec 06:50Z; 28 Dec PREREG Op note 68)', cycles=len(rows), replayed=len(ok), after_onset=len(after),
               checks=dict(a=A, b_never_lower=B1, b_higher_half_after_onset=B2, c=Cc, d=D, e='nothing tuned'),
               replay_matches_archive=f"{sum(1 for r in ok if r['replay_matches_archive'])} of {sum(1 for r in ok if r['replay_matches_archive'] is not None)}",
               moved=sum(1 for r in ok if not r['same']), rows=rows)
    json.dump(res, open(OUT + '.json', 'w'), indent=1)
    L = [f"# BOX_FALLEN1: boxes placed on measured + forecast rain (shadow)\n", f"Checks: {res['checks']}", f"Cycles {len(rows)}, replayed {len(ok)}, after onset {len(after)}, boxes moved in {res['moved']}; live replay matches the archive in {res['replay_matches_archive']}.\n",
         '| issued | measured 24 h mm | box mean live mm | box mean fallen mm | boxes | moved |', '|---|---|---|---|---|---|']
    L += [f"| {r['issued']} | {r.get('fallen_district_mean_mm', '')} | {r.get('box_mean_live_mm', '')} | {r.get('box_mean_fallen_mm', '')} | {r.get('n_boxes_live', r.get('skip', ''))} | {'' if 'same' not in r else (not r['same'])} |" for r in rows]
    open(OUT + '.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L[:3]))


if __name__ == '__main__':
    run()
