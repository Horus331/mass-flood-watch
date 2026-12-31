"""The biggest closures of a storm on the page, to be looked at by hand (rules/closed.md, mark 3).
python -m flood.site.biggest <storm> [how many] [look]: a table; with `look`, lines for look.txt, one near picture each at the worst hour"""
import sys
import numpy as np
from flood import core
from flood.site import pack


def table(storm, n=20, top=150):
    b = pack.read(core.HERE / f'site/page/data/s_{storm}/storm.bin'); a = b['about']; P = b['piece'].astype(int); P = P[P[:, 4] == 2]; own = b['span_road'].astype(int)[P[:, 0]]; rows = []
    for r in np.unique(own):
        if not 0 < b['rank'][r] <= top: continue
        q = P[own == r]; h = np.unique(q[:, 1]); m = np.array([2 * (q[q[:, 1] == k][:, 3] - q[q[:, 1] == k][:, 2] + 1).sum() for k in h]); k = int(m.argmax()); rows.append(dict(road=a['names'][b['name'][r]] or 'Unnamed road', town=a['towns'][b['town'][r]], rank=int(b['rank'][r]), metres=int(m[k]), cm=int(q[:, 5].max()), worst=int(h[k]), first=int(h[0]), last=int(h[-1]), x=int(b['spot'][r][0]), y=int(b['spot'][r][1])))
    return sorted(rows, key=lambda r: -r['metres'])[:n], a


if __name__ == '__main__':
    storm = sys.argv[1]; T, a = table(storm, int(sys.argv[2]) if len(sys.argv) > 2 else 20)
    for k, r in enumerate(T):
        if 'look' in sys.argv: print(f'big_{k + 1:02d} | 900x700x1 | {storm}-{r["x"]}-{r["y"]}-700-{r["worst"] * 60} |')
        else: print(k + 1, r)
