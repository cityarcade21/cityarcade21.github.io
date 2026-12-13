# 머리카락 잘게 나누고 겹 끝 붙이기(2026-12-13 어려운 일 17, 사용자 선택 "머리 모델을 잘게 나눠 다듬는다"):
# 가까이 찍으면 위 겹이 아래 겹 위로 끝나는 곳이 각진 단(층)으로 보이는 것을 줄인다. 머리 모양·그림은 그대로.
# ① 세모마다 4개로 나눔(자리·그림 자리·밝기·무게를 가운데 값으로) ② 면을 따라 고르게 펴되 줄어들지 않게(Taubin), 열린 가장자리는 가장자리 선을 따라서만
# ③ 열린 가장자리 점에서 머리카락 안쪽(면 법선 반대)으로 선을 쏴 가까이(MAXD) 다른 머리카락 면이 있으면 그 바로 위(EPS)로 내려 붙이고 안쪽 고리도 따라 내림
# python3 hair_subdiv.py <in.json> <out.json>   환경 변수 LEV(나누는 횟수 1) SM(펴기 반복 6) MAXD(0.3) EPS(0.01) RINGS(4) TUCK(1)
import json,sys,os
import numpy as np
inp,out=sys.argv[1:3]
LEV=int(os.environ.get('LEV',1)); SM=int(os.environ.get('SM',6)); MAXD=float(os.environ.get('MAXD',0.3)); EPS=float(os.environ.get('EPS',0.01)); RINGS=int(os.environ.get('RINGS',4)); TUCK=int(os.environ.get('TUCK',1))
d=json.load(open(inp)); h=[m for m in d['meshes'] if m['name']=='hair'][0]; nb=len(d['bones'])
P=np.array(h['pos'],float).reshape(-1,3); UV=np.array(h['uv'],float).reshape(-1,2); F=np.array(h['idx']).reshape(-1,3)
COL=np.array(h['col'],float) if 'col' in h else None
SI=np.array(h['skinIndex']).reshape(-1,4); SW=np.array(h['skinWeight'],float).reshape(-1,4)
W=np.zeros((len(P),nb)); [np.add.at(W,(np.arange(len(P)),SI[:,j]),SW[:,j]) for j in range(4)]
def weld(P): key=np.round(P*1e4).astype(np.int64); _,g=np.unique(key,axis=0,return_inverse=True); return g.ravel()
for lev in range(LEV):
  E=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1); u,inv=np.unique(E,axis=0,return_inverse=True); inv=inv.ravel(); n=len(P); nf=len(F)
  mid=lambda A:(A[u[:,0]]+A[u[:,1]])/2
  P=np.concatenate([P,mid(P)]); UV=np.concatenate([UV,mid(UV)]); W=np.concatenate([W,mid(W)])
  if COL is not None: COL=np.concatenate([COL,mid(COL)])
  a,b,c=F[:,0],F[:,1],F[:,2]; ab,bc,ca=n+inv[:nf],n+inv[nf:2*nf],n+inv[2*nf:]
  F=np.concatenate([np.stack([a,ab,ca],1),np.stack([ab,b,bc],1),np.stack([ca,bc,c],1),np.stack([ab,bc,ca],1)])
grp=weld(P); G=grp.max()+1; Pg=np.zeros((G,3)); np.add.at(Pg,grp,P); Pg/=np.bincount(grp,minlength=G)[:,None]; Fg=grp[F]
E=np.sort(np.concatenate([Fg[:,[0,1]],Fg[:,[1,2]],Fg[:,[2,0]]]),1); u,c=np.unique(E,axis=0,return_counts=True)
A=np.concatenate([u,u[:,::-1]]); B=u[c==1]; B2=np.concatenate([B,B[:,::-1]]); isb=np.zeros(G,bool); isb[B.ravel()]=True
deg=np.bincount(A[:,0],minlength=G).astype(float); bdeg=np.maximum(np.bincount(B2[:,0],minlength=G),1).astype(float)
def lap(X):
  acc=np.zeros_like(X); np.add.at(acc,A[:,0],X[A[:,1]]); L=acc/np.maximum(deg,1)[:,None]-X
  ab_=np.zeros_like(X); np.add.at(ab_,B2[:,0],X[B2[:,1]]); L[isb]=(ab_/bdeg[:,None]-X)[isb]; return L
