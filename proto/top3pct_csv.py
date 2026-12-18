"""Write the PREREG item 6 list (docs/proto/prospective/dec2026/PREREG.md) as CSV from the Turing readout:
    python proto/top3pct_csv.py docs/proto/turing/top3pct2_2026121306/top3pct.json docs/proto/archive/20261214_arc20261214/forecast/top3pct.csv
Place per segment = midpoint of its longest part in docs/site/data/forecast_d3/network.json (rows keyed by segment id). Nothing is re-ranked."""
import sys, json, csv, collections, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))


def parts():
    n = json.load(open(os.path.join(ROOT, 'docs', 'site', 'data', 'forecast_d3', 'network.json'))); P = collections.defaultdict(list)
    for sid, g in zip(n['id'], n['g']):
        xs, ys = [g[0]], [g[1]]
        for i in range(2, len(g), 2): xs.append(xs[-1] + g[i]); ys.append(ys[-1] + g[i + 1])
        P[sid].append((xs, ys))
    return P


def main(src, dst):
    d = json.load(open(src)); P = parts(); os.makedirs(os.path.dirname(dst), exist_ok=True)
    cols = ['rank', 'segment', 'road', 'town', 'score_cm', 'p_close', 'lon', 'lat', 'run', 'commit', 'onset_frame', 'segments_total', 'budget', 'listed_share']
    with open(dst, 'w', newline='') as f:
        w = csv.writer(f); w.writerow(cols)
        for k, r in enumerate(d['top'], 1):
            xs, ys = max(P[r['segment']], key=lambda p: len(p[0])) if P.get(r['segment']) else ([None], [None])
            m = len(xs) // 2
            w.writerow([k, r['segment'], r['road'], r['town'], r['score_cm'], r['p_close'], None if xs[m] is None else round(xs[m] / 1e5, 5),
                        None if ys[m] is None else round(ys[m] / 1e5, 5), d['run'], d['commit'], d['onset_frame'], d['segments_total'], d['budget'],
                        round(d['listed_share'], 5)])
    print(len(d['top']), 'rows ->', dst)


if __name__ == '__main__':
    main(*sys.argv[1:3])
