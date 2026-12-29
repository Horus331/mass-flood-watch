"""Where a road runs over a long bridge that the lidar ground leaves out: how much higher the road is there than the model read it (terrain.long_bridge). For the website, so that a river under a highway does not close it.
python -m flood.prep.decks -> flood/data/decks.npz: road, xy (map metres), lift_cm; only points lifted by 20 cm or more. Needs the lidar tiles."""
import sys
from collections import defaultdict
import numpy as np
from flood import core, places
from flood.pieces import terrain as T


def main():
    R, P = places.road_points(range(len(places._roads()))); tiles = defaultdict(list); e = np.full(len(R), 9999.); I, J = (P[:, 0] // T.SIDE).astype(int), (P[:, 1] // T.SIDE).astype(int); o = np.lexsort((J, I)); cut = np.flatnonzero(np.r_[True, (np.diff(I[o]) != 0) | (np.diff(J[o]) != 0), True]); here, more, _ = T._lists()
    for a, b in zip(cut, cut[1:]):
        k = o[a:b]; i, j = I[k[0]], J[k[0]]
        try: c = T.tile(i, j, whole=True) if (T.TILES / f'whole_{i}_{j}.npz').exists() or any((t := q.get((i, j))) and (T.TILES / f'{t[0]}.npz').exists() for q in (here, more)) else None
        except Exception: c = None
        if c is None or c.shape != (T.SIDE, T.SIDE): continue
        z = np.where(c == -32768, np.nan, c / 50.).reshape(T.SIDE // 2, 2, -1, 2); z = np.nanmean(z, (1, 3))[::-1]; v = z[((P[k, 1] - j * T.SIDE) // 2).astype(int), ((P[k, 0] - i * T.SIDE) // 2).astype(int)]; e[k] = np.where(np.isfinite(v), v, 9999.)
    lift = np.zeros(len(R)); s = np.flatnonzero(np.r_[True, np.diff(R) != 0, True])
    for a, b in zip(s, s[1:]): d = T.deck(e[a:b]); lift[a:b] = T.long_bridge(d) - d
    m = lift >= .2; np.savez_compressed(core.HERE / 'data/decks.npz', road=R[m].astype('i4'), xy=P[m], lift_cm=np.round(lift[m] * 100).astype('u2')); print(m.sum(), 'points on', len(set(R[m].tolist())), 'roads; heights missing on', round(100 * float((e > 9000).mean()), 1), '% of the points')


if __name__ == '__main__': main()
