"""P3 (Physics Round 2): every water-depth observation we hold for the development storms, in one table with a depth bound read from the
wording by fixed rules (docs/proto/obs/DEPTH_OBS.md).  Nothing here is compared with the model; the comparison is a later, separate step.

    python proto/depth_obs.py build      # -> docs/proto/obs/depth_obs.csv + depth_obs.json (+ the tables in DEPTH_OBS.md are written by hand)
    python proto/depth_obs.py selftest

Rules for the depth bound (written before any model comparison; metres of water over the road surface, or over the road crest at a
crossing; gauge rows are river stage, a different quantity):
  Q  a stated number: '3 feet' -> 0.91; '4-6 ft' -> 1.22-1.83; '6-8 in' -> 0.15-0.20
  R  a reference object: 'headlight deep' 0.60-0.80; 'half way up (the) doors' 0.40-0.60; 'above (the) tires' >= 0.50;
     'submerged' (vehicles) >= 0.50; 'several feet' >= 0.60
  O  water over a road crest at a culvert or bridge ('overtopped', 'breached the roadway'): > 0 over the crest (lower bound 0.01, no upper)
  S  a state only ('flooded', 'deep water', 'impassable', 'flowing along the road'): no depth bound; usable only as wet / not wet
Quality: A official observer or agency with a number; B named reporter or agency, reference object or overtopping; C crowd or media state.
"""
import os, re, csv, json, argparse, sys

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
FT, IN = 0.3048, 0.0254
DEV = {'sep2023': 'calibration storm (the deployed settings were tuned on it)', 'aug2021': 'development storm', 'aug2023b': 'development storm (18 Aug 2023)'}


def bound(text):
    """-> (rule, lo_m, hi_m) from the wording, by the rules in the module docstring."""
    t = text.lower()
    t = re.sub(r'\d+(?:\.\d+)?\s*(?:"|in\.?|inch(?:es)?)\s*(?:cmp|rcp|hdpe|pipe|culvert|diameter)', ' ', t)   # pipe sizes are not water depths
    U = r'(ft\b|feet|foot|inch(?:es)?\b|in\.?(?= (?:of|deep)))'
    m = re.search(r'(\d+(?:\.\d+)?)\s*(?:-|to)\s*(\d+(?:\.\d+)?)\s*' + U, t)
    if m and float(m.group(1)) <= float(m.group(2)):
        u = FT if m.group(3).startswith('f') else IN; return 'Q', round(float(m.group(1)) * u, 2), round(float(m.group(2)) * u, 2)
    m = re.search(r'(\d+(?:\.\d+)?)\s*' + U, t)
    if m:
        u = FT if m.group(2).startswith('f') else IN; v = round(float(m.group(1)) * u, 2); return 'Q', v, v
    if 'headlight' in t: return 'R', 0.60, 0.80
    if re.search(r'half ?way up (the )?doors', t): return 'R', 0.40, 0.60
    if re.search(r'above (the )?tires', t): return 'R', 0.50, None
    if 'several feet' in t: return 'R', 0.60, None
    if 'submerged' in t and ('car' in t or 'vehicle' in t): return 'R', 0.50, None
    if re.search(r'overtop|breached (?:the )?road|over the road', t): return 'O', 0.01, None
    return 'S', None, None


LABEL_ROWS = {  # development-storm label rows whose wording says something about the water (from proto/data, chosen by wording only)
    'proto/data/labels_sep2023_leominster.csv': ['L005', 'L009', 'L013', 'L021', 'L028', 'L030', 'L046'],
    'proto/data/crowd_sep2023.csv': ['C011', 'C070', 'C079', 'C103', 'C107', 'C112', 'C113', 'C115', 'C121', 'C122'],
    'proto/data/labels_aug2021_worcester.csv': ['W001', 'W002', 'W013', 'W101'],
}
STORM_OF = {'labels_sep2023': 'sep2023', 'crowd_sep2023': 'sep2023', 'labels_aug2021': 'aug2021'}


