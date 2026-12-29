# metres of every road piece on each class, and near today's wetland -> roads.npz
import json,numpy as np,lab;from pyproj import Transformer
G=json.load(open('/root/mfw/docs/graph_segments.json'));XY=Transformer.from_crs(4326,26986,always_xy=True).transform
F=np.load('/root/w/out/former8.npz');N=np.load('/root/w/out/now8.npz');C=F['C'];wet=(N['dep']|N['nwi'])>0;hy=N['hydric']>0;d=F['d'];town=N['town'];R=[];P=[]
for i,s in enumerate(G['geo']):
    for p in (s if isinstance(s[0],list) else [s]):
        a=np.array(p,float).reshape(-1,2).cumsum(0)/1e5
        if len(a)<2: continue
        a=np.stack(XY(a[:,0],a[:,1]),1);l=np.r_[0,np.hypot(*np.diff(a,axis=0).T).cumsum()];q=np.arange(1,max(l[-1],1.5),2);P.append(np.c_[np.interp(q,l,a[:,0]),np.interp(q,l,a[:,1])]);R.append(np.full(len(q),i))
R=np.concatenate(R);P=np.concatenate(P)
def at(M,P,dx=0,dy=0): r=((lab.Y1-P[:,1]-dy)//8).astype(int);c=((P[:,0]+dx-lab.X0)//8).astype(int);ok=(r>=0)&(r<M.shape[0])&(c>=0)&(c<M.shape[1]);o=np.zeros(len(P),M.dtype);o[ok]=M[r[ok],c[ok]];return o
if __name__=='__main__':
    n=len(G['geo']);c=at(C,P);t=at(town,P);dist=at(d,P);S=lambda m:np.bincount(R[m],minlength=n)*2.
    o=dict(high=S(c==3),medium=S(c==2),low=S(c==1),near=S((dist<=30)),onwet=S(at(wet.astype('u1'),P)>0),hydric=S(at(hy.astype('u1'),P)>0),len=S(c>=0),ind3=S(t>0))
    for k,(x,y) in enumerate([(3000,0),(-3000,0),(0,3000),(0,-3000),(2121,2121),(2121,-2121),(-2121,2121),(-2121,-2121)]): o[f'fake{k}']=S(at((C>=2).astype('u1'),P,x,y)>0)
    np.savez_compressed('/root/w/out/roads.npz',**o);q=t>0;L=q.sum()*2/1000;print('road km in the District %.0f'%L);[print(k,'%.1f km %.2f%%'%(m.sum()*2/1000,100*m.sum()/q.sum())) for k,m in(('high',q&(c==3)),('medium',q&(c==2)),('low',q&(c==1)),('high or medium',q&(c>=2)),('within 30 m of today wetland or water',q&(dist<=30)),('on wet soil',q&(at(hy.astype('u1'),P)>0)))];s=o['high']+o['medium'];print('pieces with 25 m or more on former wetland',(s>=25).sum(),'of',(o['ind3']>0).sum())
