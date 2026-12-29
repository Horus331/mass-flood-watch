import numpy as np,cv2,glob
def load(k): return np.load(glob.glob(f'/root/w/warp/{k}*.npz')[0])
def runs(b,n):
    c=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((1,2),'u1'));return cv2.morphologyEx(c,cv2.MORPH_OPEN,np.ones((1,n),'u1'))
def maps(z,win=None):
    """texture maps every 8 m from the 4 m sheet; win = (r0,r1,c0,c1) in 4 m pixels"""
    q=np.s_[win[0]:win[1],win[2]:win[3]] if win else np.s_[:];b=z['blue'][q].astype('f4')/150;v=z['v'][q].astype('f4')/200;p=np.maximum(b,0);D=1-v[...,0]
    base={'blue':p,'thr':(b>.1).astype('f4'),'gy':np.abs(cv2.Sobel(p,cv2.CV_32F,0,1,ksize=1)),'gx':np.abs(cv2.Sobel(p,cv2.CV_32F,1,0,ksize=1)),'dash5':runs((b>.09).astype('u1'),5).astype('f4'),'dash9':runs((b>.09).astype('u1'),9).astype('f4'),'black':((v.max(-1)<.55)).astype('f4'),'brown':((v[...,0]-v[...,2]>.25)&(v[...,1]<.8)).astype('f4'),'green':((v[...,1]-v[...,0])>.1).astype('f4')}
    d=base['dash5'].astype('u1');base['rows']=(d&(1-np.vstack([np.zeros((1,d.shape[1]),'u1'),d[:-1]]))).astype('f4')
    t=(b>.09).astype('u1');t=(cv2.boxFilter(t.astype('f4'),-1,(3,1))>.5).astype('u1');up=(t&(1-np.vstack([np.zeros((1,t.shape[1]),'u1'),t[:-1]]))).astype('f4');base['multi']=(cv2.boxFilter(up,-1,(1,33),normalize=False,borderType=cv2.BORDER_CONSTANT)>=1.9).astype('f4');base['multi3']=(cv2.boxFilter(up,-1,(1,51),normalize=False,borderType=cv2.BORDER_CONSTANT)>=2.9).astype('f4')
    F,N=[],[]
    h=lambda m:cv2.resize(m,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
    def blur(m,s):   # m at 4 m, s in 4 m pixels, answer at 8 m
        a=h(m)
        if s<=5: return cv2.GaussianBlur(a,(0,0),s/2)
        f=4 if s>=20 else 2;c=cv2.resize(a,(max(a.shape[1]//f,1),max(a.shape[0]//f,1)),interpolation=cv2.INTER_AREA);return cv2.resize(cv2.GaussianBlur(c,(0,0),s/2/f),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR)
    for n,m in base.items():
        for s in (2,5,10,20):
            if (n in('black','brown','green') and s in(2,10)) or (n in('gx','dash9','thr') and s==2): continue
            F.append(blur(m,s));N.append(f'{n}_{s}')
    for s in (5,12): F.append(blur(cv2.erode(p,np.ones((3,3))),s));N.append(f'solid_{s}')
    e=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9));c=cv2.morphologyEx(cv2.morphologyEx((b>.09).astype('u1'),cv2.MORPH_CLOSE,np.ones((5,5),'u1')),cv2.MORPH_OPEN,e).astype('f4');F.append(blur(c,6));N.append('fill')
    return np.stack(F,-1),N
