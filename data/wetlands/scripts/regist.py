# how far each old sheet lies from today's map: ponds (or marsh and ponds together) of the sheet against today's, in windows. -> shift per sheet, its left-over error, and for the 1880s a shift that varies over the sheet if that predicts hidden windows better
import numpy as np,glob,os,json,cv2,lab
N=np.load('/root/w/out/now8.npz');W=((N['depwater']|N['soilwater']|N['nwiwater'])>0).astype('f4');V=((W>0)|(N['dep']>0)|(N['nwi']>0)).astype('f4');OUT={}
def windows(p,W,i0,j0,w,m,least,cut):
    R=[]
    for r in range(0,p.shape[0]-w//2,w//2):
        for c in range(0,p.shape[1]-w//2,w//2):
            a=p[r:r+w,c:c+w];i,j=i0+r,j0+c
            if a.sum()*64<least or i-m<0 or j-m<0 or i+a.shape[0]+m>W.shape[0] or j+a.shape[1]+m>W.shape[1]: continue
            b=W[i-m:i+a.shape[0]+m,j-m:j+a.shape[1]+m]
            if b.sum()*64<least: continue
            q=cv2.matchTemplate(b*2-1,a*2-1,cv2.TM_CCOEFF_NORMED);_,v,_,(x,y)=cv2.minMaxLoc(q)
            if v>cut and 0<x<2*m and 0<y<2*m: R.append((r+w/2,c+w/2,(x-m)*8,-(y-m)*8,v))
    return np.array(R).reshape(-1,5)
near=lambda R,r,c,skip=-1,k=5:(lambda d:(lambda q:((R[q,2:4]/(d[q,None]+100)).sum(0)/(1/(d[q]+100)).sum()))(np.argsort(d)[:k]))(np.where(np.arange(len(R))==skip,1e9,np.hypot(R[:,0]-r,R[:,1]-c)))
for f in sorted(glob.glob('/root/w/pred/*.npz')):
    k=os.path.basename(f)[:-4];z=np.load(f);i0=(lab.Y1-int(z['y1']))//8;j0=(int(z['x0'])-lab.X0)//8;p2=cv2.morphologyEx((z['P'][1]>125).astype('u1'),cv2.MORPH_OPEN,np.ones((5,5),'u1')).astype('f4');how='ponds'
    R=windows(p2,W,i0,j0,300 if k[0]=='a' else 500,40 if k[0]=='a' else 20,6e4,.55)
    if len(R)<6: p=cv2.morphologyEx((np.maximum(z['P'][0],z['P'][1])>125).astype('u1'),cv2.MORPH_OPEN,np.ones((9,9),'u1')).astype('f4');R=windows(p,V,i0,j0,700,20,3e5,.25);how='marsh and ponds'
    dx,dy=np.median(R[:,2]),np.median(R[:,3]);e=np.hypot(R[:,2]-dx,R[:,3]-dy);o=dict(n=len(R),how=how,dx=float(dx),dy=float(dy),left=round(float(np.median(e)),1),left90=round(float(np.percentile(e,90)),1),match=round(float(np.median(R[:,4])),2))
    if k[0]=='a' and len(R)>8:
        g=np.array([np.hypot(*(near(R,q[0],q[1],i)-q[2:4])) for i,q in enumerate(R)]);o.update(local_left=round(float(np.median(g)),1),local_left90=round(float(np.percentile(g,90)),1),R=R.round(2).tolist())
    OUT[k]=o;print(k,{a:b for a,b in o.items() if a!='R'},flush=True)
json.dump(OUT,open('/root/w/out/shift.json','w'),indent=1)
