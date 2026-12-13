# 겨드랑이 앞 주름 펴기 보정(2026-12-13 어려운 일 17): 팔을 머리 위로 들면 겨드랑이 앞에 뾰족한 살 조각이 남는 것을 없앤다.
# 원인은 무게가 아니라 모양: 기본 자세(팔 내림)에서 가슴 근육 끝이 팔 위로 접힌 날카로운 주름(면 사이 110~150도)이 팔을 들어도 그대로 남는다.
# 방법: 팔 든 자세의 뼈 행렬로 몸을 세운 뒤, 주름 둘레만 면을 따라 펴고, 그 차이를 기본 자세 쪽으로 되돌려 m['fix']에 넣는다.
#       group.js가 그릴 때마다 위팔 든 각도에 맞춰 섞는다(팔을 내리면 0 → 기본 모습 그대로).
# (2026-12-13 게임 Room1009용으로 법선 차이 n도 넣음)
# python3 armpit_fix.py <in.json> <out.json> <뼈 행렬.json>   환경 변수 RIN(다 펴는 고리 수, 3) ROUT(약해지며 끝나는 고리 수, 7) N(반복, 40) K(세기, 0.6) ANG(주름으로 보는 각, 60)
# 뼈 행렬.json: 두 팔을 머리 뒤로 올린 자세에서 뼈마다 '몸 기준 4×4(열 우선)' — README "겨드랑이 주름" 참고(DUMPB)
import json,sys,os
import numpy as np
from collections import defaultdict
inp,out,bj=sys.argv[1:4]
RIN=int(os.environ.get('RIN',3)); ROUT=int(os.environ.get('ROUT',7)); N=int(os.environ.get('N',40)); K=float(os.environ.get('K',0.6)); ANG=float(os.environ.get('ANG',60))
d=json.load(open(inp)); names=[b['name'] for b in d['bones']]; BJ=json.load(open(bj))
A=np.array([np.array(BJ[n]).reshape(4,4).T for n in names])            # 뼈마다 4×4
m=[m for m in d['meshes'] if m['name']=='body'][0]
P=np.array(m['pos'],float).reshape(-1,3); nv=len(P); F=np.array(m['idx']).reshape(-1,3)
SI=np.array(m['skinIndex']).reshape(-1,4); SW=np.array(m['skinWeight'],float).reshape(-1,4)
Mv=np.einsum('vj,vjab->vab',SW,A[SI])                                   # 점마다 섞은 행렬
Q=np.einsum('vab,vb->va',Mv[:,:3,:3],P)+Mv[:,:3,3]
key=np.round(P*1e4).astype(np.int64); _,grp=np.unique(key,axis=0,return_inverse=True); grp=grp.ravel(); G=grp.max()+1
Pg=np.zeros((G,3)); Pg[grp]=P; Qg=np.zeros((G,3)); np.add.at(Qg,grp,Q); Qg/=np.bincount(grp,minlength=G)[:,None]
Fg=grp[F]; n0=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); n0/=np.maximum(np.linalg.norm(n0,axis=1),1e-12)[:,None]
em=defaultdict(list)
for fi,f in enumerate(Fg):
  for a,b in ((f[0],f[1]),(f[1],f[2]),(f[2],f[0])): em[(min(a,b),max(a,b))].append(fi)
E=np.array(list(em.keys())); E=np.concatenate([E,E[:,::-1]]); deg=np.bincount(E[:,0],minlength=G).astype(float)
bone={b['name']:b for b in d['bones']}
fix={}
for s in 'lr':
  ua=np.array(bone['upperarm_'+s]['head']); seed=np.zeros(G,bool)
  for e,fs in em.items():
    if len(fs)!=2: continue
    mid=(Pg[e[0]]+Pg[e[1]])/2
    if np.linalg.norm(mid-ua)>1.6 or mid[2]<ua[2]: continue            # 겨드랑이 앞쪽만
    if np.degrees(np.arccos(np.clip(n0[fs[0]]@n0[fs[1]],-1,1)))>ANG: seed[list(e)]=True
  ring=np.where(seed,0,999)
  for r in range(1,ROUT+1):
    nb=np.full(G,999); np.minimum.at(nb,E[:,0],ring[E[:,1]]); ring=np.minimum(ring,nb+1)
  mask=np.clip((ROUT-ring)/max(ROUT-RIN,1),0,1); mask=mask*mask*(3-2*mask)
  X=Qg.copy()
  for it in range(N):
    acc=np.zeros_like(X); np.add.at(acc,E[:,0],X[E[:,1]]); X=X+(K*mask)[:,None]*(acc/np.maximum(deg,1)[:,None]-X)
  dq=(X-Qg)[grp]; vi=np.nonzero(np.linalg.norm(dq,axis=1)>1e-4)[0]
  dr=np.einsum('vab,vb->va',np.linalg.inv(Mv[vi][:,:3,:3]),dq[vi])    # 든 자세의 차이를 기본 자세로 되돌림
  b=bone['upperarm_'+s]; dv=np.array(b['tail'])-np.array(b['head']); dv/=np.linalg.norm(dv)
  el=float(np.degrees(np.arcsin(np.clip((A[names.index('upperarm_'+s)][:3,:3]@dv)[1],-1,1))))
  # 빛 방향(법선) 차이: 기본 자세에서 보정 전·후의 점 법선 차이(게임은 법선을 다시 계산하지 않으므로 함께 넣는다)
  def vn(Pv):
    f=np.cross(Pv[F[:,1]]-Pv[F[:,0]],Pv[F[:,2]]-Pv[F[:,0]]); Ng=np.zeros((G,3)); [np.add.at(Ng,Fg[:,k],f) for k in range(3)]
    return (Ng/np.maximum(np.linalg.norm(Ng,axis=1),1e-12)[:,None])[grp]
  P1=P.copy(); P1[vi]+=dr; dn=(vn(P1)-vn(P))[vi]
  fix['armup_'+s]={'i':vi.tolist(),'d':np.round(dr,5).ravel().tolist(),'n':np.round(dn,4).ravel().tolist(),'bone':'upperarm_'+s,'dir':np.round(dv,5).tolist(),'el':round(el,1)}
  print(s,'seed',int(seed.sum()),'moved',len(vi),'max move %.3f'%np.linalg.norm(dq,axis=1).max(),'el %.0f'%el)
m['fix']=fix
json.dump(d,open(out,'w'))
