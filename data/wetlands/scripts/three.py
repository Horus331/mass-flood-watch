# old sheets beside today's map at one place: python3 three.py out X Y half title  (EPSG:26986)
import sys,glob,json;sys.path.insert(0,'/root/w/s')
import numpy as np,cv2,lab,pandas as pd,geopandas as gpd
from pyproj import Transformer;from crop import crop;from shapely.geometry import Point
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt;from matplotlib.collections import LineCollection
XY=Transformer.from_crs(4326,26986,always_xy=True).transform;SH=json.load(open('/root/w/out/shift.json'));g=pd.read_pickle('/root/w/out/sheets.pkl').to_crs(26986)
F=np.load('/root/w/out/former8.npz');N=np.load('/root/w/out/now8.npz');G=json.load(open('/root/mfw/docs/graph_segments.json'));LN=[]
for s in G['geo']:
    for p in (s if isinstance(s[0],list) else [s]): a=np.array(p,float).reshape(-1,2).cumsum(0)/1e5;LN.append(a)
def sheet(k,x,y):
    for f in sorted(glob.glob(f'/root/w/warp/{k}_*')):
        n=f.split('/')[-1][:-4];r=g[g.scan_id==int(n.split('_')[-2])]
        if len(r) and r.geometry.iloc[0].contains(Point(x,y)): return n
def panel(axs,x,y,h,title):
    for ax,k in zip(axs,'ab'):
        n=sheet(k,x,y);s=SH[n];dx,dy=s['dx'],s['dy']
        if 'R' in s:
            from regist_near import near;z=np.load(f'/root/w/warp/{n}.npz');dx,dy=near(np.array(s['R']),(int(z['y1'])-y)/8,(x-int(z['x0']))/8)
        ax.imshow(crop(f'/root/dl/old/{n}.tif',x-h-dx,y-h-dy,x+h-dx,y+h-dy,h/400),extent=(x-h,x+h,y-h,y+h));yr=g[g.scan_id==int(n.split('_')[-2])].iloc[0];ax.set_title(('Surveyed %d'%yr.survey_year if k=='a' else 'Sheet of %d'%yr.date_on_map)+f' ({title})',fontsize=10)
    ax=axs[2];i0,i1=int((lab.Y1-y-h)//8),int((lab.Y1-y+h)//8);j0,j1=int((x-h-lab.X0)//8),int((x+h-lab.X0)//8);q=np.s_[i0:i1,j0:j1];e=(lab.X0+j0*8,lab.X0+j1*8,lab.Y1-i1*8,lab.Y1-i0*8);im=np.full((i1-i0,j1-j0,3),250,'u1');im[(N['dep'][q]|N['nwi'][q])>0]=(168,208,190);im[(N['depwater'][q]|N['nwiwater'][q])>0]=(140,185,225);C=F['C'][q];im[C==1]=(250,222,180);im[C==2]=(245,160,70);im[C==3]=(200,60,20);ax.imshow(im,extent=e,interpolation='nearest')
    t=Transformer.from_crs(26986,4326,always_xy=True).transform;lo,la=t([x-h-300,x+h+300],[y-h-300,y+h+300]);S=[np.stack(XY(a[:,0],a[:,1]),1) for a in LN if a[:,0].max()>lo[0] and a[:,0].min()<lo[1] and a[:,1].max()>la[0] and a[:,1].min()<la[1]];ax.add_collection(LineCollection(S,colors='#333',linewidths=.8));ax.set_title(f'Today ({title})',fontsize=10)
    for ax in axs: ax.set_xlim(x-h,x+h);ax.set_ylim(y-h,y+h);ax.set_xticks([]);ax.set_yticks([])
if __name__=='__main__':
    P=[a.split(',') for a in sys.argv[2:]];f,A=plt.subplots(len(P),3,figsize=(12,4.15*len(P)),squeeze=False)
    for r,(x,y,h,t) in zip(A,P): panel(r,float(x),float(y),float(h),t)
    plt.tight_layout();plt.savefig(sys.argv[1],dpi=110)
