# 미도리 머리 크기(2026-12-17 미도리9, 사용자 "머리가 너무 작고 목이 너무 길다" → 목·머리 함께 후보)
# python3 tools/midori_head.py <배율 k> <입력.json> <출력.json> <턱 밑 y> [이음 폭 0.35]
#  턱 밑 y(목 위 끝) 위의 몸 점은 받침점(0, 턱 밑 y, 머리뼈 z) 둘레로 k배, 그 아래 이음 폭 안은 부드럽게 섞음.
#  눈·눈썹·속눈썹·머리카락은 통째로 k배. 뼈: 받침점 위 뼈 head·tail도 k배(neck_01 끝 포함)
import json,sys,numpy as np
k=float(sys.argv[1]);src,out=sys.argv[2],sys.argv[3];yc=float(sys.argv[4]);bw=float(sys.argv[5]) if len(sys.argv)>5 else .35
import os
M=json.load(open(src));B={b['name']:b for b in M.get('bones',[])};C=np.array([0.,yc,float(os.environ['PZ']) if 'PZ' in os.environ else B['head']['head'][2]])   # 옷 파일(뼈 없음)은 PZ=몸 머리뼈 z
RIGID={'eyes','brows','lashes','hair'}
def w(y):t=np.clip((y-(yc-bw))/bw,0,1);return t*t*(3-2*t)
for m in M['meshes']:
  P=np.array(m['pos'],float);flat=P.ndim==1;P=P.reshape(-1,3)
  s=np.ones(len(P)) if m['name'] in RIGID else w(P[:,1])
  P=C+(P-C)*(1+(k-1)*s)[:,None]
  m['pos']=np.round(P,5).flatten().tolist() if flat else np.round(P,5).tolist()
for b in M.get('bones',[]):
  for key in ('head','tail'):
    v=np.array(b[key],float)
    if v[1]>=yc-1e-6:b[key]=np.round(C+(v-C)*k,5).tolist()
json.dump(M,open(out,'w'),separators=(',',':'))
