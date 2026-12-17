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
  PUSHD=float(os.environ.get('PUSHD','0'))
  if PUSHD>0:
    from scipy.spatial import cKDTree
    Bd=json.load(open(W+'/base.json'));bm=[x for x in Bd['meshes'] if x['name']=='body'][0]
    BPp=np.array(bm['pos']).reshape(-1,3);BF=np.array(bm['idx']).reshape(-1,3)
    BN=np.zeros_like(BPp);fn=np.cross(BPp[BF[:,1]]-BPp[BF[:,0]],BPp[BF[:,2]]-BPp[BF[:,0]])
    for j in range(3): np.add.at(BN,BF[:,j],fn)
    BN/=np.linalg.norm(BN,axis=1,keepdims=True)+1e-9
    tb=cKDTree(BPp);dd,jj=tb.query(V,k=6)
    dn=np.einsum('ikj,ikj->ik',V[:,None,:]-BPp[jj],BN[jj]).min(1)
    nn=BN[jj[:,0]];mv=np.clip(PUSHD-dn,0,None);mv[dd[:,0]>0.4]=0;mv[V[:,1]<4.0]=0
    V=V+mv[:,None]*nn;print('pushed',int((mv>0).sum()))
  SNR=float(os.environ.get('SNR','0'))
  if SNR>0:
    from scipy.spatial import cKDTree
    labw=lab[used][wid];panel=labw==0
    tr=cKDTree(V[panel]);PV=V[panel]
    sl=np.nonzero(~panel)[0];dd,jj=tr.query(V[sl])
    # 소매 윗머리(몸판 가까이)만: 몸판 점 바깥 0.012로 붙임
    w=np.clip(1-dd/SNR,0,1)**1.5
    tgt=PV[jj]+(V[sl]-PV[jj])/np.maximum(dd,1e-6)[:,None]*float(os.environ.get('SNO','0.012'))
    V[sl]=V[sl]+w[:,None]*(tgt-V[sl])
    print('snap',int((w>0).sum()))
  N=np.zeros_like(V);fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])
  for j in range(3): np.add.at(N,F[:,j],fn)
  N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
  m2['pos']=V[inv].round(4).ravel().tolist()
  if 'n' in m2: m2['n']=N[inv].round(4).ravel().tolist()
  print('welded',len(V0),'->',nv,'boundary',bd.sum())
  print('smoothed',NI,'has n','n' in m2);m2['tex']='ltop_01.jpg'
B=json.load(open(W+'/base.json'));body=[x for x in B['meshes'] if x['name']=='body'][0]
BP=np.array(body['pos']).reshape(-1,3);BI=np.array(body['idx']).reshape(-1,3);cy=BP[BI].mean(1)[:,1]
h=d['hide'];hid=[f for s,cn in zip(h[0::2],h[1::2]) for f in range(s,s+cn) if cy[f]>=float(os.environ.get('HY','-99'))]
rl=[]
for f in sorted(hid):
  if rl and rl[-2]+rl[-1]==f: rl[-1]+=1
  else: rl+=[f,1]
SLY=float(os.environ.get('SLY','-99'))
if SLY>-90:   # 2026-12-07 게임용 옆트임: 밑단~SLY 높이까지 양옆(각 ±90°) 삼각형을 뺌
  V0=np.array(m2['pos']).reshape(-1,3);F0=np.array(m2['idx']).reshape(-1,3);cen=V0[F0].mean(1)
  low=cen[:,1]<SLY;cz=np.median(V0[V0[:,1]<SLY][:,2]) if (V0[:,1]<SLY).any() else 0
  ang=np.arctan2(np.abs(cen[:,0]),cen[:,2]-cz)
  SW=float(os.environ.get('SLW','0.18'))*np.clip((SLY-cen[:,1])/0.6,0,1)**0.5   # 위끝은 뾰족하게
  U=np.array(m2['uv']).reshape(-1,2)[:,0][F0]   # 세로 줄(u)로 잘라 가장자리가 곧게
  cut=np.zeros(len(F0),bool)
  for sg in (1,-1):
    near=low&(np.abs(ang-np.pi/2)<0.15)&(np.sign(cen[:,0])==sg)
    if not near.any(): continue
    us=np.median(U[near].mean(1));du=float(os.environ.get('SLU','0.02'))
    cut|=low&(np.sign(cen[:,0])==sg)&(np.abs(U.mean(1)-us)<du*np.clip((SLY-cen[:,1])/0.5,0.3,1))
    print('side',sg,'u',round(us,3))
  m2['idx']=F0[~cut].ravel().tolist();print('slit cut',int(cut.sum()))
WSM=int(os.environ.get('WSM','0'))
if WSM:
  V0=np.array(m2['pos']).reshape(-1,3);F0=np.array(m2['idx']).reshape(-1,3);nv=len(V0)
  SI=np.array(m2['skinIndex']).reshape(-1,4).astype(int);SW=np.array(m2['skinWeight']).reshape(-1,4)
  nb=SI.max()+1;Wd=np.zeros((nv,nb))
  for j in range(4): np.add.at(Wd,(np.arange(nv),SI[:,j]),SW[:,j])
  key=np.round(V0/0.002).astype(np.int64);_,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.ravel()
  e=np.r_[F0[:,[0,1]],F0[:,[1,2]],F0[:,[2,0]]];e=np.r_[e,e[:,::-1]];e=np.r_[e,np.c_[np.arange(nv),np.arange(nv)]]
  A=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(nv,nv)).tocsr();A.data[:]=1
  # 같은 자리 점끼리도 잇기
  G=coo_matrix((np.ones(nv),(np.arange(nv),inv)),shape=(nv,inv.max()+1)).tocsr();A=A+G@G.T;A.data[:]=1
  deg=np.asarray(A.sum(1)).ravel()
  msk=np.clip((float(os.environ.get('WY','0.5'))-V0[:,1])/0.8,0,1)[:,None]   # 엉덩이 아래만
  for it in range(WSM): Wd=Wd+msk*(A@Wd/deg[:,None]-Wd)
  o=np.argsort(-Wd,1)[:,:4];w=np.take_along_axis(Wd,o,1);w/=w.sum(1,keepdims=True)
  m2['skinIndex']=o.ravel().tolist();m2['skinWeight']=w.round(4).ravel().tolist();print('wsm',WSM)
json.dump({'shape':'longtee','meshes':[m2],'hide':rl},open(W+'/lt2.json','w'));print('keep',keep)
