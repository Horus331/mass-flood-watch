# places that may be a marsh sign: peaks of blue ink in a box the size of the sign. Every patch is kept small, with ink strength levelled between sheets
import cv2;cv2.setNumThreads(1);import numpy as np,glob,os,sys
BOX={'a':(38,13),'b':(22,8)};PAT={'a':(72,44),'b':(44,28)}
def go(f):
    n=os.path.basename(f)[:-4];k=n[0];z=np.load(f);m=z['mask'];b=np.maximum(z['blue'].astype('f4')/150,0);v=z['v'].astype('f4')/200;s=b[::4,::4][m[::4,::4]];ink=max(np.percentile(s[s>.08],80) if (s>.08).sum()>500 else .2,.12)
    b=np.minimum(b/ink,1.5);w,h=BOX[k];r=cv2.GaussianBlur(cv2.boxFilter((b>.35).astype('f4'),-1,(w,h)),(0,0),2);r[~m]=0
    d=cv2.dilate(r,np.ones((h+1,int(w*.6)),'u1'));i,j=np.nonzero((r>=d-1e-6)&(r>.22));W,H=PAT[k]
    ok=(i>H)&(i<r.shape[0]-H)&(j>W)&(j<r.shape[1]-W);i,j=i[ok],j[ok]
    if len(i)>1: # one of equal neighbours
        o=np.lexsort((j,i));i,j=i[o],j[o];q=np.unique(np.c_[i//3,j//5],axis=0,return_index=True)[1];i,j=i[q],j[q]
    D=1-v.max(-1);R=np.clip(v[...,0]-v[...,2],0,1);X=np.zeros((len(i),3,16,24),'f4')
    for t,(a,c) in enumerate(zip(i,j)):
        q=np.s_[a-H//2:a+H//2,c-W//2:c+W//2]
        for u,g in enumerate((b,D,R)): X[t,u]=cv2.resize(g[q],(24,16),interpolation=cv2.INTER_AREA)
    big=np.stack([cv2.resize(b[a-H:a+H,c-W:c+W],(24,16),interpolation=cv2.INTER_AREA) for a,c in zip(i,j)]) if len(i) else np.zeros((0,16,24),'f4')
    np.savez('/root/w/prop/'+n,X=np.concatenate([X,big[:,None]],1).astype('f2'),i=i,j=j,r=r[i,j],ink=ink);return n,len(i),round(float(ink),2)
if __name__=='__main__':
    os.makedirs('/root/w/prop',exist_ok=True);from multiprocessing import Pool
    with Pool(2) as p:
        for o in p.imap_unordered(go,[f for a in sys.argv[1:] for f in sorted(glob.glob('/root/w/warp/'+a)) if not os.path.exists('/root/w/prop/'+os.path.basename(f))]): print(*o,flush=True)
