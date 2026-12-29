"""The corner along the Merrimack (experiments/site_corner.json) made small for the repo: water further than 1.5 km from the District is set to nothing.  python -m flood.site.corner_trim <hours file> ..."""
import sys
from pathlib import Path
import numpy as np, shapely
from . import base

if __name__ == '__main__':
    U = base.outline().buffer(1500); shapely.prepare(U)
    for f in sys.argv[1:]:
        z = dict(np.load(f)); d = z['depth']; X, Y = np.meshgrid(z['box'][0] + 20 * np.arange(d.shape[2]) + 10, z['box'][1] + 20 * np.arange(d.shape[1]) + 10); on = shapely.contains_xy(U, X, Y)
        for k in ('depth', 'east', 'north'): z[k] = np.where(on, z[k], 0).astype(z[k].dtype)
        out = Path(__file__).parent / 'corner' / Path(f).name; out.parent.mkdir(exist_ok=True); np.savez_compressed(out, **z); print(out.name, out.stat().st_size, round(float(on.mean()), 2))
