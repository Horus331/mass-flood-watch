"""Narrow ways out kept open on coarser squares (rules/everywhere.md, ponds that only 3 m makes). The mean of the ground over 3 m shuts a cut, a dug brook bed or a gap between two roofs that is one square of 2 m wide, and water stands behind it."""
import heapq
import numpy as np
from numba import njit
from scipy.ndimage import label, minimum_position


@njit(cache=True)
def spill(Z):
    """Level to which water fills every square before it runs off over the edge (or into a square without ground beside the land), and the next square on its way out. Z: nan is a wall."""
    h, w = Z.shape; S = Z.copy(); out = np.full((h, w), -1, np.int32); seen = np.zeros((h, w), np.bool_); Q = [(np.float32(0), 0, 0)]; Q.pop()
    for i in range(h):
        for j in range(w):
            if np.isnan(Z[i, j]): seen[i, j] = True
            elif i == 0 or j == 0 or i == h - 1 or j == w - 1: heapq.heappush(Q, (Z[i, j], i, j)); seen[i, j] = True
    while Q:
        l, i, j = heapq.heappop(Q)
        for di, dj in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            a, c = i + di, j + dj
            if 0 <= a < h and 0 <= c < w and not seen[a, c]: seen[a, c] = True; S[a, c] = max(l, Z[a, c]); out[a, c] = i * w + j; heapq.heappush(Q, (S[a, c], a, c))
    return S, out


def keep(fine, coarse, res, least=.1, rounds=6):
    """fine: ground on 2 m squares, coarse: on `res` metres, both with nan under walls. -> the coarse ground with every way out as low as the fine ground has it, True where a square was lowered or opened. A square is lowered to the level at which water leaves through it on the fine ground and never deeper."""
    G = coarse.copy(); S2, out = spill(fine.astype('f4')); h, w = fine.shape; H, W = G.shape; cut = np.zeros(G.shape, bool)
    r, q = (np.minimum(((np.arange(n) + .5) * 2 / res).astype(int), m - 1) for n, m in ((h, H), (w, W))); fy, fx = (np.minimum(((np.arange(n) + .5) * res / 2).astype(int), m - 1) for n, m in ((H, h), (W, w)))
    for _ in range(rounds):
        S3, _o = spill(G.astype('f4')); d = np.nan_to_num(S3 - S2[fy[:, None], fx[None]]); L, n = label((d > least) & (np.nan_to_num(S3 - G) > least))      # water stands here at `res` metres and would not at 2
        if not n: break
        moved = 0
        for i, j in minimum_position(np.nan_to_num(G, nan=9e9), L, np.arange(1, n + 1)):
            k = fy[i] * w + fx[j]
            while k >= 0:
                a, b = divmod(int(k), w); y, x = r[a], q[b]; s = S2[a, b]
                if s < G[y, x] - .001 or np.isnan(G[y, x]): G[y, x] = s; cut[y, x] = True; moved += 1
                k = out[a, b]
        if not moved: break
    return G, cut
