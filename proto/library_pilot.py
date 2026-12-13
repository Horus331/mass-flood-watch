"""Rain-pattern library, pilot 1 (no new runs): can a closure map be read off nearby precomputed runs instead of a new physics run?

Uses the what-if runs already on the site (docs/site/data/whatif/: the 11 Sept 2023 Leominster/Fitchburg storm, a dev storm, rain x0.5,
x0.75, x1, x1.25, four grounds, culverts open or blocked; every one a full LISFLOOD-FP run). For each segment the peak water depth (cm)
at rain x1 is predicted by straight-line interpolation between the x0.75 and x1.25 runs and compared with the real x1 run. A segment is
'closed' at a peak of 30 cm (the closure depth of the probability rule). Design and reading: docs/proto/forecast/LIBRARY.md.

    python proto/library_pilot.py [--out docs/proto/forecast/library_pilot1.json]
"""
import argparse, json, os
import numpy as np

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
WI = os.path.join(ROOT, 'docs', 'site', 'data', 'whatif')
CLOSE_CM = 30


def peaks(sc):
    d = json.load(open(os.path.join(WI, sc, 'd.json')))
    return {k: max(v) for k, v in d['seg'].items()}


def compare(true, pred, ids):
    t = np.array([true.get(i, 0) for i in ids], float); p = np.array([pred(i) for i in ids], float)
    tc, pc = t >= CLOSE_CM, p >= CLOSE_CM; e = np.abs(p - t)[tc | pc]
    return dict(closed=int(tc.sum()), hit=int((tc & pc).sum()), miss=int((tc & ~pc).sum()), extra=int((~tc & pc).sum()),
                share_found=round(float((tc & pc).sum() / max(1, tc.sum())), 3),
                err_cm_median=round(float(np.median(e)), 1) if len(e) else 0.0, err_cm_p90=round(float(np.percentile(e, 90)), 1) if len(e) else 0.0)


def run():
    out = []
    for g in ('dry', 'normal', 'wet', 'frozen'):
        for c in ('open', 'blocked'):
            P = {r: peaks(f'r{r:03d}_{g}_{c}') for r in (50, 75, 100, 125)}
            ids = sorted(set().union(*P.values()))
            interp = compare(P[100], lambda i: (P[75].get(i, 0) + P[125].get(i, 0)) / 2, ids)            # step of 25 % either side
            extrap = compare(P[100], lambda i: 2 * P[75].get(i, 0) - P[50].get(i, 0), ids)              # from below only (x0.5, x0.75)
            near = compare(P[100], lambda i: P[75].get(i, 0), ids)                                       # nearest smaller run, no blend
            out.append(dict(ground=g, culverts=c, segments_wet=len(ids), interpolate_075_125=interp, extrapolate_050_075=extrap, nearest_075=near))
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--out', default=os.path.join(ROOT, 'docs', 'proto', 'forecast', 'library_pilot1.json')); a = ap.parse_args()
    R = run()
    json.dump(dict(storm='sep2023 (dev storm), what-if box 168000,908000,188000,928000', closure_cm=CLOSE_CM, rows=R), open(a.out, 'w'), indent=1)
    for r in R:
        i, x, n = r['interpolate_075_125'], r['extrapolate_050_075'], r['nearest_075']
        print(f"{r['ground']:6} {r['culverts']:7} closed {i['closed']:3} | interp found {i['hit']:3} extra {i['extra']:3} err p90 {i['err_cm_p90']:5.1f} cm"
              f" | extrap found {x['hit']:3} extra {x['extra']:3} | x0.75 alone found {n['hit']:3}")
