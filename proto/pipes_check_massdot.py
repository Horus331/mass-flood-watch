#!/usr/bin/env python3
"""Independent check of the catch basins read from town PDF maps: how far MassDOT's own surveyed inlets are from the nearest basin on the town map
(only inlets that have one within 15 m), against the same count after sliding the town map 60 m (chance level). Writes docs/proto/drains/PIPE_CHECK_MASSDOT.json"""
import json, os, numpy as np
from pyproj import Transformer
from scipy.spatial import cKDTree
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = Transformer.from_crs(4326, 26986, always_xy=True)
pts = lambda p: np.c_[T.transform(*np.array([g['geometry']['coordinates'][:2] for g in json.load(open(p))['features'] if g['geometry']]).T)]
V = pts(os.path.join(R, 'data/drainage/massdot_roads/2_inlet.geojson')); out = {}
for t in sorted(os.listdir(os.path.join(R, 'data/drainage'))):
    f = os.path.join(R, 'data/drainage', t, 'pdf_catch_basin.geojson')
    if not os.path.exists(f): continue
    B = pts(f); tree = cKDTree(B); W = V[tree.query(V)[0] < 60]
    if len(W) < 20: out[t] = {'massdot_inlets_nearby': len(W)}; continue
    d = tree.query(W)[0]; c = np.mean([(tree.query(W + s)[0] < 5).mean() for s in ([60, 0], [-60, 0], [0, 60], [0, -60])]); m = d[d < 15]
    out[t] = {'massdot_inlets_nearby': len(W), 'within_5_m': round(float((d < 5).mean()), 2), 'within_5_m_by_chance': round(float(c), 2), 'median_distance_when_matched_m': round(float(np.median(m)), 1) if len(m) else None}; print(t, out[t])
json.dump(out, open(os.path.join(R, 'docs/proto/drains/PIPE_CHECK_MASSDOT.json'), 'w'), indent=1)
