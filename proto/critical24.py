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
    python proto/critical24.py extras          # Op note 34: shadow_kofn.csv per freeze folder, and freeze/list_a_upto_<cycle>.csv and (FREEZE_B1) list_b_upto_<cycle>.csv (new files only)
    python proto/critical24.py selftest
"""
import os, sys, csv, json, glob, argparse, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
AR = os.path.join(ROOT, 'docs', 'proto', 'archive', '20261224_arc20261224', 'forecast')
# FREEZE28 (25 Dec 2026): the same freeze for the 28 Dec test.  FREEZE_AR=auto28 reads list (a) and gate towns from the 28 Dec storm's
# archive folder once storm_archive.py has made one (newest docs/proto/archive/*_arc2026122[7-9]*/forecast or *_arc2026123*); until then
# list (a) is empty and FREEZE.json says so.  FREEZE_OUT puts the freeze folders in a fixed place whatever the archive folder is called.
# FREEZE_GLOB picks the readouts (default: the 24 Dec cycles).  With no FREEZE_* set, the 24 Dec behaviour is unchanged.
if os.environ.get('FREEZE_AR') == 'auto28':
    _c = sorted(glob.glob(os.path.join(ROOT, 'docs', 'proto', 'archive', '*_arc2026122[7-9]*', 'forecast')) +
                glob.glob(os.path.join(ROOT, 'docs', 'proto', 'archive', '*_arc2026123*', 'forecast')))
    AR = _c[-1] if _c else os.path.join(ROOT, 'docs', 'proto', 'archive', 'NO_28DEC_ARCHIVE_YET')
OUT = os.environ.get('FREEZE_OUT') and os.path.join(ROOT, os.environ['FREEZE_OUT']) or os.path.join(AR, 'freeze')
GLOB = os.environ.get('FREEZE_GLOB', 'top3pct_2026122[3-6]*')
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
    od = os.path.join(OUT, cyc); os.makedirs(od, exist_ok=True)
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
                gate_towns=len(towns), static_list=os.path.relpath(STATIC, ROOT), list_a_source=os.path.relpath(AR, ROOT),
                check_ii=dict(segments_total_ok=T.get('segments_total') == 45099, budget_ok=T.get('budget') == 1353),
                check_iii_static_rows=len(D), rule='PREREG rules 4-5; Op note 33 (FREEZE24); rule 4 picks the ranking run after onset')
    json.dump(meta, open(os.path.join(od, 'FREEZE.json'), 'w'), indent=1)
    print(cyc, meta['counts'], 'segments_total', meta['segments_total'], 'budget', meta['budget'], 'listed', meta['listed'])
    return meta


def cmd_build(a):
    tr = _tr()
    cycles = a.cycles.split(',') if a.cycles else sorted(os.path.basename(p)[8:] for p in glob.glob(os.path.join(TURING, GLOB)))
    done = []
    for c in cycles:
        if not (c.isdigit() and len(c) == 10): continue
        if not os.path.exists(os.path.join(TURING, f'top3pct_{c}', 'top3pct.json')): print(c, 'no readout yet'); continue
        if os.path.exists(os.path.join(OUT, c, 'FREEZE.json')) and not a.cycles: continue     # a freeze is never rewritten
        done.append(build_one(c, tr))
    print(len(done), 'freeze folder(s) written')


# ---- Op note 34 (24 Dec 2026): files added beside the freeze folders; existing files are never rewritten
def shadow_rows(cyc):
    """Full shadow k-of-n for a cycle: the Turing dump (docs/proto/turing/kofn_<cycle>/kofn.json) if present, else the site's roads.json
    when the shadow status on main is that cycle with its map done (roads.json holds k only for segments in the m0 map)."""
    kp = os.path.join(TURING, f'kofn_{cyc}', 'kofn.json')
    if os.path.exists(kp):
        K = json.load(open(kp))
        nf = sum((K.get('finished') or {}).values()); nm = K.get('n_members')
        if not nm or nf < nm: return None, dict(waiting=f'Turing copy has {nf} of {nm} members')   # KOFN_PARTIAL1: full ensemble only
        return [[e['segment'], e.get('road') or '', e.get('town') or '', e['k'], e.get('n'), e.get('class')] for e in K['segments']], \
               dict(source=os.path.relpath(kp, ROOT), likely=K.get('likely'), possible=K.get('possible'))
    st = os.path.join(ROOT, 'docs', 'site', 'data', 'forecast_d3_status.json'); S = json.load(open(st))
    if ''.join(c for c in S.get('issued', '') if c.isdigit())[:10] != cyc or S.get('map_pending'): return None, None
    tu = S.get('turing') or {}
    if not tu.get('n_members') or (tu.get('finished_members') or 0) < tu['n_members']:          # KOFN_PARTIAL1 (24 Dec): full ensemble only
        return None, dict(waiting=f"status has {tu.get('finished_members')} of {tu.get('n_members')} members")
    R = json.load(open(os.path.join(ROOT, 'docs', 'site', 'data', 'forecast_d3', 'roads.json')))
    kn = max((f['properties'].get('kn') or 0 for f in R['features']), default=0)
    if kn < tu['n_members']:        # 24 Dec 05:16Z: the status said 8 of 8 while roads.json was still the 3-member map (MAP_RACE1)
        return None, dict(waiting=f"roads.json has kn {kn} of {tu['n_members']} members")
    rows = [[int(f.get('id')), f['properties'].get('n') or '', f['properties'].get('t') or '', f['properties']['k'], f['properties'].get('kn'),
             'likely' if f['properties']['k'] >= 2 else 'possible'] for f in R['features'] if (f['properties'].get('k') or 0) >= 1]
    return rows, dict(source='docs/site/data/forecast_d3/roads.json (map of the shadow status built %s)' % S.get('built'),
                      likely=S.get('likely_closed'), possible=S.get('possible'))


def lista_snapshot(tr):
    cycles = sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(AR, '20*', 'kofn.csv')))
    if not cycles: return None
    out = os.path.join(OUT, f'list_a_upto_{cycles[-1]}.csv')
    if os.path.exists(out): return None
    A = list_a(tr); os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', newline='') as f:
        w = csv.writer(f); w.writerow(COLS); [w.writerow(r) for r in A]
    print('list (a) snapshot', os.path.basename(out), len(A), 'rows from', cycles); return out


def listb_snapshot():
    """FREEZE_B1 (27 Dec 2026): list (b) as it stands, beside the freeze folders (new files only), like list (a): a freeze written before the
    storm archive exists has an empty list (b) and is never rewritten, so the repeat-flood sites of the archived gate towns are kept here."""
    cycles = sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(AR, '20*', 'gate.json')))
    if not cycles: return None
    out = os.path.join(OUT, f'list_b_upto_{cycles[-1]}.csv')
    if os.path.exists(out): return None
    towns = gate_towns(); B = list_b(towns); os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', newline='') as f:
        w = csv.writer(f); w.writerow(COLS); [w.writerow(r) for r in B]
    print('list (b) snapshot', os.path.basename(out), len(B), 'rows from', len(towns), 'gate towns,', len(cycles), 'cycles'); return out


def turing_rows(cyc):
    kp = os.path.join(TURING, f'kofn_{cyc}', 'kofn.json')
    if not os.path.exists(kp): return None, None
    K = json.load(open(kp)); nf = sum((K.get('finished') or {}).values()); nm = K.get('n_members')
    if not nm or nf < nm: return None, None      # rows themselves may carry n < 8 (segments only one member's box covers): kept as they are
    return [[e['segment'], e.get('road') or '', e.get('town') or '', e['k'], e.get('n'), e.get('class')] for e in K['segments']], \
           dict(source=os.path.relpath(kp, ROOT), likely=K.get('likely'), possible=K.get('possible'), finished=nf, n_members=nm)


def cmd_extras(a):
    tr = _tr(); lista_snapshot(tr)
    if os.environ.get('FREEZE_AR') == 'auto28': listb_snapshot()     # FREEZE_B1: the 28 Dec test only; the 24 Dec folders get no new file
    for d in sorted(glob.glob(os.path.join(OUT, '20*'))):      # Op note 37: the Turing copy, always beside, never rewritten
        cyc = os.path.basename(d); out = os.path.join(d, 'shadow_kofn_turing.csv')
        if os.path.exists(out): continue
        rows, meta = turing_rows(cyc)
        if rows is None: continue
        with open(out, 'w', newline='') as f:
            w = csv.writer(f); w.writerow(['segment', 'road', 'town', 'k', 'n', 'class']); [w.writerow(r) for r in rows]
        meta.update(rows=len(rows), likely_rows=sum(r[3] >= 2 for r in rows), possible_rows=sum(r[3] == 1 for r in rows))
        json.dump(meta, open(out[:-4] + '.json', 'w'), indent=1); print(cyc, 'shadow_kofn_turing', meta)
    for d in sorted(glob.glob(os.path.join(OUT, '20*'))):
        cyc = os.path.basename(d); out = os.path.join(d, 'shadow_kofn.csv')
        if os.path.exists(out):
            # KOFN_PARTIAL1: a file written from a partial ensemble (n < 8 on its rows) stays as it is; the full one goes beside it
            ns = {r['n'] for r in csv.DictReader(open(out))}
            if all(n.isdigit() and int(n) >= 8 for n in ns): continue
            out = os.path.join(d, 'shadow_kofn_full.csv')
            if os.path.exists(out): continue
        rows, meta = shadow_rows(cyc)
        if rows is None: print(cyc, 'no full shadow k-of-n available yet', (meta or {}).get('waiting', '')); continue
        with open(out, 'w', newline='') as f:
            w = csv.writer(f); w.writerow(['segment', 'road', 'town', 'k', 'n', 'class']); [w.writerow(r) for r in rows]
        nl, npo = sum(r[3] >= 2 for r in rows), sum(r[3] == 1 for r in rows)
        meta.update(rows=len(rows), likely_rows=nl, possible_rows=npo, shortfall_likely=(meta['likely'] or 0) - nl, shortfall_possible=(meta['possible'] or 0) - npo)
        json.dump(meta, open(out[:-4] + '.json', 'w'), indent=1); print(cyc, os.path.basename(out), meta)


def selftest():
    tr = _tr()
    assert len(list_d(tr)) == sum(1 for _ in open(STATIC)) - 1
    A = list_a(tr); assert all(r[0].startswith('a_model_') for r in A)
    B = list_b({'Auburn'}); assert all(r[2] == 'Auburn' for r in B)
    import tempfile
    t = tempfile.mkdtemp(); os.makedirs(os.path.join(t, 'kofn_2099010100'))
    json.dump(dict(n_members=8, finished=dict(b1=3), segments=[dict(segment=1, k=1, n=3, **{'class': 'possible'})]), open(os.path.join(t, 'kofn_2099010100', 'kofn.json'), 'w'))
    global TURING; keep = TURING; TURING = t
    r, m = shadow_rows('2099010100'); TURING = keep
    assert r is None and 'waiting' in m, (r, m)                      # KOFN_PARTIAL1: 3 of 8 members writes nothing
    global AR, OUT; ka, ko = AR, OUT; AR = tempfile.mkdtemp(); OUT = os.path.join(AR, 'freeze'); os.makedirs(os.path.join(AR, '2099010100'))
    json.dump(dict(towns_over=['Auburn']), open(os.path.join(AR, '2099010100', 'gate.json'), 'w'))
    pb = listb_snapshot(); nb = sum(1 for _ in open(pb)) - 1; again = listb_snapshot(); AR, OUT = ka, ko
    assert pb.endswith('list_b_upto_2099010100.csv') and nb == len(B) and again is None, (pb, nb, len(B))   # FREEZE_B1: written once, never rewritten
    print('critical24 selftest ok:', len(A), 'a rows;', len(list_d(tr)), 'd rows;', len(gate_towns()), 'gate towns')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('build'); p.add_argument('--cycles', default='')
    sp.add_parser('selftest'); sp.add_parser('extras')
    a = ap.parse_args(); {'build': cmd_build, 'extras': cmd_extras, 'selftest': lambda a: selftest()}[a.cmd](a)
