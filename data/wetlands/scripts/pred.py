# tracer: chance of marsh symbol (p1) and open water (p2) on every 8 m square of a sheet
import cv2;cv2.setNumThreads(1);import sys,glob,os,pickle,numpy as np;sys.path.insert(0,'/root/w/s')
from feat import maps
def go(f):
    k=os.path.basename(f)[:-4];z=np.load(f);H=z['mask'].shape;M,N=pickle.load(open(f'/root/w/model_{k[0]}.pkl','rb'));dic=dict(blue=z['blue'],v=z['v']);m=z['mask'][::2,::2];P=np.zeros((2,)+m.shape,'u1');C=list(M.classes_);it=N.index('thr_20')
    for r0 in range(0,H[0],1000):
        w=(max(r0-100,0),min(r0+1100,H[0]),0,H[1]);F,_=maps(dic,w);off=(r0-w[0])//2;n=min(500,m.shape[0]-r0//2);F=F[off:off+n];n=len(F);s=slice(r0//2,r0//2+n);F2=F[::2,::2];q=m[s][:, :F.shape[1]][::2,::2]&(F2[...,it]>.03)
        if q.any():
            p=M.predict_proba(F2[q])
            for c in(1,2): a=np.zeros(q.shape,'f4');a[q]=p[:,C.index(c)];P[c-1,s,:F.shape[1]]=cv2.resize(a*250,(F.shape[1],F.shape[0]),interpolation=cv2.INTER_LINEAR)
    np.savez_compressed('/root/w/pred/'+k,P=P,mask=m,x0=z['x0'],y1=z['y1']);return k
if __name__=='__main__':
    os.makedirs('/root/w/pred',exist_ok=True);from multiprocessing import Pool
    F=[f for a in sys.argv[1:] for f in sorted(glob.glob('/root/w/warp/'+a)) if not os.path.exists('/root/w/pred/'+os.path.basename(f))]
    with Pool(4) as p:
        for k in p.imap_unordered(go,F): print(k,flush=True)
