# 게임 모델(json)의 옷 조각에 같은 자리 점끼리 평균한 법선 'n'을 넣음(그림 이음매에서 빛이 끊겨 세로줄처럼 보이는 것 없앰)
# python3 game_weld_normals.py <게임 모델.json> <조각 이름> [출력.json]   (2026-12-13 세리나 회색 비키니 엉덩이 가운데 선)
import json,sys,numpy as np
src,name=sys.argv[1],sys.argv[2];dst=sys.argv[3] if len(sys.argv)>3 else src
M=json.load(open(src));m=[x for x in M['meshes'] if x['name']==name][0]
P=np.array(m['pos'],float);I=np.array(m['idx']).reshape(-1,3)
_,inv=np.unique(np.round(P*500).astype(int),axis=0,return_inverse=True);inv=inv.ravel()
fn=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]])          # 넓이 무게 면 법선
acc=np.zeros((inv.max()+1,3))
for a in range(3):np.add.at(acc,inv[I[:,a]],fn)
N=acc[inv];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
m['n']=np.round(N,3).ravel().tolist()
json.dump(M,open(dst,'w'),separators=(',',':'));print(name,len(P),'점, 같은 자리 묶음',inv.max()+1)
