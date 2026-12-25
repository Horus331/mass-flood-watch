"""How much rain each mapped street pipe can carry (rules: PRE_DRAINS.md)."""
import json,glob,re,sys,os,numpy as np,collections
from pyproj import Transformer
from shapely.geometry import shape,LineString,Point
from shapely import STRtree
from scipy.spatial import cKDTree
from scipy.ndimage import uniform_filter
D='work/drains/data/drainage/'; T1='work/dips/t1/'; to=Transformer.from_crs(4326,26986,always_xy=True)
SRC={'ashland':('7_drainline','PipeSize',None,None),'fitchburg':('120_*','diameterh','upelev','downelev'),'gardner':('0_drain_line','Diameter',None,None),'leominster':('37_*','PipeSize','UpstreamIn','Downstream'),
 'littleton':('6_*','Diameter',None,None),'marlborough':('8_*','Diameter','UpstreamIn','Downstream'),'medfield':('4_*','dia_in',None,None),'mendon':('4_drain_line','PipeSize',None,None),'millbury':('46_*','PIPESIZE_V','UPINV_ELEV','DWNINV_ELEV'),
 'millis':('11_*','DIAMETER',None,None),'northborough':('4_*','PipeSize','UpstreamInvert','DnstreamInvert'),'pepperell':('6_*','Diameter',None,None),'southborough':('2_*','Size',None,None),'webster':('5_*','PipeSize','UpstreamInvert','DnstreamInvert'),
 'westford':('6_*','Diameter',None,None),'worcester':('8_*','Size_W','US_Invert','DS_Invert'),'hudson':('5_*','SIZE_TYPE',None,None),'framingham':('1_*','DIAMETER','INV_UP','INV_DWN'),'sturbridge':('3_*','p_diameter',None,None),'grafton':('4_*','diameter',None,None),'maynard':('2_*','DIAMETER',None,None),'devens':('17_*','DIAMETER','UPELEV','DOWNELEV'),'uxbridge':('pdf_drain_pipe','diam_in',None,None),'state_roads':('5_*','PIPESIZE',None,None)}
