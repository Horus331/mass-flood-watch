"""List (d) of docs/proto/prospective/dec2026_24/PREREG.md: the static H x V x C top 3 % of District 3 road segments, frozen before the storm.

Score (proto/static_compare.py, unchanged): (FEMA SFHA share / 100 + [HAND <= H*]) x vulnerability x log10(1 + AADT), H* from
docs/proto/scoring/benchmark_v3.json, vulnerability 0.7 arterial / 0.4 highway / 1.0 other (proto/bench_v3.features). Static fields come
from the whole-District features file (no rain). Ties at the cut are broken by segment id, ascending.

    python proto/prospective_static_list.py [--features docs/proto/turing/d3_sep2023_t2/features_sep2023.csv] --out <csv>
"""
import argparse, csv, json, math, os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = dict(arterial=0.7, highway=0.4)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--features', default='docs/proto/turing/d3_sep2023_t2/features_sep2023.csv')
    ap.add_argument('--out', default='docs/proto/prospective/dec2026_24/STATIC_TOP3.csv'); ap.add_argument('--share', type=float, default=0.03)
    a = ap.parse_args()
    H = json.load(open(os.path.join(ROOT, 'docs/proto/scoring/benchmark_v3.json')))['tuning']['thresholds']['Hstar']
    SF = json.load(open(os.path.join(ROOT, 'docs/proto/static/static_flags.json')))['categories'].get('fema_sfha', {})
    rows = []
    for r in csv.DictReader(open(os.path.join(ROOT, a.features))):
        g = lambda k, d=0.0: float(r[k]) if r.get(k) not in (None, '') else d
        s = int(r['segment']); sf = float(SF.get(str(s), 0.0))
        b6 = (sf / 100.0 + (g('hand_m', 20.0) <= H)) * V.get(r.get('road_class', ''), 1.0) * math.log10(1 + g('aadt'))
        rows.append((b6, s, r.get('road', ''), r.get('town', ''), r.get('road_class', ''), sf, g('hand_m', 20.0), g('aadt'), r.get('cx'), r.get('cy')))
    n = len(rows); k = max(1, int(round(a.share * n)))
    rows.sort(key=lambda t: (-t[0], t[1]))
    sha = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    ties = sum(1 for t in rows if t[0] == rows[k - 1][0])
    with open(os.path.join(ROOT, a.out), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['rank', 'segment', 'road', 'town', 'road_class', 'static_score', 'sfha_pct', 'hand_m', 'aadt', 'cx', 'cy',
                                       'segments_total', 'budget', 'hstar_m', 'features', 'commit'])
        for i, t in enumerate(rows[:k], 1):
            w.writerow([i, t[1], t[2], t[3], t[4], round(t[0], 4), t[5], t[6], t[7], t[8], t[9], n, k, H, a.features, sha])
    print(f'{n} segments, top {k}; {sum(1 for t in rows if t[0] > 0)} score above 0; {ties} segments share the cut score {rows[k - 1][0]:.4f}')


if __name__ == '__main__':
    main()
