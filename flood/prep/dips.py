"""Street dips for every road in District 3, from the half-metre lidar averaged to 2 m. One block of 4 x 4 tiles at a time, with a 400 m margin."""
import json,glob,os,sys,heapq,numpy as np,numba as nb,collections
from pyproj import Transformer
from shapely.geometry import LineString
W='work/dips/'; R='docs/'; S=1500; K=4; M=400; RES=2.
_z=np.load('work/ground/soil20.npz'); BOX=_z['box']; SO=dict(imp=_z['imp'][::-1]/100.,aws=np.maximum(_z['aws'][::-1],0)*10.,slow=np.isin(_z['group'][::-1],(3,4,5,6,7)).astype(float))
@nb.njit(cache=True)
def flood(Z,land):
    """priority flood from the edges: fill level, and for every cell the neighbour its water goes to"""
    ny,nx=Z.shape; n=ny*nx; L=np.full(n,np.inf,np.float32); to=np.full(n,-1,np.int32); order=np.empty(n,np.int32); k=0; h=[(np.float32(0),np.int32(0))]; h.pop(); z=Z.ravel(); g=land.ravel()
    for i in range(n):
        r=i//nx;c=i%nx; e=r==0 or c==0 or r==ny-1 or c==nx-1
        if g[i] and not e:
            e=not(g[i-1] and g[i+1] and g[i-nx] and g[i+nx])
        if g[i] and e: L[i]=z[i]; heapq.heappush(h,(z[i],np.int32(i)))
    while len(h):
        l,i=heapq.heappop(h); order[k]=i;k+=1; r=i//nx;c=i%nx
        for dr in(-1,0,1):
            for dc in(-1,0,1):
                a=r+dr;b=c+dc
                if (dr==0 and dc==0) or a<0 or b<0 or a>=ny or b>=nx: continue
                j=a*nx+b
                if g[j] and L[j]==np.inf: L[j]=max(l,z[j]); to[j]=i; heapq.heappush(h,(L[j],np.int32(j)))
    return L,to,order[:k]
@nb.njit(cache=True)
def label(z,L,to,order,nx,ny,tol):
    """dip number of each cell (connected cells filled more than tol, same spill level), then which dip each cell drains into first"""
    n=len(z); D=np.zeros(n,np.int32); q=0; st=np.empty(n,np.int32)
    for i in range(n):
        if D[i]==0 and L[i]<1e9 and L[i]-z[i]>tol:
            q+=1; D[i]=q; s=0; st[0]=i; s=1
            while s:
                s-=1; a=st[s]; r=a//nx;c=a%nx
                for dr in(-1,0,1):
                    for dc in(-1,0,1):
                        u=r+dr;v=c+dc
                        if u<0 or v<0 or u>=ny or v>=nx: continue
                        j=u*nx+v
                        if D[j]==0 and L[j]<1e9 and L[j]-z[j]>tol and abs(L[j]-L[i])<.011: D[j]=q; st[s]=j; s+=1
    E=np.zeros(n,np.int32); area=np.zeros(q+1,np.int64)
    for k in order:
        E[k]=D[k] if D[k]>0 else (E[to[k]] if to[k]>=0 else 0); area[E[k]]+=1
    return D,E,area
def lines():
    g=json.load(open(R+'graph_segments.json')); out=[]
    for s in g['geo']:
        P=[]
        for p in (s if isinstance(s[0],list) else [s]): a=np.array(p); P.append(np.c_[np.cumsum(a[0::2])/1e5,np.cumsum(a[1::2])/1e5])
        out.append(P)
    return out
