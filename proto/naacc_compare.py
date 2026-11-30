"""Compare the 30 Nov 2026 NAACC pull (data/naacc/2026-11-30/, watersheds over District 3, all survey dates) with the copy in use
(docs/network/naacc_ma.json, 21 Oct 2026: newest survey per crossing, statewide NAACC + UMass, condition merged).  Data only: nothing in
the model changes.

    python proto/naacc_compare.py            # -> docs/proto/naacc/COMPARE_2026-11-30.json (+ printed summary)

District 3 = towns of the model's road graph (docs/graph_segments.json).  Crossings are keyed by NAACC Crossing_Code; UMass records
by their own Crossing_Code.  The 24 Nov inspection list (docs/proto/phase1/parametric_clean.json, C100 top 10) is matched by code, else
the nearest record within 40 m (the naacc_merge.py radius).
"""
import io, json, math, os, zipfile, collections
import pandas as pd

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SNAP = os.path.join(ROOT, 'data', 'naacc', '2026-11-30')
OUT = os.path.join(ROOT, 'docs', 'proto', 'naacc')


def read_zip(name, member):
    z = zipfile.ZipFile(os.path.join(SNAP, name))
    return pd.read_csv(io.BytesIO(z.read(member)), low_memory=False, encoding='latin-1')


def dist_m(lon1, lat1, lon2, lat2):
    k = math.cos(math.radians((lat1 + lat2) / 2))
    return math.hypot((lon1 - lon2) * 111320 * k, (lat1 - lat2) * 110540)


def main():
    G = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json')))
    d3 = {t.strip().lower() for t in G['props']['town'] if t}
    old = json.load(open(os.path.join(ROOT, 'docs', 'network', 'naacc_ma.json')))['surveys']
    oldc = {r['code']: r for r in old}
    oldd3 = {c: r for c, r in oldc.items() if (r.get('town') or '').strip().lower() in d3}

    N = read_zip('naacc-crossings-detailed.zip', 'naacc-crossings-detailed.csv')
    C = read_zip('condition-crossings.zip', 'condition-crossings.csv')
    U = read_zip('umass-crossings-detailed.zip', 'umass-crossings-detailed.csv')
    for D in (N, C, U):
        D['date'] = pd.to_datetime(D['Date_Observed'], errors='coerce')
        D['d3'] = (D['State'] == 'MA') & D['Town'].fillna('').str.strip().str.lower().isin(d3)

    rows = {}
    def add(D, src, cond=False):
        for code, g in D[D['d3']].groupby('Crossing_Code'):
            g = g.sort_values('date')
            r = rows.setdefault(code, dict(code=code, town=str(g['Town'].iloc[-1]).strip(), road=g['Road'].iloc[-1], lon=float(g['GIS_Longitude'].iloc[-1]),
                                           lat=float(g['GIS_Latitude'].iloc[-1]), surveys=0, dates=[], sources=set()))
            r['surveys'] += g['Survey_Id' if 'Survey_Id' in g else 'Survey_ID'].nunique(); r['sources'].add(src)
            r['dates'] += [str(x.date()) for x in g['date'].dropna()]
            if cond:
                last = g.iloc[-1]; r['condition_score'] = None if pd.isna(last.get('Condition_Score')) else float(last['Condition_Score'])
                r['condition_date'] = str(last['date'].date()) if pd.notna(last['date']) else None
                r['inlet_blockage'] = last.get('Inlet_Blockage'); r['condition_survey'] = str(last['Survey_Id'])
            else:
                last = g.iloc[-1]; r.setdefault('evaluation', last.get('Evaluation'))
                aq = last.get('Aqua_Pass_Score', last.get('AquaticScore_NAACC'))
                if aq is not None and not pd.isna(aq): r['aop_score'] = float(aq)
                r.setdefault('survey', str(last['Survey_Id' if 'Survey_Id' in g else 'Survey_ID']))
    add(N, 'NAACC'); add(U, 'UMass'); add(C, 'Condition', cond=True)

    new_codes = sorted(set(rows) - set(oldc))
    newer = []
    for c, r in rows.items():
        o = oldc.get(c)
        if o and r['dates'] and o.get('date') and max(r['dates']) > str(o['date'])[:10]: newer.append(c)
    cond_filled = [c for c, r in rows.items() if r.get('condition_score') is not None and c in oldc and oldc[c].get('cond_score') is None]
    aop_filled = [c for c, r in rows.items() if r.get('aop_score') is not None and c in oldc and not oldc[c].get('evaluation')]
    multi = sum(1 for r in rows.values() if len(set(r['dates'])) > 1)

    by_town_new = collections.Counter(rows[c]['town'] for c in new_codes)
    # inspection list
    P = json.load(open(os.path.join(ROOT, 'docs', 'proto', 'phase1', 'parametric_clean.json')))['inspection']['C100']['top'][:10]
    insp = []
    for k, t in enumerate(P, 1):
        code = t['id'].split(':', 1)[1] if t['id'].startswith('naacc:') else None
        hit = rows.get(code) if code else None; how = 'code' if hit else None
        if hit is None:
            best = min(rows.values(), key=lambda r: dist_m(t['lon'], t['lat'], r['lon'], r['lat']), default=None)
            if best and dist_m(t['lon'], t['lat'], best['lon'], best['lat']) <= 40: hit, how = best, f"nearest {dist_m(t['lon'], t['lat'], best['lon'], best['lat']):.0f} m"
        insp.append(dict(rank=k, road=t['road'], town=t['town'], id=t['id'], before=t.get('naacc_condition'), match=how,
                         code=hit and hit['code'], sources=hit and sorted(hit['sources']), last_survey=hit and max(hit['dates'] or ['']),
                         condition_score=hit and hit.get('condition_score'), condition_date=hit and hit.get('condition_date'),
                         inlet_blockage=hit and (None if pd.isna(hit.get('inlet_blockage')) else hit.get('inlet_blockage')),
                         evaluation=hit and (None if pd.isna(hit.get('evaluation')) else hit.get('evaluation')),
                         survey=hit and (hit.get('survey') or hit.get('condition_survey'))))

    R = dict(made_by='proto/naacc_compare.py', snapshot='data/naacc/2026-11-30', old='docs/network/naacc_ma.json (21 Oct 2026)',
             rows_in_pull=dict(naacc=len(N), condition=len(C), umass=len(U), naacc_ma_d3=int(N['d3'].sum()), condition_ma_d3=int(C['d3'].sum()), umass_ma_d3=int(U['d3'].sum())),
             crossings_d3=dict(before=len(oldd3), after=len(rows), new=len(new_codes), in_old_not_in_pull=len(set(oldd3) - set(rows)),
                               with_more_than_one_survey_date=multi),
             new_by_town=dict(by_town_new.most_common()), newer_survey_than_copy=len(newer),
             condition_score_newly_filled=len(cond_filled), aop_newly_filled=len(aop_filled),
             condition_scores_in_pull=sum(1 for r in rows.values() if r.get('condition_score') is not None),
             condition_scores_in_copy_d3=sum(1 for r in oldd3.values() if r.get('cond_score') is not None),
             inspection=insp)
    os.makedirs(OUT, exist_ok=True); json.dump(R, open(os.path.join(OUT, 'COMPARE_2026-11-30.json'), 'w'), indent=1, default=str)
    print(json.dumps({k: v for k, v in R.items() if k != 'inspection'}, indent=1, default=str))
    for i in insp: print(i)


if __name__ == '__main__':
    main()
