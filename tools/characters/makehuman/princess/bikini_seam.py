# 베스 비키니(2026-12-13): python3 bikini_seam.py <입력.json> <저장.json>
# 가운데 이음선(UV 경계)에서 벌어진 천 테두리 점을 짝지어 붙임 + 법선 평균
import json,sys,numpy as np
from scipy.spatial import cKDTree
src,dst=sys.argv[1:3]
T=json.load(open(src));m=[x for x in T['meshes'] if x['name']=='bikini'][0]
p=np.array(m['pos'],float);n=np.array(m['n'],float).reshape(-1,3);F=np.array(m['idx']).reshape(-1,3)
E=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1);u,c=np.unique(E,axis=0,return_counts=True);bd=np.unique(u[c==1])
cen=bd[np.abs(p[bd,0])<0.03];L=cen[p[cen,0]<=0];R=cen[p[cen,0]>0]
d,j=cKDTree(p[R]).query(p[L]);ok=d<0.03
for a,b in zip(L[ok],R[j[ok]]):
  mid=(p[a]+p[b])/2;mid[0]=0;p[a]=p[b]=mid;nn=n[a]+n[b];nn/=np.linalg.norm(nn)+1e-9;n[a]=n[b]=nn
print('welded',ok.sum(),'of',len(L),len(R))
m['pos']=p.round(4).tolist();m['n']=n.round(4).ravel().tolist();json.dump(T,open(dst,'w'),separators=(',',':'))