X=Pg.copy()
for it in range(SM): X=X+0.5*lap(X); X=X-0.53*lap(X)
def normals(X):
  fn=np.cross(X[Fg[:,1]]-X[Fg[:,0]],X[Fg[:,2]]-X[Fg[:,0]]); N=np.zeros((G,3)); [np.add.at(N,Fg[:,k],fn) for k in range(3)]
  return N/np.maximum(np.linalg.norm(N,axis=1),1e-12)[:,None]
nt=0
if TUCK:
  N=normals(X); C=np.array([0,X[:,1].min()*0.35+X[:,1].max()*0.65,X[:,2].mean()*0.5]); N*=np.where(((X-C)*N).sum(1)<0,-1,1)[:,None]   # 바깥을 향하게
  def hit(o,dv,skip):
    a=X[Fg[:,0]]; e1=X[Fg[:,1]]-a; e2=X[Fg[:,2]]-a; pv=np.cross(dv,e2); det=(e1*pv).sum(1); ok=np.abs(det)>1e-12; inv=np.where(ok,1/np.where(ok,det,1),0)
    tv=o-a; uu=(tv*pv).sum(1)*inv; qv=np.cross(tv,e1); vv=(qv@dv)*inv; t=(e2*qv).sum(1)*inv
    ok&=(uu>=-1e-6)&(vv>=-1e-6)&(uu+vv<=1+1e-6)&(t>0.003)&~skip
    return t[ok].min() if ok.any() else np.inf
  # 이웃 2고리 안의 면은 빼고 찾는다(자기 겹에 닿지 않게)
  nbr=[set() for _ in range(G)]
  for a_,b_ in A: nbr[a_].add(b_)
  def near(v):
    s={v}|nbr[v]; s2=set(s); [s2.update(nbr[x]) for x in s]; return np.isin(Fg,list(s2)).any(1)
  disp=np.zeros((G,3)); moved=np.zeros(G,bool)
  for v in np.nonzero(isb)[0]:
    t=hit(X[v],-N[v],near(v))
    if EPS<t<MAXD: disp[v]=-N[v]*(t-EPS); moved[v]=True
  nt=int(moved.sum()); ring=np.where(moved,0,99)
  for r in range(1,RINGS+1):
    nbm=np.full(G,99); np.minimum.at(nbm,A[:,0],ring[A[:,1]]); new=(ring==99)&(nbm==r-1); src=ring[A[:,1]]==r-1
    acc=np.zeros((G,3)); cnt=np.zeros(G); np.add.at(acc,A[src,0],disp[A[src,1]]); np.add.at(cnt,A[src,0],1)
    disp[new]=acc[new]/np.maximum(cnt[new],1)[:,None]*((RINGS+1-r)/(RINGS+2-r)); ring[new]=r
  for v in np.nonzero((ring>0)&(ring<99))[0]:
    m=np.linalg.norm(disp[v])
    if m<1e-6: continue
    t=hit(X[v],disp[v]/m,near(v))
    if t-EPS<m: disp[v]*=max(t-EPS,0)/m
  X=X+disp
P2=X[grp]
top=np.argsort(-W,1)[:,:4]; tw=np.take_along_axis(W,top,1); tw/=np.maximum(tw.sum(1,keepdims=True),1e-9)
h['pos']=np.round(P2,5).tolist(); h['uv']=np.round(UV,5).tolist(); h['idx']=F.ravel().tolist()
h['skinIndex']=top.ravel().astype(int).tolist(); h['skinWeight']=np.round(tw.ravel(),5).tolist()
if COL is not None: h['col']=np.round(COL,4).tolist()
h.pop('n',None)
print('hair verts',len(P2),'tris',len(F),'edge verts',int(isb.sum()),'tucked',nt)
json.dump(d,open(out,'w'))
