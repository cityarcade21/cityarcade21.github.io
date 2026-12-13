# 케이 흰 비키니(2026-12-13 비키니2): 비키니 조각에서 따로 떨어진 작은 섬(삼각형 N개 미만, 옆구리 흰 점) 지우기. python3 bikini_island.py <입력.json> <저장.json> [N=40]
import json,sys,numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
T=json.load(open(sys.argv[1]));m=[x for x in T['meshes'] if x['name']=='bikini'][0]
p=np.array(m['pos'],float).reshape(-1,3);F=np.array(m['idx']).reshape(-1,3)
g=np.unique(p.round(3),axis=0,return_inverse=True)[1].ravel();n=g.max()+1;G=g[F]
e=np.concatenate([G[:,[0,1]],G[:,[1,2]]]);A=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(n,n))
k,lab=connected_components(A,directed=False);fl=lab[G[:,0]];cnt=np.bincount(fl,minlength=k)
keep=cnt[fl]>=int(sys.argv[3]) if len(sys.argv)>3 else cnt[fl]>=40
print('parts',k,'sizes',sorted(cnt)[::-1][:8],'dropped tris',int((~keep).sum()))
m['idx']=F[keep].ravel().tolist();json.dump(T,open(sys.argv[2],'w'),separators=(',',':'))
