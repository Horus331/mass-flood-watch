import cv2;cv2.setNumThreads(1);import sys,glob,numpy as np,os;sys.path.insert(0,'/root/w/s')
from feat import maps;import lab
def go(f):
    k=os.path.basename(f)[:-4];z=np.load(f);H=z['mask'].shape;g=np.random.default_rng(1);L=np.load('/root/w/out/lab8.npz')['L'];out=[]
    dic=dict(blue=z['blue'],v=z['v']);M=z['mask'][::2,::2]
    for r0 in range(0,H[0],1000):
        w=(max(r0-100,0),min(r0+1100,H[0]),0,H[1]);F,N=maps(dic,w);off=(r0-w[0])//2;n=min(500,(H[0]-r0+1)//2);F=F[off:off+n];m=M[r0//2:r0//2+n];n=min(len(F),len(m));F=F[:n];m=m[:n]
        i0=(lab.Y1-int(z['y1']))//8+r0//2;j0=(int(z['x0'])-lab.X0)//8
        l=np.zeros(m.shape,'u1');a=np.arange(m.shape[0])+i0;b=np.arange(m.shape[1])+j0;ok=np.ix_((a>=0)&(a<L.shape[0]),(b>=0)&(b<L.shape[1]));l[ok]=L[a[(a>=0)&(a<L.shape[0])][:,None],b[(b>=0)&(b<L.shape[1])]];l[~m]=0
        for c in(1,2,3,4):
            q=np.flatnonzero(l.ravel()==c);q=g.choice(q,min(len(q),450),replace=False) if len(q) else q
            out.append((F.reshape(-1,F.shape[-1])[q],np.full(len(q),c)))
    np.savez('/root/w/samp/'+k,X=np.concatenate([a for a,_ in out]),y=np.concatenate([b for _,b in out]),N=N);return k
if __name__=='__main__':
    os.makedirs('/root/w/samp',exist_ok=True);from multiprocessing import Pool
    F=[f for f in sorted(glob.glob('/root/w/warp/'+sys.argv[1])) if not os.path.exists('/root/w/samp/'+os.path.basename(f))]
    with Pool(3) as p:
        for k in p.imap_unordered(go,F): print(k,flush=True)
