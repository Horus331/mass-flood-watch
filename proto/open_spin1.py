"""OPEN_SPIN1 (28 Dec PREREG Op note 70; BACKLOG 30 Dec): the open-storm runs (open_base_v1) start cold at t0, while the live forecast has
run a 12 h lead-in on measured rain since 8 Nov (LF_SPINUP_H=12; w9 applies that key to HRRR cycles only, so the hindcast route is an
earlier T0).  Storms with rain in their first hours put start-up water on the roads.  Correction, not a tuning: no gain is claimed.

    python proto/open_spin1.py turing open_spin1_list   (Turing, site_readout SCRIPT=open_spin1) -> results/open_spin1_list/list.json
    python proto/open_spin1.py make                     -> proto/turing/plans/open_spin1_v1.json from docs/proto/turing/open_spin1_list/list.json
    python proto/open_spin1.py selftest
List rule (fixed before reading): every open_base_v1 storm with a kept run whose cumulative box-mean rain (rainstats hourly_mean) reaches
1 mm by hour 3; storms re-run in open_a2_v1 or open_a3_v1 are listed but not re-run here.  Re-run: same box, same pin, T0 = t0 - 12 h,
HOURS = hours + 12, everything else as open_base_v1.
"""
import json, os, sys, datetime as dt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLANS = os.path.join(ROOT, 'proto', 'turing', 'plans')
LEAD_H = 12


def first_mm(hm, mm=1.0):
    c = 0.0
    for i, v in enumerate(hm):
        c += float(v or 0)
        if c >= mm: return i + 1
    return None


def turing(name):
    import numpy as np
    P = json.load(open(os.path.join(PLANS, 'open_base_v1.json'))); root = os.path.join(os.environ['LF_WORK'], P['results_root']); rows = []
    for t in P['tasks']:
        out = os.path.join(root, f"work_{t['name']}", f"run_{t['storm']}_proto_{t['name']}", 'out'); f = os.path.join(out, 'rainstats.npz')
        if not os.path.exists(f): rows.append(dict(storm=t['storm'], skip='no kept run')); continue
        hm = [round(float(x), 3) for x in np.load(f)['hourly_mean']]
        rows.append(dict(storm=t['storm'], first_1mm_h=first_mm(hm), first6_mm=hm[:6], total_mean_mm=round(sum(hm), 1)))
    R = os.path.join('results', name); os.makedirs(R, exist_ok=True)
    json.dump(dict(rule='OPEN_SPIN1 list (proto/open_spin1.py)', rows=rows), open(os.path.join(R, 'list.json'), 'w'), indent=1)
    print(sum(1 for r in rows if (r.get('first_1mm_h') or 99) <= 3), 'of', len(rows), 'reach 1 mm by hour 3')


def make():
    L = json.load(open(os.path.join(ROOT, 'docs', 'proto', 'turing', 'open_spin1_list', 'list.json')))['rows']
    P = json.load(open(os.path.join(PLANS, 'open_base_v1.json')))
    cat = {e['id']: e for e in json.load(open(os.path.join(ROOT, 'docs', 'proto', 'obs', 'catalog_open.json')))['events']}
    redone = {t['storm'][:-2] for p in ('open_a2_v1.json', 'open_a3_v1.json') for t in json.load(open(os.path.join(PLANS, p)))['tasks']}
    pick = [r['storm'] for r in L if (r.get('first_1mm_h') or 99) <= 3]
    tasks = []
    for t in P['tasks']:
        if t['storm'] not in pick or t['storm'] in redone: continue
        e = cat[t['storm']]; t0 = dt.datetime.strptime(t['env'].get('T0') or e['t0'], '%Y-%m-%dT%H:%MZ') - dt.timedelta(hours=LEAD_H)
        H = int(t['env'].get('HOURS') or e['hours']) + LEAD_H
        tasks.append(dict(t, name=t['name'].replace('open1_', 'spin1_'), env=dict(t['env'], T0=t0.strftime('%Y-%m-%dT%H:%MZ'), HOURS=str(H)),
                          role=t.get('role', '') + '; OPEN_SPIN1 12 h lead-in'))
    Q = dict(P, id='open_spin1_v1', about='OPEN_SPIN1 (28 Dec PREREG Op note 70): open_base_v1 storms with 1 mm of box rain by hour 3, re-run with a 12 h lead-in (T0 - 12 h, HOURS + 12)',
             results_root='open_spin1_v1', dest='docs/proto/events_open/spin1_v1', tasks=tasks, listed=pick, skipped_a2_a3=sorted(set(pick) & redone))
    sys.path.insert(0, os.path.join(ROOT, 'proto', 'turing')); import inlets_plan as IP; IP.check(Q)
    json.dump(Q, open(os.path.join(PLANS, 'open_spin1_v1.json'), 'w'), indent=1); print(len(pick), 'listed,', len(tasks), 'to re-run, skipped (a2/a3):', Q['skipped_a2_a3'])


def selftest():
    assert first_mm([0, 0.4, 0.7, 5]) == 3 and first_mm([0.2] * 4) is None and first_mm([1.2]) == 1
    print('open_spin1 selftest ok')


if __name__ == '__main__':
    a = sys.argv[1:] or ['selftest']
    turing(a[1]) if a[0] == 'turing' else make() if a[0] == 'make' else selftest()
