# 케이 단발 머리끝·가장자리 다듬기(2026-12-13 어려운 일 19, 감독14가 넘김): 가까운 컷에서 머리 가장자리에 밝은 얇은 조각·톱니, 가르마 앞 끝에 어두운 조각이 보였다.
# 원인 ① 껍질 가장자리(이마선·가르마·볼 앞)가 두께처럼 안으로 180도 접혀 있어, 접힌 좁은 면이 다른 밝기로 삐져나옴
#      ② 아래 끝 3줄이 안으로 말려 다시 위로 접혀 있고 그 자리 그림(hair.png 아래 14%)이 투명한 가닥 끝이라 거칠게 잘려 톱니·들뜬 조각으로 보임
# 고침: 0) 아래 끝 단(그림 세로 v<VC) 자르기 1) 안쪽 법선과 THR도 넘게 어긋난 가장자리 쪽 면을 가장자리에서 이어진 것만 떼기 1-2) 이웃 면과 THR2도 넘게 접힌 가장자리 면 떼기
#       2) 그림 자리 v를 VO 위로(끝이 불투명) 3) 새 가장자리를 선을 따라 고르게(아래 끝은 N2번). 점·무게는 그대로, 면(idx)·자리(pos)·그림 자리(uv)만 바뀜
# python3 hair_rim.py <in.json> <out.json>   환경 변수 VC(0.115) THR(70) THR2(110) VO(0.16) N(6) N2(24) K(0.5)
import json,sys,os
import numpy as np
inp,out=sys.argv[1:3]; THR=float(os.environ.get('THR',70)); VC=float(os.environ.get('VC',0.115)); VO=float(os.environ.get('VO',0.16)); N=int(os.environ.get('N',6)); RING=int(os.environ.get('RING',3)); THR2=float(os.environ.get('THR2',110)); CORN=float(os.environ.get('CORN',50)); VKEEP=float(os.environ.get('VKEEP',0.5)); N2=int(os.environ.get('N2',24)); VLOW=float(os.environ.get('VLOW',0.3)); K=float(os.environ.get('K',0.5))
d=json.load(open(inp)); h=[m for m in d['meshes'] if m['name']=='hair'][0]
flat=not isinstance(h['pos'][0],list); P=np.array(h['pos'],float).reshape(-1,3); UV=np.array(h['uv'],float).reshape(-1,2); F=np.array(h['idx']).reshape(-1,3)
key=np.round(P*1e4).astype(np.int64); _,grp=np.unique(key,axis=0,return_inverse=True); grp=grp.ravel(); G=grp.max()+1
X=np.zeros((G,3)); X[grp]=P; Fg=grp[F]; Vg=np.zeros(G); Vg[grp]=UV[:,1]
def bnd(Fg):
  E=np.sort(np.concatenate([Fg[:,[0,1]],Fg[:,[1,2]],Fg[:,[2,0]]]),1); u,c=np.unique(E,axis=0,return_counts=True); B=u[c==1]; isb=np.zeros(G,bool); isb[B.ravel()]=True; return B,isb
# 0) 안으로 말려 다시 위로 접힌 끝 단(그림에서 투명한 줄)을 먼저 자른다
hem=UV[:,1][F].max(1)<VC; F=F[~hem]; Fg=Fg[~hem]
# 1) 접힌 테두리 떼기: 가장자리에서 3칸 넘게 떨어진 안쪽 면으로 점 법선을 만들고 가장자리 쪽으로 번지게 한 뒤, 그 법선과 THR도 넘게 어긋난 가장자리 쪽 면을 가장자리에서 이어진 것만 뗀다
import collections
n=np.cross(X[Fg[:,1]]-X[Fg[:,0]],X[Fg[:,2]]-X[Fg[:,0]]); ar=np.linalg.norm(n,axis=1); nu=n/(ar[:,None]+1e-12)
B,isb=bnd(Fg); E=np.concatenate([Fg[:,[0,1]],Fg[:,[1,2]],Fg[:,[2,0]]]); nb=collections.defaultdict(set)
for a_,b_ in E: nb[a_].add(b_); nb[b_].add(a_)
ring=np.full(G,99); ring[isb]=0; cur=list(np.where(isb)[0])
for r in range(1,RING+1):
  nx=[]
  for v in cur:
    for w in nb[v]:
      if ring[w]==99: ring[w]=r; nx.append(w)
  cur=nx
core=(ring[Fg]>=RING).all(1); vn=np.zeros((G,3))
for j in range(3): np.add.at(vn,Fg[core][:,j],n[core])
for r in range(RING-1,-1,-1):
  for v in np.where(ring==r)[0]:
    q=[w for w in nb[v] if ring[w]>r]; q=q or [w for w in nb[v] if ring[w]==r and np.linalg.norm(vn[w])>0]
    if q: s_=sum(vn[w]/(np.linalg.norm(vn[w])+1e-12) for w in q); vn[v]=s_
