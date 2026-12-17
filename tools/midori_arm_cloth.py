# 미도리 팔 굵기를 옷에 옮기기(2026-12-17 어려운 일 27): 옷을 제 반지름 비율로 키우면 재킷 소매가 풍선처럼 부풂 →
# 살이 움직인 양(새 몸 - 옛 몸)을 가까운 살 점 4개에서 받아 그만큼만 옮김(위팔 무게가 있는 점만).
# python3 tools/midori_arm_cloth.py <옛 몸.json> <새 몸.json> <옷.json> …   (그 자리에서 고침)
import json,sys,numpy as np
from scipy.spatial import cKDTree
A=json.load(open(sys.argv[1]));Bn=json.load(open(sys.argv[2]));nb=[b['name'] for b in A['bones']]
P0=np.array(next(m for m in A['meshes'] if m['name']=='body')['pos'],float).reshape(-1,3)
P1=np.array(next(m for m in Bn['meshes'] if m['name']=='body')['pos'],float).reshape(-1,3);D=P1-P0
mv=np.linalg.norm(D,axis=1)>1e-5;T=cKDTree(P0);ids=[i for i,n in enumerate(nb) if n.startswith('upperarm_')]
for f in sys.argv[3:]:
  M=json.load(open(f));tot=0
  for m in M['meshes']:
    if 'skinIndex' not in m:continue
    flat=not isinstance(m['pos'][0],list);P=np.array(m['pos'],float).reshape(-1,3)
    SI=np.array(m['skinIndex']).reshape(-1,4);SW=np.array(m['skinWeight'],float).reshape(-1,4);w=(SW*np.isin(SI,ids)).sum(1)
    d,i=T.query(P,k=4);k=1/(d+1e-4);k/=k.sum(1,keepdims=True);dd=(D[i]*k[:,:,None]).sum(1)*np.clip(w*3,0,1)[:,None]
    if np.abs(dd).max()<1e-5:continue
    tot+=int((np.linalg.norm(dd,axis=1)>1e-4).sum());P=np.round(P+dd,5);m['pos']=P.ravel().tolist() if flat else P.tolist()
  json.dump(M,open(f,'w'),separators=(',',':'));print(f.split('/')[-1],tot)