def openings(Z,x0,y0,N,tr,XC,G,cen):
    """Cut the ground at every mapped crossing, from the lowest point on one side of the road to the lowest on the other."""
    x,y=tr(XC[:,0],XC[:,1]); c=((x-x0)/RES); r=((y-y0)/RES); n=0; w=15; Z0=Z.copy()
    for cc,rr,u in zip(c,r,XC):
        i,j=int(rr),int(cc)
        if not(w+2<i<N-w-2 and w+2<j<N-w-2): continue
        W=Z0[i-w:i+w+1,j-w:j+w+1]; a,b=np.mgrid[-w:w+1,-w:w+1]; ok=(a*a+b*b<=w*w)&(W<9000)
        # road direction: nearest road line's direction at the crossing
        q=np.hypot((cen[:,0]-u[0])*.74,cen[:,1]-u[1]); best=(9,None)
        for s in np.nonzero(q<.02)[0]:
            for P in G[s]:
                d=np.diff(P,axis=0)*[.74,1]; f=(u[:2]-P[:-1])*[.74,1]; l2=(d**2).sum(1)
                if not len(l2): continue
                t=np.clip((f*d).sum(1)/np.maximum(l2,1e-18),0,1); h=np.hypot(*(f-d*t[:,None]).T); k=h.argmin()
                if h[k]<best[0] and l2[k]>0: best=(h[k],d[k]/np.sqrt(l2[k]))
        if best[1] is None or best[0]>.0004: continue
        dx,dy=best[1]; side=b*dy-a*dx   # metres/2 away from the road, signed
        A=ok&(side>2);B=ok&(side<-2)
        if not A.any() or not B.any(): continue
        p=np.unravel_index(np.where(A,W,9e9).argmin(),W.shape); s_=np.unravel_index(np.where(B,W,9e9).argmin(),W.shape); m=int(max(abs(p[0]-s_[0]),abs(p[1]-s_[1]))*2)+1; za,zb=W[p],W[s_]
        for t in np.linspace(0,1,m):
            g,h=i-w+int(round(p[0]+(s_[0]-p[0])*t)),j-w+int(round(p[1]+(s_[1]-p[1])*t)); v=za+(zb-za)*t; Z[g:g+2,h:h+2]=np.minimum(Z[g:g+2,h:h+2],v)
        n+=1
    return n
