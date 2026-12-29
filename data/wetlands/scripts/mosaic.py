# traced sheets -> two District grids (1885-87 and 1935-46): 1 marsh, 2 open water; moved by each sheet's own shift
import numpy as np,glob,os,json,cv2,lab
S=json.load(open('/root/w/out/shift.json'));el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
def clean(P,m,r=5):
    p1,p2=(cv2.GaussianBlur(P[c].astype('f4')/250,(0,0),1.) for c in(0,1))
    w=((p2>.5)&(p2>=p1)).astype('u1');w=cv2.morphologyEx(cv2.morphologyEx(w,cv2.MORPH_CLOSE,el(3)),cv2.MORPH_OPEN,el(2))
    n,L,st,_=cv2.connectedComponentsWithStats(w);ok=st[:,4]*64>=2500;ok[0]=False;w=ok[L].astype('u1')
    n,L,st,_=cv2.connectedComponentsWithStats(1-w,connectivity=4);hole=(st[:,4]*64<2e5);hole[0]=False;touch=np.unique(np.r_[L[0],L[-1],L[:,0],L[:,-1]]);hole[touch]=False
    big=cv2.connectedComponentsWithStats(w)[2];w=(w|(hole[L]&(cv2.dilate(w,el(12))>0))).astype('u1')
    s=((p1>.45)|((p2>.3)&(w==0)&(p1>.2))).astype('u1')*(1-w);s=cv2.morphologyEx(s,cv2.MORPH_CLOSE,el(2))*(1-w);s=cv2.morphologyEx(s,cv2.MORPH_OPEN,el(r))
    n,L,st,_=cv2.connectedComponentsWithStats(s);ok=st[:,4]*64>=8000;ok[0]=False;s=ok[L].astype('u1');o=np.zeros(m.shape,'u1');o[s>0]=1;o[w>0]=2;return o*m
def local(o,m,R,k=5):
    """move every square by the mean shift of the five nearest pond windows (weights 1/(distance + 800 m))"""
    h,w=o.shape;g=50;a,b=np.mgrid[0:h+g:g,0:w+g:g];d=np.hypot(a[...,None]-R[:,0],b[...,None]-R[:,1]);q=np.argsort(d,-1)[...,:k];W=1/(np.take_along_axis(d,q,-1)+100);sx,sy=((R[:,c][q]*W).sum(-1)/W.sum(-1)/8 for c in(2,3))
    sx,sy=(cv2.resize(v.astype('f4'),(v.shape[1]*g,v.shape[0]*g),interpolation=cv2.INTER_LINEAR)[g//2:g//2+h,g//2:g//2+w] for v in(sx,sy));y,x=np.mgrid[0:h,0:w].astype('f4');return cv2.remap(o,x-sx,y+sy,cv2.INTER_NEAREST)
if __name__=='__main__':
    from show import final
    for k in 'ab':
        G=np.zeros(lab.S,'u1');C=np.zeros(lab.S,'u1')
        for f in sorted(glob.glob(f'/root/w/pred/{k}_*.npz')):
            n=os.path.basename(f)[:-4];o,z=final(n);sh=S[n];M_=z['mask']
            if 'R' in sh: o,M_=local(o,M_,np.array(sh['R'])),local(z['mask'].astype('u1'),z['mask'],np.array(sh['R']))>0;dy=dx=0
            else: dy,dx=sh['dy'],sh['dx']
            i0=(lab.Y1-int(z['y1']))//8-round(dy/8);j0=(int(z['x0'])-lab.X0)//8+round(dx/8)
            a,b=max(i0,0),max(j0,0);c,d=min(i0+o.shape[0],G.shape[0]),min(j0+o.shape[1],G.shape[1]);q=np.s_[a:c,b:d];p=np.s_[a-i0:c-i0,b-j0:d-j0]
            m=M_[p];G[q]=np.where(m,np.maximum(G[q],o[p]),G[q]);C[q]|=m.astype('u1')
        np.savez_compressed(f'/root/w/out/old_{k}.npz',G=G,C=C);t=np.load('/root/w/out/now8.npz')['town']>0;print(k,'cover %.4f'%C[t].mean(),'marsh %.2f%% water %.2f%%'%tuple(100*(G[t]==i).mean() for i in(1,2)))
