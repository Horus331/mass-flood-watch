import sys;sys.path.insert(0,'/root/w/s')
import numpy as np,cv2,glob;from mosaic import clean,el
def final(k):
    """marsh = near marsh signs that outweigh the other blue ink around them, inside the texture model's marsh; at least two signs or one sure one"""
    k_=k[0];z=np.load(glob.glob(f'/root/w/pred/{k}*')[0]);q=np.load(glob.glob(f'/root/w/obj/{k}*')[0]);m=z['mask'].astype('u1');o=clean(z['P'],m,3);p1=cv2.GaussianBlur(z['P'][0].astype('f4')/250,(0,0),1.5)
    s,near,cut,fcut=((12,17,.35,.35),(7,9,.5,.45))[k_=='b'];A=np.zeros(m.shape,'f4');B=A.copy();C=A.copy();a=np.minimum(q['i']//2,m.shape[0]-1);b=np.minimum(q['j']//2,m.shape[1]-1);np.add.at(A,(a,b),q['p']);np.add.at(B,(a,b),1-q['p']);np.add.at(C,(a,b),(q['p']>cut)*1.)
    G=lambda x,s:cv2.GaussianBlur(x,(0,0),s)*2*np.pi*s*s;a_,b_=G(A,s),G(B,s);field=a_/(a_+b_+.15);d=cv2.distanceTransform((C==0).astype('u1'),cv2.DIST_L2,5)
    x=((d<=near)&(field>fcut)&(p1>.25)&(o!=2)).astype('u1');x=cv2.morphologyEx(x,cv2.MORPH_CLOSE,el(5 if k_=='a' else 3))*(o!=2);x=cv2.morphologyEx(x.astype('u1'),cv2.MORPH_OPEN,el(3))
    n,L,st,_=cv2.connectedComponentsWithStats(x);num=np.bincount(L.ravel(),C.ravel(),n);sure=np.zeros(n);np.maximum.at(sure,L[a,b],q['p']);ok=(st[:,4]*64>=6000)&((num>=2)|(sure>.8));ok[0]=False;o[o==1]=0;o[ok[L]]=1;return o*m,z
def show(k,i,j,h=425):
    o,z=final(k);w=np.load(glob.glob(f'/root/w/warp/{k}*')[0]);v=(np.clip(w['v'][i-h:i+h,j-h:j+h].astype('f4')/200,0,1)*255).astype('u1')[...,::-1].copy();q=cv2.resize(o[(i-h)//2:(i+h)//2,(j-h)//2:(j+h)//2],(v.shape[1],v.shape[0]),interpolation=cv2.INTER_NEAREST);u=v.copy();u[q==1]=(u[q==1]*.6+np.array([255,0,255])*.4).astype('u1');u[q==2]=(u[q==2]*.6+np.array([0,140,255])*.4).astype('u1');return np.hstack([v,u])
if __name__=='__main__':
    from multiprocessing import Pool
    a=[(x.split(',')[0],int(x.split(',')[1]),int(x.split(',')[2])) for x in sys.argv[2:]]
    with Pool(2) as p: A=p.starmap(show,a)
    cv2.imwrite(sys.argv[1],cv2.resize(np.vstack([np.hstack(A[r:r+2]) for r in range(0,len(A),2)]),None,fx=.82,fy=.82,interpolation=cv2.INTER_AREA))
