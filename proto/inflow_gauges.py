"""Secondary (diagnostic) readout of the river-inflow test, docs/proto/inflow/PREREG.md: gauges and inflow coverage.

    python proto/inflow_gauges.py [--dir docs/proto/inflow/inflow_v1]   -> <dir>/gauges.json, <dir>/gauges.md
Gauge-storm pairs: each run's score.json (proto/score.py); a gauge counts when its observed rise is >= 0.05 m in both arms' files; a modelled
rise below 0.01 m is set to 0.01 m (as coldseason).  Per arm: median modelled / observed rise and median |ln(ratio)|, on the held-out 23
and on the development storms separately, and by drainage area (< 100, 100-300, > 300 km2).  Coverage: from flood_meta.json 'inflows'
(entries found, entries with a donor, sources written, upstream km2 fed).  Nothing here decides adoption (PROTOCOL v2 §5a does).
"""
import argparse, glob, json, math, os, re, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
NAME = re.compile(r'^inf1_(?P<storm>[a-z]{3}20\d\d[a-z]?)_[a-z]+_20m_(?P<arm>base|inflow)$')
DEV = ('sep2023', 'aug2021')


def rises(r):
    p = os.path.join(r, 'score.json')
    if not os.path.exists(p): return {}
    return {g['site']: (g.get('obs_rise_m'), g.get('model_rise_m'), g.get('drain_km2')) for g in json.load(open(p)).get('gauges', [])}


def coverage(r):
    p = os.path.join(r, 'flood_meta.json')
    if not os.path.exists(p): return None
    i = json.load(open(p)).get('inflows')
    if not isinstance(i, dict): return dict(sources=0, note=str(i)[:80])
    E = i.get('report', i).get('entries', []) if isinstance(i, dict) else []
    k = [e for e in E if e.get('donor')]
    return dict(sources=i.get('n_sources', i.get('n')), entries=len(E), with_donor=len(k),
                km2_fed=round(sum(e.get('up_km2') or 0 for e in k), 1), km2_found=round(sum(e.get('up_km2') or 0 for e in E if not e.get('nested')), 1))


def summ(rows):
    if not rows: return None
    out = {}
    for arm in ('base', 'inflow'):
        R = [max(m[arm], 0.01) / o for o, m, a in rows]
        out[arm] = dict(n=len(R), median_ratio=round(st.median(R), 3), median_abs_ln=round(st.median(abs(math.log(x)) for x in R), 3))
    return out


def main(d):
    runs = {}
    for r in sorted(glob.glob(os.path.join(d, 'inf1_*'))):
        m = NAME.match(os.path.basename(r))
        if m: runs[(m['storm'], m['arm'])] = r
    storms = sorted({s for s, a in runs if (s, 'base') in runs and (s, 'inflow') in runs})
    pairs, cov = [], {}
    for s in storms:
        B, I = rises(runs[(s, 'base')]), rises(runs[(s, 'inflow')]); cov[s] = coverage(runs[(s, 'inflow')])
        for g in sorted(set(B) & set(I)):
            ob, mb, a = B[g]; oi, mi, _ = I[g]
            if ob is None or mb is None or mi is None or ob < 0.05: continue
            pairs.append(dict(storm=s, site=g, drain_km2=a, obs=ob, base=mb, inflow=mi))
    rows = lambda f: [(p['obs'], p, p['drain_km2']) for p in pairs if f(p)]
    big = lambda lo, hi: (lambda p: p['storm'] not in DEV and p['drain_km2'] is not None and lo <= p['drain_km2'] < hi)
    J = dict(storms=storms, heldout=summ(rows(lambda p: p['storm'] not in DEV)), development=summ(rows(lambda p: p['storm'] in DEV)),
             heldout_by_area={k: summ(rows(big(lo, hi))) for k, (lo, hi) in {'lt100': (0, 100), '100_300': (100, 300), 'gt300': (300, 1e9)}.items()},
             coverage=cov, pairs=pairs)
    json.dump(J, open(os.path.join(d, 'gauges.json'), 'w'), indent=1)
    L = ['# River inflow: gauge diagnostic (not the decision)', '', '| set | arm | n | median model / observed rise | median abs ln |', '|---|---|---|---|---|']
    for k in ('heldout', 'development'):
        for arm in ('base', 'inflow'):
            x = (J[k] or {}).get(arm)
            if x: L.append(f"| {k} | {arm} | {x['n']} | {x['median_ratio']} | {x['median_abs_ln']} |")
    for k, v in J['heldout_by_area'].items():
        for arm in ('base', 'inflow'):
            if v: L.append(f"| held-out, area {k} km2 | {arm} | {v[arm]['n']} | {v[arm]['median_ratio']} | {v[arm]['median_abs_ln']} |")
    L += ['', '| storm | sources | entries (with donor) | km2 fed / found |', '|---|---|---|---|']
    for s, c in cov.items():
        if c: L.append(f"| {s} | {c.get('sources')} | {c.get('entries')} ({c.get('with_donor')}) | {c.get('km2_fed')} / {c.get('km2_found')} |")
    open(os.path.join(d, 'gauges.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--dir', default=os.path.join(ROOT, 'docs', 'proto', 'inflow', 'inflow_v1')); main(ap.parse_args().dir)
