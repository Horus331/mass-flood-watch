"""FREEZE24 (24 Dec 2026 forward test, docs/proto/prospective/dec2026_24/PREREG.md rules 4-5, Op note 33): build the dated freeze files
from what is on main, with no re-ranking.

For every Turing readout docs/proto/turing/top3pct_<cycle>/top3pct.json (the rule-4 top 3 % of that cycle's District run, m0) that has no
freeze folder yet, write docs/proto/archive/20261224_arc20261224/forecast/freeze/<cycle>/:
  top3pct.csv   proto/top3pct_csv.py on that readout (run id, commit, onset frame, segments_total, budget, listed share)
  CRITICAL.csv  rule 5 lists, as the 14 Dec file: source,id,town,road,lon,lat
                (a) every segment classed likely or possible in any archived public cycle so far (archive forecast/<cycle>/kofn.csv)
                (b) the MassDOT repeat-flood sites (proto/data/massdot_repeat_flood_d3.csv) whose town is in any archived cycle's gate list
                (c) this readout's top 3 % list
                (d) the static H x V x C top 3 % (STATIC_TOP3.csv, frozen 18 Dec)
  FREEZE.json   counts, the inputs used and their paths; the git commit time of the folder is the freeze time (PREREG check i)
Rule 4 picks the ranking run after onset; this script never picks.
    python proto/critical24.py build [--cycles 2026122318,...]
    python proto/critical24.py selftest
"""
import os, sys, csv, json, glob, argparse, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
AR = os.path.join(ROOT, 'docs', 'proto', 'archive', '20261224_arc20261224', 'forecast')
STATIC = os.path.join(ROOT, 'docs', 'proto', 'prospective', 'dec2026_24', 'STATIC_TOP3.csv')
REPEAT = os.path.join(ROOT, 'proto', 'data', 'massdot_repeat_flood_d3.csv')
TURING = os.path.join(ROOT, 'docs', 'proto', 'turing')
COLS = ['source', 'id', 'town', 'road', 'lon', 'lat']


def _tr():
    from pyproj import Transformer
    return Transformer.from_crs(26986, 4326, always_xy=True)


def list_a(tr):
    rows = []
    for d in sorted(glob.glob(os.path.join(AR, '20*'))):
        cyc = os.path.basename(d); k = os.path.join(d, 'kofn.csv')
        if not (cyc.isdigit() and len(cyc) == 10 and os.path.exists(k)): continue
        for r in csv.DictReader(open(k)):
            if r.get('cls') not in ('likely', 'possible'): continue
            lo, la = tr.transform(float(r['x']), float(r['y']))
            rows.append([f"a_model_{r['cls']}_{cyc}", int(r['segment']), r['town'], r['road'], round(lo, 6), round(la, 6)])
    return rows


def gate_towns():
    T = set()
    for g in glob.glob(os.path.join(AR, '*', 'gate.json')):
        try: T |= set(json.load(open(g)).get('towns_over') or [])
        except Exception: pass
    return T


def list_b(towns):
    return [['b_massdot_repeat_site', r['id'], r['town'], (r['route'] + ' ' + r['location']).strip(), float(r['lon']), float(r['lat'])]
            for r in csv.DictReader(open(REPEAT)) if r['town'] in towns]


def list_c(csvp, cyc):
    return [[f'c_top3pct_{cyc}', int(r['segment']), r['town'], r['road'], r['lon'], r['lat']] for r in csv.DictReader(open(csvp))]


def list_d(tr):
    out = []
    for r in csv.DictReader(open(STATIC)):
        lo, la = tr.transform(float(r['cx']), float(r['cy']))
        out.append(['d_static_top3', int(r['segment']), r['town'], r['road'], round(lo, 6), round(la, 6)])
    return out


def build_one(cyc, tr):
    src = os.path.join(TURING, f'top3pct_{cyc}', 'top3pct.json')
    od = os.path.join(AR, 'freeze', cyc); os.makedirs(od, exist_ok=True)
    tcsv = os.path.join(od, 'top3pct.csv')
    subprocess.run([sys.executable, os.path.join(HERE, 'top3pct_csv.py'), src, tcsv], check=True, cwd=ROOT)
    T = json.load(open(src)); towns = gate_towns()
    A, B, C, D = list_a(tr), list_b(towns), list_c(tcsv, cyc), list_d(tr)
    with open(os.path.join(od, 'CRITICAL.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(COLS); [w.writerow(r) for r in A + B + C + D]
    meta = dict(cycle=cyc, readout=os.path.relpath(src, ROOT), run=T.get('run'), member=T.get('member'), commit=T.get('commit'),
                onset_frame=T.get('onset_frame'), segments_total=T.get('segments_total'), budget=T.get('budget'), listed=T.get('listed'),
                listed_share=T.get('listed_share'), counts=dict(a=len(A), b=len(B), c=len(C), d=len(D)),
                archived_cycles=sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(AR, '*', 'kofn.csv'))),
                gate_towns=len(towns), static_list=os.path.relpath(STATIC, ROOT),
                check_ii=dict(segments_total_ok=T.get('segments_total') == 45099, budget_ok=T.get('budget') == 1353),
                check_iii_static_rows=len(D), rule='PREREG rules 4-5; Op note 33 (FREEZE24); rule 4 picks the ranking run after onset')
    json.dump(meta, open(os.path.join(od, 'FREEZE.json'), 'w'), indent=1)
    print(cyc, meta['counts'], 'segments_total', meta['segments_total'], 'budget', meta['budget'], 'listed', meta['listed'])
    return meta


def cmd_build(a):
    tr = _tr()
    cycles = a.cycles.split(',') if a.cycles else sorted(os.path.basename(p)[8:] for p in glob.glob(os.path.join(TURING, 'top3pct_2026122[3-6]*')))
    done = []
    for c in cycles:
        if not (c.isdigit() and len(c) == 10): continue
        if not os.path.exists(os.path.join(TURING, f'top3pct_{c}', 'top3pct.json')): print(c, 'no readout yet'); continue
        if os.path.exists(os.path.join(AR, 'freeze', c, 'FREEZE.json')) and not a.cycles: continue     # a freeze is never rewritten
        done.append(build_one(c, tr))
    print(len(done), 'freeze folder(s) written')


def selftest():
    tr = _tr()
    assert len(list_d(tr)) == sum(1 for _ in open(STATIC)) - 1
    A = list_a(tr); assert all(r[0].startswith('a_model_') for r in A)
    B = list_b({'Auburn'}); assert all(r[2] == 'Auburn' for r in B)
    print('critical24 selftest ok:', len(A), 'a rows;', len(list_d(tr)), 'd rows;', len(gate_towns()), 'gate towns')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('build'); p.add_argument('--cycles', default='')
    sp.add_parser('selftest')
    a = ap.parse_args(); {'build': cmd_build, 'selftest': lambda a: selftest()}[a.cmd](a)
