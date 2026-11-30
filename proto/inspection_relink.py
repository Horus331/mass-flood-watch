"""Culvert inspection list (24 Nov, PARAMETRIC_CLEAN.md, 100 % blockage) re-issued with the NAACC records linked (data hygiene, 30 Nov 2026;
docs/proto/naacc/NAACC_FULL_PULL.md section 4).  The ranking rule is unchanged (added water over the road crest, ties by pool rise);
only two readout fixes, fixed before re-running:
  1. link: each listed crossing takes the NAACC survey within 40 m (the naacc_merge.py radius), its own if it has one; fields reported
     separately: crossing condition (aquatic survey field), condition score 0-1 (2018 protocol), survey date, survey page (photos);
     "No data" is printed as "survey, no condition value", not "not assessed"
  2. one culvert, one row: crossings within 10 m of a higher-ranked one are merged into it (ids kept).
    python proto/inspection_relink.py       # -> docs/proto/phase1/inspection_v2.json + INSPECTION_V2.md
"""
import json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import parametric_clean_eval as PC, parametric_eval as PE, parametric_t2_eval as PT

def code_ll(c):
    import re
    m = re.fullmatch(r'xy(\d{8})(\d{8})', c or '')
    return (-int(m.group(2)) / 1e6, int(m.group(1)) / 1e6) if m else None


def main():
    from pyproj import Transformer
    from scipy.spatial import cKDTree
    tr = Transformer.from_crs(4326, 26986, always_xy=True)
    B = PE.load_run(f'{PC.RUNS}/B'); sxy, stown = [], []
    for f in B['seg'].values():
        xy = PE.seg_xy(f, tr); sxy.append(xy.mean(0)); stown.append((f['properties'].get('town') or '').title())
    KT = cKDTree(np.array(sxy)); town_of = lambda x, y: stown[KT.query([x, y])[1]]
    G = {i: PT.grids(i) for i in ('B', 'C100')}
    L = PC.inspection(G, 'C100', tr, town_of, n=60)['top']
    S = json.load(open(f'{ROOT}/docs/network/naacc_ma.json'))['surveys']
    # positions from the NAACC crossing code (xy<lat x 1e6><lon x 1e6>): naacc_ma.json rounded latitudes to 0.001 deg (median 16 m, up to
    # 68 m off; NAACC_FULL_PULL.md section 4b), which is what broke the link
    ll = [code_ll(s['code']) or (s['lon'], s['lat']) for s in S]
    nx_, ny_ = tr.transform([a for a, b in ll], [b for a, b in ll]); KS = cKDTree(np.c_[nx_, ny_])
    out = []
    for d in L:
        cl = code_ll(d['id'].split(':', 1)[1]) if d['id'].startswith('naacc:') else None
        x, y = tr.transform(*(cl or (d['lon'], d['lat'])))
        if any(math.hypot(x - o['_x'], y - o['_y']) <= 10 for o in out):
            o = next(o for o in out if math.hypot(x - o['_x'], y - o['_y']) <= 10); o['merged_ids'].append(d['id']); continue
        dist, j = KS.query([x, y]); s = S[j] if dist <= 40 else None
        cond = (s or {}).get('condition')
        out.append(dict(_x=x, _y=y, rank=len(out) + 1, id=d['id'], merged_ids=[], road=d['road'] or (s or {}).get('road') or '', town=d['town'],
                        added_over_crest_m=d['added_over_crest_m'], pool_rise_m=d['pool_rise_m'],
                        naacc_code=s and s['code'], naacc_dist_m=round(float(dist), 1) if s else None, survey_date=s and s.get('date'),
                        crossing_condition=('survey, no condition value' if cond in (None, 'No data', 'Unknown', 'nan') else cond) if s else 'no NAACC record',
                        condition_score=s and s.get('cond_score'), condition_date=s and s.get('cond_date'), evaluation=s and s.get('evaluation')))
        if len(out) == 10: break
    prev = {d['id'] for d in json.load(open(f'{PC.PH}/parametric_clean.json'))['inspection']['C100']['top']}
    for o in out: o.pop('_x'); o.pop('_y'); o['in_24nov_list'] = o['id'] in prev or any(m in prev for m in o['merged_ids'])
    json.dump(dict(made_by='proto/inspection_relink.py', rule='PARAMETRIC_CLEAN_PREREG.md ranking; NAACC link 40 m; merge within 10 m', top=out),
              open(f'{PC.PH}/inspection_v2.json', 'w'), indent=1, default=str)
    rows = ['| # | Crossing | Added over road | Pool rise | NAACC survey (date) | Crossing condition | Condition score (0-1) | In 24 Nov list |', '|---|---|---|---|---|---|---|---|']
    for o in out:
        rows.append(f"| {o['rank']} | {o['road'] or '(unnamed)'}, {o['town']}{' (also ' + ', '.join(o['merged_ids']) + ')' if o['merged_ids'] else ''} | "
                    f"+{o['added_over_crest_m']} m | +{o['pool_rise_m']} m | {o['survey_date'] or '-'} | {o['crossing_condition']} | "
                    f"{o['condition_score'] if o['condition_score'] is not None else '-'} | {'yes' if o['in_24nov_list'] else 'new'} |")
    print('\n'.join(rows)); return out, rows

if __name__ == '__main__':
    main()
