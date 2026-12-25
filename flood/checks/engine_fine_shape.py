"""1.2 x 1.2 km of Leominster: LISFLOOD-FP at 2 m is the reference. Which 10 m run comes closest: LISFLOOD on flat 10 m squares, or ours with the 2 m shape inside?"""
from engine_same_grid import *
Z=np.load('Z.npy')[450:1050,450:1050]; N=600; k=5; C=Z.reshape(N//k,k,N//k,k).mean(axis=(1,3)); rain=np.zeros((3,120,120)); rain[0]=40
o=water.run(water.prepare(Z,rough=.06),rain,3); ours=np.kron(o['top'],np.ones((5,5)))-Z; flat=np.kron(lis(C,10,'s10'),np.ones((5,5)))   # one depth per square; ref=lis(Z,2,'s2'); np.savez('cmp2.npz',ours=ours,flat=flat,ref=ref,Z=Z)
i=slice(15,-15); a,b,r=ours[i,i],flat[i,i],ref[i,i]
for d in(.1,.15,.3):
    for n,m in(('ours',a),('LISFLOOD 10 m',b)): h=((m>d)&(r>d)).sum(); print(d,n,'found',round(h/(r>d).sum(),2),'false',round(((m>d)&(r<=d)).sum()/max((m>d).sum(),1),2),'overlap',round(h/((m>d)|(r>d)).sum(),2))
print('done')