def label_rows():
    out = []
    for f, ids in LABEL_ROWS.items():
        st = next(v for k, v in STORM_OF.items() if k in f); q = 'C' if 'crowd' in f else 'B'
        for r in csv.DictReader(open(os.path.join(ROOT, f))):
            if r['id'] not in ids: continue
            txt = (r.get('quote') or '') + ' ' + (r.get('name') or ''); rule, lo, hi = bound(txt)
            out.append(dict(id=r['id'], storm=st, place=f"{r.get('road') or ''}, {r.get('town') or ''}".strip(', '), lon=r.get('lon'), lat=r.get('lat'),
                            coord=r.get('coord_quality'), observed=(r.get('quote') or r.get('name'))[:240], rule=rule, depth_lo_m=lo, depth_hi_m=hi,
                            quality='A' if rule == 'Q' and 'wx1box' in (r.get('source_url') or '') else q, source=f"{os.path.basename(f)}; {r.get('source_url') or ''}"[:220]))
    return out


MEMA = [  # MEMA DR-4780 records (claude/model_colab/data/mema_dr4780_sites_2026-12-04.csv), rows that describe the water, Sept 2023
    ('MEMA-01', 'Route 2 at Route 12 interchange (Exit 99), Leominster', -71.76122, 42.54639, 'Several feet of water on Route 2; pumping (MassDOT D3 IDA)'),
    ('MEMA-02', '197 Upper North Row Rd, Sterling', -71.77880, 42.47698, 'Culvert overtopped the road; washout on downstream side (Sterling IDA + FEMA write-up)'),
    ('MEMA-03', 'Kingman Dr bridge over Fall Brook (L-08-036), Leominster', -71.77609, 42.52815, 'Water overtopped; railing and headwall damage (MassDOT D3 IDA)'),
    ('MEMA-04', '283 Redemption Rock Trail access road, Sterling', -71.81444, 42.44126, 'East Wachusett Brook overtopped the access road (Sterling IDA)'),
    ('MEMA-05', 'Exchange St bridge over Monoosnoc Brook (L-08-034), Leominster', -71.78195, 42.52889, 'Severe scour; bridge closed (MassDOT D3 IDA); see L046 for overtopping'),
    ('MEMA-06', 'Route 13 (Main St) Mead St to Hamilton St, Leominster', None, None, 'Water flowed along Route 13 for several days (MassDOT D3 IDA)'),
    ('MEMA-07', 'Rte 113 culvert (Unkety Brook), Pepperell', -71.532658, 42.669063, 'Undersized culvert backwater; water breached roadway (Pepperell PDA email)'),
    ('MEMA-08', 'Rte 2 WB at Jackson Rd, Harvard', None, None, 'Route 2 WB flooded; MassDOT pumped (MassDOT D3 IDA)'),
]


LOC = {'MEMA-01': 'from L009 (same place, wx1box report)', 'MEMA-03': 'NBI L080366RJ (docs/network/nbi_ma.json)', 'MEMA-05': 'from L046 (same bridge)',
       'MEMA-02': 'exact (town record)', 'MEMA-04': 'exact (town record)', 'MEMA-07': 'exact (town record)'}


def mema_rows():
    out = []
    for i, place, lo_, la_, txt in MEMA:
        rule, lo, hi = bound(txt)
        if i == 'MEMA-05': rule, lo, hi = 'S', None, None   # scour, not a water level
        out.append(dict(id=i, storm='sep2023', place=place, lon=lo_, lat=la_, coord=LOC.get(i, 'exact' if lo_ else 'to locate'), observed=txt, rule=rule,
                        depth_lo_m=lo, depth_hi_m=hi, quality='B', source='MEMA DR-4780 records (claude/model_colab/data/mema_dr4780_sites_2026-12-04.csv)'))
    return out


