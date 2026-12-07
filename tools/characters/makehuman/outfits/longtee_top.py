import json,numpy as np,sys
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
W='/tmp/claude-0/s/271736950917/scratchpad/ow2'
d=json.load(open(W+'/lt.json'));m=d['meshes'][0]
P=np.array(m['pos']).reshape(-1,3);I=np.array(m['idx']).reshape(-1,3);n=len(P)
r=np.r_[I[:,0],I[:,1],I[:,2]];c=np.r_[I[:,1],I[:,2],I[:,0]]
k,lab=connected_components(coo_matrix((np.ones(len(r)),(r,c)),shape=(n,n)),directed=False)
keep=[i for i in range(k) if P[lab==i][:,1].min()>-7.0 and i<3]
keepv=np.isin(lab,keep);I2=I[keepv[I].all(1)]
used=np.unique(I2);mp=-np.ones(n,int);mp[used]=np.arange(len(used))
sub=lambda a,w:np.array(a).reshape(n,w)[used].ravel().tolist()
m2=dict(m);m2['pos']=sub(m['pos'],3);m2['uv']=sub(m['uv'],2)
for key in ['skinIndex','skinWeight']:m2[key]=sub(m[key],4)
for key in ['n','col']:
  if key in m: m2[key]=sub(m[key],len(m[key])//n)
m2['idx']=mp[I2].ravel().tolist()
import os
NI=int(os.environ.get('SMI','0'))
if NI:
  V0=np.array(m2['pos']).reshape(-1,3);F0=mp[I2]
  key=np.round(V0/0.002).astype(np.int64);_,wid,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);inv=inv.ravel()
  V=V0[wid].copy();F=inv[F0];nv=len(V)
  F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]
  e=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]];e=np.r_[e,e[:,::-1]]
  A=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(nv,nv)).tocsr();A.data[:]=1
  from collections import Counter
  ed=np.sort(np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]],1);cnt=Counter(map(tuple,ed))
  bd=np.zeros(nv,bool)
  for (x,y),v in cnt.items():
    if v==1: bd[x]=bd[y]=True
  deg=np.asarray(A.sum(1)).ravel()
  for it in range(NI):
    for lam in (0.5,-0.53):
      L=A@V/deg[:,None]-V;L[bd]=0;V=V+lam*L
  BE=np.array([k for k,v in cnt.items() if v==1]);nb=int(os.environ.get('BSMI','0'))
  if nb:
    Ab=coo_matrix((np.ones(2*len(BE)),(np.r_[BE[:,0],BE[:,1]],np.r_[BE[:,1],BE[:,0]])),shape=(nv,nv)).tocsr();Ab.data[:]=1;db=np.asarray(Ab.sum(1)).ravel()
    lo=V[:,1]<-6.0
    for it in range(nb):
      for lam in (0.5,-0.53):
        L=Ab@V/np.maximum(db,1)[:,None]-V;L[~bd|lo]=0;V=V+lam*L
  N=np.zeros_like(V);fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])
  for j in range(3): np.add.at(N,F[:,j],fn)
  N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
  m2['pos']=V[inv].round(4).ravel().tolist()
  if 'n' in m2: m2['n']=N[inv].round(4).ravel().tolist()
  print('welded',len(V0),'->',nv,'boundary',bd.sum())
  print('smoothed',NI,'has n','n' in m2);m2['tex']='ltop_01.jpg'
B=json.load(open(W+'/base.json'));body=[x for x in B['meshes'] if x['name']=='body'][0]
BP=np.array(body['pos']).reshape(-1,3);BI=np.array(body['idx']).reshape(-1,3);cy=BP[BI].mean(1)[:,1]
h=d['hide'];hid=[f for s,cn in zip(h[0::2],h[1::2]) for f in range(s,s+cn) if True]
rl=[]
for f in sorted(hid):
  if rl and rl[-2]+rl[-1]==f: rl[-1]+=1
  else: rl+=[f,1]
json.dump({'shape':'longtee','meshes':[m2],'hide':rl},open(W+'/lt2.json','w'));print('keep',keep)
