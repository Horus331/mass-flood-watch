import pyogrio,numpy as np
from rasterio.features import rasterize
from rasterio.transform import from_origin
z=np.load('./data/imp/ccap2016_d3_20m.npz',allow_pickle=True); b=z['box']; ny,nx=z['imp'].shape; tr=from_origin(b[0],b[3],20,20)
d=pyogrio.read_dataframe('soils/SOILS_MUPOLYGON_TOP20.shp',columns=['HYDROLGRP','AWS100','KSAT','DEP2WATTBL','MUNAME'],bbox=tuple(b)); print(len(d),d.HYDROLGRP.value_counts(dropna=False).to_dict())
import pandas as pd
def r(v,fill): return rasterize(((g,float(x)) for g,x in zip(d.geometry,v) if g is not None),(ny,nx),fill=fill,transform=tr,dtype='float32')
G={'A':1,'B':2,'C':3,'D':4,'A/D':5,'B/D':6,'C/D':7}
o=dict(group=r(d.HYDROLGRP.map(G).fillna(0),-1).astype('i1'),aws=r(pd.to_numeric(d.AWS100,errors='coerce').fillna(0),-1),ksat=r(pd.to_numeric(d.KSAT,errors='coerce').fillna(0),-1),water=r(d.MUNAME.str.contains('Water').fillna(False).astype(float),0).astype('i1'),imp=z['imp'],box=b)
np.savez_compressed('soil20.npz',**o); print({k:(float((v>0).mean()),float(v.mean())) for k,v in o.items()})
