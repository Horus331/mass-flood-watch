"""Split-at-flooded-stretch network for the access steps (Mo's yes, 3 Dec 2026, TAB_BOARD Round 3 R1; definition docs/proto/network/SEGSPLIT_PREREG.md
+ amendment 1). Shared by proto/rdi.py and proto/rdi_time.py; proto/cascade.py carries the same steps inline.

    ctx = setup(S, P, D, inbox, hmax)          # once per run: flooded stretch of every segment closed at any frame
    SN, GS, multS, bn, onst = frame(net, ctx, closed, mult, bpt)   # per frame: split network, its graph, node and on-stretch flag per block
A block whose road point lies on a dry end piece keeps the network through that piece; a block on the flooded stretch has no access.
"""
import numpy as np

import cascade as CA
import resilience as RS
import segsplit as SS


def setup(S, P, D, inbox, hmax):
    closed_any = np.zeros(S['n'], bool)
    for k in range(len(D)):
        m, _ = RS.speed_mult(D[k].astype(float), RS.CLOSE_CM); closed_any |= inbox & ~np.isfinite(m)
    hpt = np.asarray(hmax, float)[np.asarray(P['r']), np.asarray(P['c'])]
    pieces, attach, side_pt = CA.split_setup(S, P, closed_any, hpt)
    return dict(pieces=pieces, attach=attach, side_pt=side_pt, pt_seg=np.asarray(P['seg']).astype(int))


def frame(net, ctx, closed, mult, bpt):
    n = net.n; cl = np.nonzero(closed)[0]; pt_seg = ctx['pt_seg']; side_pt = ctx['side_pt']
    SN, piece = SS.build_split(net, cl, {s: ctx['pieces'][s] for s in cl}, {s: ctx['attach'][s] for s in cl})
    multS = np.r_[mult, np.ones(SN.n - n)]; GS = SN.graph(multS)
    node = pt_seg.copy(); removed = closed[pt_seg].copy()
    for (s, tag), kk in piece.items():
        m = (pt_seg == s) & (side_pt == (1 if tag == 'A' else 2)); node[m] = kk; removed[m] = False
    return SN, GS, multS, node[bpt], removed[bpt]


def block_points(P, box):
    """Road-point index of each block, in resilience.assign_blocks order (same mask, same nearest-point query)."""
    import census_blocks as CB
    from pyproj import Transformer
    from scipy.spatial import cKDTree
    B = CB.load(RS.BLOCKS); x, y = Transformer.from_crs(4326, 26986, always_xy=True).transform(B['lon'], B['lat'])
    k = (x >= box[0]) & (x < box[2]) & (y >= box[1]) & (y < box[3])
    _, j = cKDTree(np.column_stack([P['x'], P['y']])).query(np.column_stack([x[k], y[k]]))
    return np.asarray(j, np.int64)