vn/=np.linalg.norm(vn,axis=1)[:,None]+1e-12
ref=vn[Fg].sum(1); ref/=np.linalg.norm(ref,axis=1)[:,None]+1e-12; ang=np.degrees(np.arccos(np.clip((nu*ref).sum(1),-1,1)))
bad=(ang>THR)&(ring[Fg].min(1)<RING)&(ar>1e-7)
ek=np.sort(E,1); fi=np.tile(np.arange(len(Fg)),3); e2f=collections.defaultdict(list)
for (a_,b_),f_ in zip(map(tuple,ek),fi): e2f[(a_,b_)].append(f_)
keep=np.ones(len(F),bool); st=[f_ for f_ in np.where(bad)[0] if any(len(e2f[tuple(sorted((Fg[f_][j],Fg[f_][(j+1)%3])))])==1 for j in range(3))]
while st:
  f_=st.pop()
  if not keep[f_]: continue
  keep[f_]=False
  for j in range(3):
    for g_ in e2f[tuple(sorted((Fg[f_][j],Fg[f_][(j+1)%3])))]:
      if keep[g_] and bad[g_]: st.append(g_)
# 1-2) 남은 것: 이웃 면과 THR2도 넘게 접힌 가장자리 면을 뗀다(둘 다 가장자리 면이면 안쪽 법선과 더 어긋난 쪽). 가르마 앞 끝처럼 법선이 섞이는 곳
def unfold2():
  nn=np.cross(X[Fg[:,1]]-X[Fg[:,0]],X[Fg[:,2]]-X[Fg[:,0]]); aa=np.linalg.norm(nn,axis=1); nu=nn/(aa[:,None]+1e-12)
  for it in range(6):
    cnt=collections.Counter(); 
    for e_,fs in e2f.items(): cnt[e_]=sum(keep[f_] for f_ in fs)
    onb=lambda f_: keep[f_] and any(cnt[tuple(sorted((Fg[f_][j],Fg[f_][(j+1)%3])))]==1 for j in range(3))
    rm=set()
    for e_,fs in e2f.items():
      fs=[f_ for f_ in fs if keep[f_] and aa[f_]>1e-7]
      if len(fs)==2 and (nu[fs[0]]*nu[fs[1]]).sum()<np.cos(np.radians(THR2)):
        c=[f_ for f_ in fs if onb(f_)]
        if c: rm.add(max(c,key=lambda f_:ang[f_]))
    if not rm: break
    keep[list(rm)]=False
unfold2()
cut1=int((~keep).sum())
# 2) 끝 그림 자리를 불투명한 곳으로(끝의 투명한 가닥 끝 그림이 톱니·조각으로 보임)
UV2=UV.copy(); 
if VO>0: UV2[:,1]=np.maximum(UV2[:,1],VO)
# 3) 새 가장자리 고르게(가장자리 선을 따라서만). 뾰족한 모서리(가르마 앞 끝 등, 꺾임 CORN도 넘음)는 그대로 둔다
T=Fg[keep]; B,isb=bnd(T); B2=np.concatenate([B,B[:,::-1]]); dg=np.bincount(B2[:,0],minlength=G); deg=np.maximum(dg,1).astype(float); X0=X.copy()
bn=collections.defaultdict(list)
for a_,b_ in B2: bn[a_].append(b_)
mv=isb&(dg==2)
for v in np.where(mv)[0]:
  p,q=bn[v]; d1=X[p]-X[v]; d2=X[q]-X[v]; c=(d1@d2)/(np.linalg.norm(d1)*np.linalg.norm(d2)+1e-12)
  if c>-np.cos(np.radians(CORN)) and Vg[v]>VKEEP: mv[v]=False
lo=mv&(Vg<VLOW)   # 아래 끝 단은 더 많이(N2번)
for it in range(max(N,N2)):
  m_=mv if it<N else lo
  if it>=N2: m_=mv&~lo
  acc=np.zeros_like(X); np.add.at(acc,B2[:,0],X[B2[:,1]]); X[m_]+=K*(acc[m_]/deg[m_][:,None]-X[m_])
P2=P+(X-X0)[grp]
h['pos']=np.round(P2,5).ravel().tolist() if flat else np.round(P2,5).tolist(); h['idx']=F[keep].ravel().tolist()
h['uv']=np.round(UV2,5).ravel().tolist() if not isinstance(h['uv'][0],list) else np.round(UV2,5).tolist(); h.pop('n',None)
print('rim tris cut',cut1,'hem tris cut',int(hem.sum()),'edge verts',int(isb.sum()),'max move %.3f'%np.linalg.norm(X-X0,axis=1).max())
json.dump(d,open(out,'w'))
