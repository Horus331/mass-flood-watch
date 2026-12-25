"""Same 3 x 3 km piece of Leominster, same rain, no soil loss: our engine (flat 10 m squares, then with 2 m shape) against LISFLOOD-FP 8.2 at 10 m and at 2 m."""
import sys,os,time,subprocess,numpy as np,glob,json
sys.path.insert(0,'.'); from flood import water
W='work/dips/'; e=6348; 
from pyproj import Transformer
x,y=Transformer.from_crs(4326,e,always_xy=True).transform(-71.760,42.525); n=1500; x0,y0=round(x/2)*2-n,round(y/2)*2-n; N=n  # 2 m squares
I={}
for f in glob.glob(W+'t1/*.npz'):
    z=np.load(f); b=z['b']
    if int(z['e'])==e and b[0]<x0+2*n and b[2]>x0 and b[1]<y0+2*n and b[3]>y0: I[tuple(b)]=z['cm']
Z=np.full((N,N),np.nan,'f4')
for b,c in I.items():
    a=np.where(c==-32768,np.nan,c/50.); a=a.reshape(a.shape[0]//2,2,-1,2).mean(axis=(1,3))[::-1]; c0=int((b[0]-x0)/2);r0=int((b[1]-y0)/2)
    r1,r2,c1,c2=max(r0,0),min(r0+a.shape[0],N),max(c0,0),min(c0+a.shape[1],N); Z[r1:r2,c1:c2]=a[r1-r0:r2-r0,c1-c0:c2-c0]
if __name__=="__main__": print("missing",np.isnan(Z).mean(),Z.min(),Z.max()); Z=np.where(np.isnan(Z),np.nanmean(Z),Z); np.save('Z.npy',Z)
def asc(p,a,res): 
    with open(p,'w') as f: f.write(f'ncols {a.shape[1]}\nnrows {a.shape[0]}\nxllcorner {x0}\nyllcorner {y0}\ncellsize {res}\nNODATA_value -9999\n'); np.savetxt(f,a[::-1],fmt='%.3f')
def lis(a,res,tag,mm=40.,H=3):
    os.makedirs(tag,exist_ok=True); asc(f'{tag}/dem.asc',a,res); open(f'{tag}/rain.rain','w').write(f'rain\n3 hours\n{mm} 0\n{mm} 1\n0 1.001\n'); L=a.shape[0]*res
    open(f'{tag}/bc.bci','w').write(f'N {x0} {x0+L} FREE\nS {x0} {x0+L} FREE\nE {y0} {y0+L} FREE\nW {y0} {y0+L} FREE\n')
    open(f'{tag}/r.par','w').write(f'DEMfile dem.asc\nresroot r\ndirroot out\nsim_time {H*3600}\ninitial_tstep 1\nmassint 300\nsaveint {H*3600}\nfpfric 0.06\nrainfall rain.rain\nbcifile bc.bci\nacceleration\nelevoff\n')
    t=time.time(); p=subprocess.run(['work/lf/b/lisflood','-v','r.par'],cwd=tag,capture_output=True,text=True,env={**os.environ,'OMP_NUM_THREADS':'4'}); print(tag,p.returncode,round(time.time()-t),'s',p.stdout[-300:] if p.returncode else '')
    f=f'{tag}/out/r.max'; return np.loadtxt(f,skiprows=6)[::-1] if os.path.exists(f) else None
if __name__=='__main__':
    k=5; C=Z.reshape(N//k,k,N//k,k).mean(axis=(1,3)); rain=np.zeros((3,N//k,N//k)); rain[0]=40; R={}
    t=time.time(); flat=water.prepare(np.kron(C,np.ones((5,5))).astype('f4'),rough=.06); o=water.run(flat,rain,3); R['ours_flat']=o['top']-C; print('ours flat',round(time.time()-t),'s',o['steps'],o['balance'])
    t=time.time(); g=water.prepare(Z,rough=.06); o=water.run(g,rain,3); R['ours_2m_inside']=o['top']; print('ours',round(time.time()-t),'s',o['steps'],o['balance'])
    R['lis10']=lis(C,10,'l10'); np.savez('cmp.npz',**{k:v for k,v in R.items() if v is not None})
    a,b=R['ours_flat'],R['lis10']; 
    if b is not None: i=slice(3,-3); a,b=a[i,i],b[i,i]; w=(a>.1)|(b>.1); print('depth over 10 cm: both',((a>.1)&(b>.1)).sum(),'ours only',((a>.1)&(b<=.1)).sum(),'LISFLOOD only',((a<=.1)&(b>.1)).sum(),'middle difference',np.median(np.abs(a-b)[w]),'bias',np.mean((a-b)[w]))
