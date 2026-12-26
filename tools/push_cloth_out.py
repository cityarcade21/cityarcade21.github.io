# 옷 점을 살 바깥으로 밀기(2026-12-15 댄스게임6: 세리나 속옷 mh23은 면이 224개뿐이라 춤출 때 매끈한 살이 납작한 면을 뚫고 나옴)
# 옷 점마다 가까운 살(옷에 딸린 skin) 점 4개의 법선 쪽으로, 살과의 거리가 MIN보다 작으면 MIN까지 + ADD 더 밂
# 쓰는 법: python3 tools/push_cloth_out.py chars/ember/outfits/mh23.json mh23 [MIN=.12] [ADD=.03]
import json,sys,numpy as np
from scipy.spatial import cKDTree
fo,cn=sys.argv[1:3];MIN=float(sys.argv[3]) if len(sys.argv)>3 else .12;ADD=float(sys.argv[4]) if len(sys.argv)>4 else .03
O=json.load(open(fo));C=[m for m in O['meshes'] if m['name']==cn][0];K=[m for m in O['meshes'] if m['name']=='skin'][0]
S=np.array(K['pos']);F=np.array(K['idx']).reshape(-1,3);fn=np.cross(S[F[:,1]]-S[F[:,0]],S[F[:,2]]-S[F[:,0]]);N=np.zeros_like(S)
for j in range(3):np.add.at(N,F[:,j],fn)
N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
P=np.array(C['pos']);d,i=cKDTree(S).query(P,k=4);n=N[i].mean(1);n/=np.linalg.norm(n,axis=1)[:,None]+1e-9
sd=((P[:,None]-S[i])*N[i]).sum(2).mean(1);mv=np.maximum(0,MIN-sd)+ADD;P=P+n*mv[:,None]
C['pos']=np.round(P,4).tolist();C.pop('n',None)
json.dump(O,open(fo,'w'),separators=(',',':'));print('밂 평균',mv.mean().round(3),'최대',mv.max().round(3))