def marlborough_rows():
    """City of Marlborough reply (T. DiPersio, 1 Dec 2026) for 18 Aug 2023; site positions from docs/proto/marlborough/sites.json."""
    S = {s['id']: s for s in json.load(open(os.path.join(ROOT, 'docs', 'proto', 'marlborough', 'sites.json')))['sites']}
    words = {'M1': 'Mowry Brook overtopped Phelps St (damage)', 'M2': 'Royce Rd overtopped (debris-clogged culvert)', 'M3': 'Farm Rd overtopped (debris-clogged culvert; culvert damaged)',
             'M4': 'Drain surcharge at Ripley Rd / McGee Ave; road closed temporarily', 'M5': 'Drain surcharge at Hildreth St / Cook Ln; road closed temporarily',
             'M6': 'Drain surcharge at Farm Rd / Country Ln; road closed temporarily', 'M7': 'Drain surcharge on Maple St south of Framingham Rd; road closed temporarily',
             'M8': 'Drain surcharge at Glen St near Ripley Rd'}
    out = []
    for k, txt in words.items():
        s = S[k]; rule, lo, hi = bound(txt)
        out.append(dict(id=f'MARL-{k}', storm='aug2023b', place=s['label'], lon=s['lon'], lat=s['lat'], coord='site rule (docs/proto/marlborough/PREREG.md)',
                        observed=txt, rule=rule, depth_lo_m=lo, depth_hi_m=hi, quality='B', source='City of Marlborough Engineering (T. DiPersio), email 1 Dec 2026'))
    return out


def gauge_rows():
    """USGS gauges in the development storms: peak stage and rise above the lowest stage before the peak (river stage, not road depth)."""
    out = []
    for st in DEV:
        p = os.path.join(ROOT, 'docs', 'proto', 'obs', f'gauges_{st}.json')
        for g in json.load(open(p))['gauges']:
            if not g.get('peak_stage_ft') or not g.get('stage_ft'): continue
            pk_t, pk = g['peak_stage_ft']; ser = [v for v in g['stage_ft'] if v is not None]
            vals = [s[1] if isinstance(s, (list, tuple)) else s for s in ser]; vals = [v for v in vals if isinstance(v, (int, float))]
            if not vals: continue
            rise = round((pk - min(vals)) * FT, 2)
            out.append(dict(id=f"USGS-{g['site']}-{st}", storm=st, place=g['name'].title(), lon=g['lon'], lat=g['lat'], coord='exact',
                            observed=f"peak stage {pk:.2f} ft at {pk_t[:16]}; rise {rise:.2f} m above the lowest stage in the record window",
                            rule='G', depth_lo_m=rise, depth_hi_m=rise, quality='A', source=f'USGS instantaneous values ({os.path.relpath(p, ROOT)})'))
    return out


