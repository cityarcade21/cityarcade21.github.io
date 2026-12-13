# 머리카락 관자놀이 매듭·단 펴기(2026-12-13 어려운 일 18): 케이 단발 껍질은 양쪽 관자놀이 모서리(이마선이 옆 판으로 꺾이는 곳)에
# 면이 심하게 꺾여 뭉친 매듭이 있고, 거기서 뒤로 가로 주름(윗겹과 옆 판 사이 단)이 이어진다. 얼굴 가까운 샷(xc·cu)에서 겹 끝이 갈라진 조각처럼 보였다.
# 90도 넘게 꺾인 모서리가 가장 빽빽한 곳을 좌우에서 하나씩 찾고(매듭), 거기서 이어진 꺾인 모서리(주름)까지 둘레 R 안의 점을 고르게 편다.
# 열린 가장자리 점은 가장자리 선을 따라서만 편다. 면·무게·그림 자리는 그대로.
# python3 hair_unfold.py <in.json> <out.json>   환경 변수 R(0.14) N(20) K(0.5) LINK(0.13)
import json,sys,os
import numpy as np
inp,out=sys.argv[1:3]; R=float(os.environ.get('R',0.14)); N=int(os.environ.get('N',20)); K=float(os.environ.get('K',0.5)); LINK=float(os.environ.get('LINK',0.13))
d=json.load(open(inp)); h=[m for m in d['meshes'] if m['name']=='hair'][0]
flat=not isinstance(h['pos'][0],list); P=np.array(h['pos'],float).reshape(-1,3); F=np.array(h['idx']).reshape(-1,3)
key=np.round(P*1e4).astype(np.int64); _,grp=np.unique(key,axis=0,return_inverse=True); grp=grp.ravel(); G=grp.max()+1
X=np.zeros((G,3)); X[grp]=P; X0=X.copy(); Fg=grp[F]; Fg=Fg[(Fg[:,0]!=Fg[:,1])&(Fg[:,1]!=Fg[:,2])&(Fg[:,0]!=Fg[:,2])]
T=X[Fg]; n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-12
E=np.concatenate([Fg[:,[0,1]],Fg[:,[1,2]],Fg[:,[2,0]]]); fi=np.tile(np.arange(len(Fg)),3)
k=np.sort(E,1); o=np.lexsort((k[:,1],k[:,0])); k=k[o]; fi=fi[o]; same=(k[1:]==k[:-1]).all(1)
ed=k[:-1][same]; sharp=(n[fi[:-1][same]]*n[fi[1:][same]]).sum(1)<0; mid=((X[ed[:,0]]+X[ed[:,1]])/2)[sharp]
u,c=np.unique(k,axis=0,return_counts=True); A=np.concatenate([u,u[:,::-1]]); B=u[c==1]; B2=np.concatenate([B,B[:,::-1]]); isb=np.zeros(G,bool); isb[B.ravel()]=True
deg=np.bincount(A[:,0],minlength=G).astype(float); degb=np.maximum(np.bincount(B2[:,0],minlength=G),1).astype(float)
reg=np.zeros(G,bool); info=[]
for sgn in (-1,1):
  q=mid[mid[:,0]*sgn>0.15]
  if len(q)<8: continue
  D=np.linalg.norm(q[:,None]-q[None],axis=2); cnt=(D<0.06).sum(1); s=int(cnt.argmax())
  if cnt[s]<8: continue          # 매듭 없음(다른 머리 모양)
  inn=np.zeros(len(q),bool); inn[s]=True
  while True:                    # 매듭에서 이어진 꺾인 모서리
    add=(~inn)&(D[:,inn].min(1)<LINK)&(abs(q[:,1]-q[s,1])<0.12)   # 같은 높이의 가로 주름만(얼굴 둘레 말린 단은 빼고)
    if not add.any(): break
    inn|=add
  qq=q[inn]; reg|=(np.linalg.norm(X[:,None]-qq[None],axis=2).min(1)<R); info.append((np.round(q[s],2).tolist(),int(inn.sum())))
w=np.zeros(G); w[reg]=1.0
for it in range(N):
  acc=np.zeros_like(X); np.add.at(acc,A[:,0],X[A[:,1]]); L=acc/deg[:,None]-X
  accb=np.zeros_like(X); np.add.at(accb,B2[:,0],X[B2[:,1]]); Lb=accb/degb[:,None]-X
  m=reg&~isb; X[m]+=K*L[m]; mb=reg&isb; X[mb]+=K*Lb[mb]
P2=P+(X-X0)[grp]; h['pos']=np.round(P2,5).ravel().tolist() if flat else np.round(P2,5).tolist(); h.pop('n',None)
print('knots',info,'moved verts',int(reg.sum()),'max move %.3f'%np.linalg.norm(X-X0,axis=1).max())
json.dump(d,open(out,'w'))
