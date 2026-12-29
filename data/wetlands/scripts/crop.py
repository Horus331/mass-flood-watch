import rasterio,numpy as np
from rasterio.vrt import WarpedVRT
from rasterio.enums import Resampling
from rasterio.transform import from_origin
def crop(f,x0,y0,x1,y1,res):
    w,h=int((x1-x0)/res),int((y1-y0)/res)
    with rasterio.open(f) as r, WarpedVRT(r,crs='EPSG:26986',transform=from_origin(x0,y1,res,res),width=w,height=h,resampling=Resampling.cubic,nodata=None) as v: return np.moveaxis(v.read([1,2,3]),0,2)
