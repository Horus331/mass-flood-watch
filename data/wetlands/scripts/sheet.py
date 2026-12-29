# contact sheet of numbered patches to label by eye: python3 sheet.py a|b seed out n [uncertain]
import sys,numpy as np,cv2,glob,os,json,pickle
k,seed,out,n=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]);g=np.random.default_rng(seed);F=sorted(glob.glob(f'/root/w/prop/{k}_*.npz'));W,H={'a':(110,72),'b':(66,43)}[k];zo=150/W;cols=13;T=[];per=int(np.ceil(n/len(F)));C=[]
un=len(sys.argv)>5
for f in F:
    z=np.load(f);p=np.arange(len(z['i']))
    if un: P=np.load(f'/root/w/obj/{os.path.basename(f)}')['p'];q=np.abs(P-.5);p=p[np.argsort(q+g.random(len(q))*.15)[:per*6]]
    C+=[(f,int(t)) for t in g.choice(p,min(per,len(p)),replace=False)]
g.shuffle(C);C=sorted(C[:n],key=lambda x:x[0]);last=None;I=[]
for t,(f,q) in enumerate(C):
    q=int(q)
    if f!=last: w=np.load(f.replace('/prop/','/warp/'))['v'];z=np.load(f);last=f
    i,j=int(z['i'][q]),int(z['j'][q]);h2,w2=H//2,W//2;v=np.full((H,W,3),255,'u1');a,b=max(i-h2,0),max(j-w2,0);c=w[a:i+h2,b:j+w2];v[a-(i-h2):a-(i-h2)+c.shape[0],b-(j-w2):b-(j-w2)+c.shape[1]]=np.clip(c.astype('f4')/200*255,0,255)
    v=cv2.resize(v[...,::-1],None,fx=zo,fy=zo,interpolation=cv2.INTER_CUBIC);x,y=v.shape[1]//2,v.shape[0]//2;bw,bh=({'a':(38,13),'b':(22,8)}[k]);cv2.rectangle(v,(int(x-bw*zo/2),int(y-bh*zo/2)),(int(x+bw*zo/2),int(y+bh*zo/2)),(0,0,255),1);cv2.putText(v,str(t),(2,12),0,.42,(0,0,0),3);cv2.putText(v,str(t),(2,12),0,.42,(0,255,255),1);v=cv2.copyMakeBorder(v,1,1,1,1,cv2.BORDER_CONSTANT,value=(0,0,0));I.append(v)
while len(I)%cols: I.append(np.zeros_like(I[0]))
cv2.imwrite(out,np.vstack([np.hstack(I[r:r+cols]) for r in range(0,len(I),cols)]));json.dump([(os.path.basename(f),q) for f,q in C],open(out[:-4]+'.json','w'))
