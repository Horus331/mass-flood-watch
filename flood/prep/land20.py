"""Paved share and soil group of every 20 m square of the district. -> flood/data/land20.npz. python -m flood.prep.land20 soil20.npz (made by ground_raster.py)"""
import sys, numpy as np
z = np.load(sys.argv[1]); np.savez_compressed('flood/data/land20.npz', paved=np.clip(np.nan_to_num(z['imp']), 0, 100).round().astype('u1')[::-1], group=np.clip(z['group'], 0, 7).astype('u1')[::-1], box=z['box'])   # rows from the south up
