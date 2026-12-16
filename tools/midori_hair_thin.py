# 미도리 머리숱 줄이기(2026-12-17 미도리8, 사용자 "20% 빼자"): python3 tools/midori_hair_thin.py <입력> <출력> <뺄 비율> <누름(1=안 누름)>. 가닥 덩어리(면 60개 미만)를 머리 둘레 방향 순서로 고르게 뺌. 같은 머리 모델이면 같은 덩어리가 빠짐
import json,sys,numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
src,out,rm,pr=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
M=json.load(open(src));h=next(m for m in M['meshes'] if m['name']=='hair')
P=np.array(h['pos'],float).reshape(-1,3);I=np.array(h['idx']).reshape(-1,3);n=len(P)
r=np.r_[I[:,0],I[:,1],I[:,2]];c=np.r_[I[:,1],I[:,2],I[:,0]]
k,lab=connected_components(coo_matrix((np.ones(len(r)),(r,c)),shape=(n,n)),directed=False)
fl=lab[I[:,0]];sz=np.bincount(fl,minlength=k)
if rm>0:
  C=np.array([P[lab==i].mean(0) for i in range(k)])
  cand=[i for i in range(k) if sz[i]<60]   # 큰 덩어리(두피 덮개)는 남김
  az=np.arctan2(C[cand,0],C[cand,2]);order=[cand[j] for j in np.argsort(az)]
  nrm=int(round(len(order)*rm));step=len(order)/max(nrm,1)
  drop={order[int(j*step)] for j in range(nrm)}
  keep=~np.isin(fl,list(drop));I=I[keep]
  print('덩어리',len(cand),'중',len(drop),'뺌')
if pr<1:
  b=next(m for m in M['meshes'] if m['name']=='body');B=np.array(b['pos'],float).reshape(-1,3);B=B[B[:,1]>4]
  d,j=cKDTree(B).query(P);Q=B[j]
  P=Q+(P-Q)*np.where(d>.05,pr,1)[:,None]
h['pos']=np.round(P,5).flatten().tolist() if not isinstance(h['pos'][0],list) else np.round(P,5).tolist()
h['idx']=I.flatten().tolist();
for x in ('skinIndex','skinWeight'):pass
json.dump(M,open(out,'w'),separators=(',',':'))
