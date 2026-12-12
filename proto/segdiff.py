"""Where two post-step outputs of the same flood run differ (reporting only; nothing live).

Written 12 Dec 2026 for the ~1 % Sept 2023 access gap: proto/cascade.py run today on the published run folder
(docs/proto/turing/d3_sep2023_t2) gives the published 80,901 residents losing timely access, while the same code on the
segsplit2 re-run of the post step (finegrid STEP=segsplit2) gives 80,024. So the cascade code is not the cause; the
re-run's segment depth series is. This lists what differs between the two folders.

    python proto/segdiff.py --a <published folder> --b <re-run folder> --out <json>
"""
import argparse, json, os
import numpy as np


def load(d):
    G = json.load(open(os.path.join(d, 'segments.geojson')))['features']
    S = {int(f['properties']['segment']): f['properties'] for f in G}
    summ = json.load(open(os.path.join(d, 'summary.json')))
    pts = os.path.join(d, 'points.json')
    return S, summ, (json.load(open(pts)) if os.path.exists(pts) else None)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--a', required=True); ap.add_argument('--b', required=True); ap.add_argument('--out', required=True)
    a = ap.parse_args()
    SA, sa, pa = load(a.a); SB, sb, pb = load(a.b)
    only_a, only_b = sorted(set(SA) - set(SB)), sorted(set(SB) - set(SA)); both = sorted(set(SA) & set(SB))
    res = dict(made_by='proto/segdiff.py', a=a.a, b=a.b, segments_a=len(SA), segments_b=len(SB),
               only_in_a=len(only_a), only_in_b=len(only_b), only_in_a_ids=only_a[:200], only_in_b_ids=only_b[:200])
    # summary scalars that differ
    res['summary_diff'] = {k: [sa.get(k), sb.get(k)] for k in sorted(set(sa) | set(sb))
                           if not isinstance(sa.get(k), (list, dict)) and not isinstance(sb.get(k), (list, dict)) and sa.get(k) != sb.get(k)}
    res['summary_list_keys_differ'] = sorted(k for k in set(sa) & set(sb) if isinstance(sa[k], (list, dict)) and sa[k] != sb[k])
    res['points_equal'] = (pa == pb) if pa is not None and pb is not None else None
    # depth series per segment (cm per frame)
    n_d, frames, rows, prop_diff = 0, {}, [], {}
    for s in both:
        x, y = SA[s], SB[s]
        for k in set(x) | set(y):
            if k in ('d', 'geometry'): continue
            if x.get(k) != y.get(k): prop_diff[k] = prop_diff.get(k, 0) + 1
        da, db = np.asarray(x.get('d') or [], float), np.asarray(y.get('d') or [], float)
        if da.shape != db.shape: rows.append(dict(segment=s, note=f'length {da.shape} vs {db.shape}')); n_d += 1; continue
        dd = db - da
        if np.any(dd != 0):
            n_d += 1; ix = np.nonzero(dd)[0]
            for k in ix: frames[int(k)] = frames.get(int(k), 0) + 1
            rows.append(dict(segment=s, road=x.get('road'), town=x.get('town'), frames=len(ix), first=int(ix[0]), max_abs_cm=float(np.abs(dd).max()),
                             mean_cm=float(dd[ix].mean()), cross_5cm=int(np.sum((da >= 5) != (db >= 5))), cross_30cm=int(np.sum((da >= 30) != (db >= 30)))))
    rows.sort(key=lambda r: -r.get('cross_5cm', 0) * 1000 - r.get('max_abs_cm', 0))
    res.update(segments_with_depth_diff=n_d, frames_with_diff=dict(sorted(frames.items())), properties_differ=prop_diff,
               crossings_5cm=int(sum(r.get('cross_5cm', 0) for r in rows)), crossings_30cm=int(sum(r.get('cross_30cm', 0) for r in rows)), top=rows[:60])
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    json.dump(res, open(a.out, 'w'), indent=1, default=str)
    print(f"segdiff: {n_d} of {len(both)} segments differ; only in a {len(only_a)}, only in b {len(only_b)}; "
          f"5 cm crossings {res['crossings_5cm']}, 30 cm {res['crossings_30cm']}; summary keys differ: {list(res['summary_diff'])[:12]}")


if __name__ == '__main__':
    main()
