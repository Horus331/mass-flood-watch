"""WIN24_GAP1 (24 Dec PREREG Op note 87): collect the archive label sources (LSR, MassDOT events log, SeeClickFix; same filters as
storm_archive.py labels) for a storm over a given UTC window into its own file, without touching the storm archive or its labels file.
Prints only the output path, so nothing about the reports is shown before the read date.

    python proto/labels_window.py --storm arc20261224 --t0 2026-12-24T00:00Z --t1 2026-12-24T10:00Z --out proto/data/labels_arc20261224_gap0010_auto.csv
"""
import os, sys, argparse
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import storm_archive as SA


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--storm'); ap.add_argument('--root', default='docs/proto/archive')
    ap.add_argument('--t0'); ap.add_argument('--t1'); ap.add_argument('--out')
    ap.add_argument('--towns', default='', help='TOWNS4_BACKFILL: keep only reports in these towns (comma list)'); a = ap.parse_args()
    keep = {t.strip().upper() for t in a.towns.split(',') if t.strip()}
    S = SA.find_storm(a.root, a.storm); w0, w1 = SA.utc(a.t0), SA.utc(a.t1); rows = []; ok = {}
    for name, fn in (('LSR', SA.lab_lsr), ('MassDOT', SA.lab_massdot), ('SeeClickFix', SA.lab_scf)):
        try:
            R, M = fn(S, w0, w1); ok[name] = bool(M.get('ok', True))
            if keep: R = [r for r in R if str(r.get('town') or '').upper() in keep]
            raw = [x for x in (M.get('raw') or []) if not keep or str(SA.town_of(float(x['LON']), float(x['LAT'])) or '').upper() in keep] if name == 'LSR' else []
            if name == 'LSR' and keep: M['raw'] = raw      # with --towns, the side file holds only those towns' raw rows (it may be empty)
            if name == 'LSR' and M.get('raw'): SA.write_csv(a.out.replace('_auto.csv', '_lsr_raw.csv'), M['raw'], list(M['raw'][0].keys()))   # SNAP_SCORE1: source points
        except Exception as e: R = []; ok[name] = False
        rows += R
    for i, r in enumerate(rows): r['id'] = f"{S['id'].upper()}-GAP-{i + 1:03d}"
    SA.write_csv(a.out, rows, SA.COLS)
    print('written', a.out, 'sources ok:', ok)


if __name__ == '__main__':
    main()