z=np.load('data/imp/ccap2016_d3_20m.npz',allow_pickle=True); IMP=z['imp']/100.; BX=z['box']; NORTH=os.environ.get('NORTHUP','0')=='1'
if NORTH: IMP=IMP[::-1]
_g=np.load('work/ground/soil20.npz')['group'][::-1]>=0
_g&=uniform_filter(IMP.astype('f4'),51)>0
def inside(l):
    q=l.interpolate(.5,normalized=True); c,r=int((q.x-BX[0])//20),int((q.y-BX[1])//20); return 5<=c<_g.shape[1]-5 and 5<=r<_g.shape[0]-5 and bool(_g[r,c])
def ground(X,Y):
    """1 m lidar height at points (state plane)."""
    out=np.full(len(X),np.nan)
    for e in(6348,6347):
        t=Transformer.from_crs(26986,e,always_xy=True).transform; x,y=t(X,Y); i=np.floor(x/1500).astype(int); j=np.floor(y/1500).astype(int)
        for a,b in set(zip(i.tolist(),j.tolist())):
            f=IDX.get((e,a,b)); 
            if not f: continue
            cm=np.load(f)['cm']; k=(i==a)&(j==b)&np.isnan(out)
            if cm.ndim<2 or not k.any(): continue
            r=cm.shape[0]-1-np.clip((y[k]-b*1500).astype(int),0,cm.shape[0]-1); c=np.clip((x[k]-a*1500).astype(int),0,cm.shape[1]-1); v=cm[r,c]/50.; v[cm[r,c]==-32768]=np.nan; out[k]=v
    return out
IDX={}
def index():
    p=T1+'../idx.json'
    if os.path.exists(p): IDX.update({tuple(k):f for k,f in json.load(open(p))}); return
    for f in glob.glob(T1+'*.npz'):
        z=np.load(f); b=z['b']; IDX[(int(z['e']),round(b[0]/1500),round(b[1]/1500))]=f
    json.dump([[list(k),f] for k,f in IDX.items()],open(p,'w'))
def num(v):
    m=re.search(r'\d+(\.\d+)?',str(v or '')); x=float(m.group()) if m else np.nan; return x if 3<=x<=144 else np.nan
def town(n):
    g,ds,ui,di=SRC[n]; f=sorted(glob.glob(D+f'{dict(state_roads="massdot_roads").get(n,n)}/{g}.geojson'))[0]; F=json.load(open(f))['features']; L=[];sz=[];iv=[];cm=[]
    for x in F:
        p=x['properties']; q=x['geometry']
        if not q or 'culvert' in str(p.get('TYPE') or p.get('Feat_type') or p.get('Type') or p.get('FeatType') or p.get('pipe_type') or '').lower() or str(p.get('Type')) in('Stream','Swale','ABAN') or p.get('LINETYPE') in('Swale/Ditch','Underdrain','Other') or p.get('CULVERT')=='Yes' or str(p.get('ServiceStatus') or p.get('STATUS') or '').upper().startswith(('RETIRED','PROPOSED INST','ABAN','REMOV')) or 'Open Conv' in str(p.get('FEATURE_NA')): continue
        for c in (q['coordinates'] if q['type']=='MultiLineString' else [q['coordinates']]):
            c=np.array([k[:2] for k in c],float)
            if len(c)<2: continue
            X,Y=to.transform(c[:,0],c[:,1]); l=LineString(np.c_[X,Y])
            if l.length<1 or not inside(l): continue
            L.append(l); sz.append(num(p.get(ds))); a,b=[(float(p.get(k)) if k and re.fullmatch(r'-?\d+(\.\d+)?',str(p.get(k) or '')) else np.nan) for k in(ui,di)]; iv.append((a,b)); cm.append(any(w in str(p.get('Material') or p.get('PipeMaterial') or p.get('MATERIAL') or p.get('material') or '').upper() for w in('CM','ACCM','CORR. MET')))
    n_=len(L); sz=np.array(sz); iv=np.array(iv,float); iv[(iv<10)|(iv>2200)]=np.nan; cm=np.array(cm); ln=np.array([l.length for l in L])
    A=np.array([l.coords[0] for l in L]);B=np.array([l.coords[-1] for l in L]); za=ground(A[:,0],A[:,1]);zb=ground(B[:,0],B[:,1])
    drop=np.where(np.isfinite(iv).all(1),(iv[:,0]-iv[:,1])*.3048,np.nan); bad=np.abs(drop)/ln>.3; drop[bad]=np.nan; how=np.where(np.isfinite(drop),'invert','ground'); g_=za-zb; drop=np.where(np.isfinite(drop),drop,np.where(np.isfinite(g_),g_,0))
    flip=drop<0; up=np.where(flip[:,None],B,A); dn=np.where(flip[:,None],A,B); S=np.clip(np.abs(drop)/ln,.004,.10); d=np.where(np.isfinite(sz),sz,12)*.0254; N=np.where(cm,.024,.013); Q=(1/N)*(np.pi*d**2/4)*(d/4)**(2/3)*np.sqrt(S)   # m3/s
    # meet within 2 m: next pipe = the biggest one starting where this one ends
    tr=cKDTree(up); nx=np.full(n_,-1)
    for i,c in enumerate(tr.query_ball_point(dn,2.)):
        c=[k for k in c if k!=i]
        if c: nx[i]=max(c,key=lambda k:Q[k])
    # paved land to nearest pipe within 60 m
    P=[];I=[]
    for i,l in enumerate(L):
        for t in np.arange(0,l.length+5,10): q=l.interpolate(min(t,l.length)); P.append((q.x,q.y)); I.append(i)
    P=np.array(P);I=np.array(I); c0,r0=((P.min(0)-80-BX[:2])/20).astype(int); c1,r1=((P.max(0)+80-BX[:2])/20).astype(int)+1; c0=max(c0,0);r0=max(r0,0); W=IMP[r0:r1,c0:c1]; rr,cc=np.nonzero(W>0); xy=np.c_[BX[0]+(cc+c0+.5)*20,BX[1]+(rr+r0+.5)*20]
    dd,k=cKDTree(P).query(xy,distance_upper_bound=60); ok=np.isfinite(dd); own=np.bincount(I[k[ok]],W[rr[ok],cc[ok]]*400,minlength=n_)
    # add up downstream, cutting loops
    tot=own.copy(); indeg=np.bincount(nx[nx>=0],minlength=n_); st=[i for i in range(n_) if indeg[i]==0]; order=[]
    while st:
        i=st.pop(); order.append(i); j=nx[i]
        if j>=0: tot[j]+=tot[i]; indeg[j]-=1; 
        if j>=0 and indeg[j]==0: st.append(j)
    loop=n_-len(order); cap=np.where(tot>50,Q/np.maximum(tot,50)*3.6e6,np.inf); way=cap.copy()
    for i in reversed(order):
        if nx[i]>=0: way[i]=min(way[i],way[nx[i]])
    raw=way.copy(); way=np.minimum(way,100); r=((np.array([l.interpolate(.5,normalized=True).coords[0] for l in L])-BX[:2])/20).astype(int)
    from scipy.ndimage import uniform_filter
    M=UNI[np.clip(r[:,1],0,UNI.shape[0]-1),np.clip(r[:,0],0,UNI.shape[1]-1)]
    return dict(L=L,cap=cap,raw=raw,way=way,len=ln,sized=np.isfinite(sz),how=how,pave=M,tot=tot,S=S,Q=Q,loop=loop,end=(nx<0))
from scipy.ndimage import uniform_filter
UNI=uniform_filter(IMP.astype('f4'),25)
if __name__=='__main__':
    import pickle; index(); R={}
    for n in SRC:
        if SRC[n][1]=='?': continue
        try: r=town(n)
        except Exception as e: print(n,repr(e)[:200]); continue
        R[n]=r; w=r['len']; print(f"{n:12s} pipes {len(w):6d} km {w.sum()/1e3:5.0f} sized {r['sized'].mean():.2f} inverts {(r['how']=='invert').mean():.2f} ends {r['end'].mean():.2f} loops {r['loop']} paved ha/pipe-chain max {r['tot'].max()/1e4:.0f} | own capacity middle {np.median(r['cap'][np.isfinite(r['cap'])]):.0f} | on the way {np.median(r['way']):.0f} mm/h, quarter {np.percentile(r['way'],25):.0f}, slope {np.median(r['S']):.3f}, paved {np.median(r['pave']):.2f}",flush=True)
    pickle.dump(R,open('work/drains/cap.pkl','wb'))
