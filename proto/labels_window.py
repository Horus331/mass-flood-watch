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
    ap.add_argument('--t0'); ap.add_argument('--t1'); ap.add_argument('--out'); a = ap.parse_args()
    S = SA.find_storm(a.root, a.storm); w0, w1 = SA.utc(a.t0), SA.utc(a.t1); rows = []; ok = {}
    for name, fn in (('LSR', SA.lab_lsr), ('MassDOT', SA.lab_massdot), ('SeeClickFix', SA.lab_scf)):
        try:
            R, M = fn(S, w0, w1); ok[name] = bool(M.get('ok', True))
            if name == 'LSR' and M.get('raw'): SA.write_csv(a.out.replace('_auto.csv', '_lsr_raw.csv'), M['raw'], list(M['raw'][0].keys()))   # SNAP_SCORE1: source points
        except Exception as e: R = []; ok[name] = False
        rows += R
    for i, r in enumerate(rows): r['id'] = f"{S['id'].upper()}-GAP-{i + 1:03d}"
    SA.write_csv(a.out, rows, SA.COLS)
    print('written', a.out, 'sources ok:', ok)


if __name__ == '__main__':
    main()