def cmd_build(a):
    rows = label_rows() + mema_rows() + marlborough_rows() + gauge_rows()
    od = os.path.join(ROOT, 'docs', 'proto', 'obs'); cols = ['id', 'storm', 'place', 'lon', 'lat', 'coord', 'observed', 'rule', 'depth_lo_m', 'depth_hi_m', 'quality', 'source']
    with open(os.path.join(od, 'depth_obs.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); [w.writerow({k: r.get(k) for k in cols}) for r in rows]
    json.dump(dict(rules=__doc__.split('Rules for the depth bound')[1].strip(), storms=DEV, rows=rows), open(os.path.join(od, 'depth_obs.json'), 'w'), indent=1)
    from collections import Counter
    print(len(rows), 'rows', Counter(r['rule'] for r in rows), Counter(r['storm'] for r in rows))
    for r in rows: print(r['id'], r['rule'], r['depth_lo_m'], r['depth_hi_m'], '|', r['observed'][:90])



def cmd_compare(a):
    """Reporting only (DEPTH_OBS.md 'Next'): for each located non-gauge row of the run's storm, the model at the road point nearest the
    observation within 30 m: depth = deployed closure depth grid (PROTO_RES_CONSISTENT, start-up removed); for O rows the crest-relative
    level = (model ground + peak depth) - highest unedited lidar cell (z_raw_max10). Result: inside / below / above the bound."""
    import numpy as np
    sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'sim', 'infra'))
    import impacts as IM, prototype as PT
    from pyproj import Transformer
    os.environ.setdefault('PROTO_RC_START_H', 'rain')
    J = json.load(open(os.path.join(ROOT, 'docs', 'proto', 'obs', 'depth_obs.json'))); S = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json')))
    tr = Transformer.from_crs(4326, 26986, always_xy=True); out = []
    R = IM.load_run(os.path.basename(a.run_dir.rstrip('/')), local=a.run_dir); m = R['meta']; He, info = PT.res_consistent_depth(R['H'], a.run_dir)
    ZR = np.load(os.path.join(a.run_dir, 'z_raw.npz')); zmax = ZR['z_raw_max10']; Z = R['Z']
    P = IM.road_points(S, m); x0, y0, x1, y1 = m['box']; res = m['res_m']
    from scipy.spatial import cKDTree
    T = cKDTree(np.c_[P['x'], P['y']])
    for r in J['rows']:
        if r['storm'] != a.storm or r['rule'] == 'G' or r['lon'] in (None, '') or r['lat'] in (None, ''): continue
        x, y = tr.transform(float(r['lon']), float(r['lat'])); row = dict(id=r['id'], rule=r['rule'], lo=r['depth_lo_m'], hi=r['depth_hi_m'])
        if not (x0 <= x < x1 and y0 <= y < y1): out.append(dict(row, result='outside the run box')); continue
        idx = T.query_ball_point([x, y], 30.0)
        if not idx: out.append(dict(row, result='no road point within 30 m')); continue
        i = min(idx, key=lambda k: (P['x'][k] - x) ** 2 + (P['y'][k] - y) ** 2); rr, cc = int(P['r'][i]), int(P['c'][i])
        d = float(He[rr, cc]); crest = float(Z[rr, cc] + R['H'][rr, cc] - zmax[rr, cc]) if Z is not None else None
        v = crest if r['rule'] == 'O' else d
        v = None if v is None else round(v, 3)
        lo, hi = r['depth_lo_m'], r['depth_hi_m']
        if r['rule'] == 'S': res_ = 'wet (>= 5 cm)' if d >= 0.05 else 'dry (< 5 cm)'
        elif v is None: res_ = 'no crest data'
        elif lo is not None and v < lo: res_ = 'below'
        elif hi is not None and v > hi: res_ = 'above'
        else: res_ = 'inside'
        out.append(dict(row, model_depth_m=round(d, 3), model_crest_rel_m=None if crest is None else round(crest, 3), dist_m=round(float(np.hypot(P['x'][i] - x, P['y'][i] - y)), 1),
                        segment=int(P['seg'][i]), result=res_))
    J2 = dict(run=os.path.basename(a.run_dir.rstrip('/').rsplit('/out', 1)[0]), storm=a.storm, res_m=res, rc=info, rows=out,
              note='reporting only; Sept 2023 is the calibration storm')
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True); json.dump(J2, open(a.out, 'w'), indent=1, default=float)
    from collections import Counter
    print(a.storm, Counter(o['result'] for o in out)); [print(o) for o in out]

def selftest():
    assert bound('3 feet of water across all of Rte 2') == ('Q', 0.91, 0.91)
    assert bound('4-6 ft floodwater on Route 2') == ('Q', 1.22, 1.83)
    assert bound('6-8 in of flowing water') == ('Q', 0.15, 0.2)
    assert bound('flooded headlight deep')[0] == 'R' and bound('Deep water half way up doors')[1] == 0.40
    assert bound('Four cars were submerged by fast-rising water')[1] == 0.50 and bound('Several feet of water on Route 2')[1] == 0.60
    assert bound('Route 2 Eastbound at Exit 99 - 3 feet of water') == ('Q', 0.91, 0.91) and bound('30 in CMP culvert compromised; water overtopped road')[0] == 'O'
    assert bound('Four cars on Route 20 in Worcester were submerged')[0] == 'R' and bound('water breached roadway')[0] == 'O'
    assert bound('The brook overtopped the bridge')[0] == 'O' and bound('Flooding (High/Deep Water)')[0] == 'S'
    print('selftest ok')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    sp.add_parser('build'); sp.add_parser('selftest')
    p = sp.add_parser('compare'); p.add_argument('--run-dir', required=True); p.add_argument('--storm', required=True); p.add_argument('--out', required=True)
    a = ap.parse_args()
    {'build': cmd_build, 'compare': cmd_compare, 'selftest': lambda a: selftest()}[a.cmd](a)