def main(part,parts):
    XC=np.array([[r[0],r[1]] for r in json.load(open(R+'network/crossings_all_v2.json'))['rows'] if -72.4<r[0]<-71.1 and 41.9<r[1]<42.8])
    T={}
    for f in glob.glob(W+'t1/*.npz'):
        n=os.path.basename(f)[:-4]; z=np.load(f); b=z['b']; T[(int(z['e']),round(b[0]/S),round(b[1]/S))]=f
    blocks=sorted({(e,x//K,y//K) for e,x,y in T}); mine=blocks[part::parts][int(os.environ.get('SKIP',0)):]; G=lines(); LL=[np.concatenate(p) for p in G]; cen=np.array([l.mean(0) for l in LL]); out=[]
    for n,(e,bx,by) in enumerate(mine):
        x0=bx*K*S-M;y0=by*K*S-M;N=int((K*S+2*M)/RES); Z=np.full((N,N),np.nan,'f4')
        for x in range(bx*K-1,bx*K+K+1):
            for y in range(by*K-1,by*K+K+1):
                if (e,x,y) not in T: continue
                z=np.load(T[(e,x,y)])['cm']
                if z.ndim<2: continue
                a=np.where(z==-32768,np.nan,z/50.).astype('f4'); h=a.shape[0]//2; a=a[:h*2,:h*2].reshape(h,2,h,2).mean(axis=(1,3))[::-1]   # row 0 = south
                c0=int((x*S-x0)/RES); r0=int((y*S-y0)/RES); c1=max(c0,0);r1=max(r0,0);c2=min(c0+h,N);r2=min(r0+h,N)
                if c2>c1 and r2>r1: Z[r1:r2,c1:c2]=a[r1-r0:r2-r0,c1-c0:c2-c0]
        land=np.isfinite(Z)
        if land.mean()<.02: continue
        Zo=np.where(land,Z,9999).astype('f4'); Zf=Zo.copy(); tr=Transformer.from_crs(4326,e,always_xy=True).transform; cut=openings(Zf,x0,y0,N,tr,XC,G,cen); L,to,o=flood(Zf,land); z=Zf.ravel(); D,E,area=label(z,L,to,o,N,N,.03); zo=Zo.ravel(); fill=np.where(land.ravel(),L-zo,0); D2=D
        gx,gy=Transformer.from_crs(e,26986,always_xy=True).transform(*[v.ravel() for v in np.meshgrid(x0+np.array([0,N])*RES,y0+np.array([0,N])*RES)]); ii=np.arange(N)/N
        px=(gx[0]+(gx[1]-gx[0])*ii[None,:]+(gx[2]-gx[0])*ii[:,None]); py=(gy[0]+(gy[1]-gy[0])*ii[None,:]+(gy[2]-gy[0])*ii[:,None]); c_=np.clip(((px-BOX[0])//20).astype(int),0,SO['imp'].shape[1]-1); r_=np.clip(((py-BOX[1])//20).astype(int),0,SO['imp'].shape[0]-1)
        sh={n:np.bincount(E,weights=SO[n][r_,c_].ravel(),minlength=area.size)/np.maximum(np.bincount(E,minlength=area.size),1) for n in SO}
        ix=np.argsort(D,kind='stable'); start=np.searchsorted(D[ix],np.arange(area.size+1))   # cells of each dip
        cx,cy=tr(cen[:,0],cen[:,1])
        inside=(cx>=x0+M)&(cx<x0+M+K*S)&(cy>=y0+M)&(cy<y0+M+K*S)
        for s in np.nonzero(inside)[0]:
            pts=[]
            for P in G[s]:
                X,Y=tr(P[:,0],P[:,1]); l=LineString(np.c_[X,Y]) if len(X)>1 else None
                if l is None or l.length<1: continue
                for t in np.arange(0,l.length+1,4): q=l.interpolate(t); pts.append((q.x,q.y))
            if not pts: continue
            p=np.array(pts); c=((p[:,0]-x0)/RES).astype(int); r=((p[:,1]-y0)/RES).astype(int); cells=set()
            for dr in(-1,0,1):
                for dc in(-1,0,1): cells.update(((r+dr)*N+c+dc)[(r+dr>=0)&(r+dr<N)&(c+dc>=0)&(c+dc<N)].tolist())
            cells=np.array(sorted(cells),dtype=np.int64); cells=cells[land.ravel()[cells]]
            if len(cells)<len(p)*.5: out.append(dict(road=int(s),seen=0)); continue
            best=dict(road=int(s),seen=1,deep=round(float(fill[cells].max()),2),len=len(p)*4)
            best['dips']=[]
            for d in np.unique(D[cells]):
                if d==0: continue
                k=cells[D[cells]==d]; low=float(zo[k].min()); spill=float(L[k[0]]); dc=ix[start[d]:start[d+1]]; A=area[d]; bot=float(z[dc].min())
                if spill-low<.1: continue
                v=[round(1000*float(np.maximum(low+q-z[dc],0).sum())/A,2) if spill-low>=q else None for q in(.05,.15,.30)]
                lw=k[np.argmin(zo[k])]; best['dips'].append(dict(x=round(float(px[lw//N,lw%N]),1),y=round(float(py[lw//N,lw%N]),1),paved=round(float(sh['imp'][d]),3),aws=round(float(sh['aws'][d]),1),slow=round(float(sh['slow'][d]),2),deep=round(spill-low,2),above=round(low-bot,2),ha=round(A*RES*RES/1e4,2),mm=v,wet=int((spill-zo[k]>=.15).sum())))
            out.append(best)
        print(part,n,len(mine),(e,bx,by),cut,int(area.size),len(out),flush=True); json.dump(out,open(W+f'c_{part}{os.environ.get("SKIP","")}.json','w'))
if __name__=='__main__': main(int(sys.argv[1]),int(sys.argv[2]))
