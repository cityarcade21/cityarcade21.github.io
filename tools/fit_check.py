# 옷이 몸에 맞는지 숫자로 점검(2026-12-17 어려운 일 27, 사용자 "옷이 안 맞는데 체크 못 하고 있음")
# python3 tools/fit_check.py <몸 모델.json> <옷.json> …   선 자세 기준. 옷 점마다 가장 가까운 살까지 거리(살 법선 쪽 +, 살 속 -)
#  뚫림 = 살 속으로 들어간 옷 점 비율(-0.01 아래), 뜸 = 살에서 0.6 넘게 뜬 점 비율(치마 밑단은 원래 뜸), 무게 차이 = 옷 점 무게와 가까운 살 무게의 차이(크면 팔 들 때 옷이 살과 따로 놂)
import json,sys,numpy as np
from scipy.spatial import cKDTree
B=json.load(open(sys.argv[1]));nb=len(B['bones']);b=next(m for m in B['meshes'] if m['name']=='body')
P=np.array(b['pos'],float).reshape(-1,3);F=np.array(b['idx']).reshape(-1,3)
N=np.zeros_like(P);fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
for k in range(3):np.add.at(N,F[:,k],fn)
N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;T=cKDTree(P)
def wm(m,n):
  SI=np.array(m['skinIndex']).reshape(n,-1);SW=np.array(m['skinWeight'],float).reshape(n,-1);W=np.zeros((n,nb))
  for k in range(SI.shape[1]):np.add.at(W,(np.arange(n),SI[:,k]),SW[:,k])
  return W
WB=wm(b,len(P))
for f in sys.argv[2:]:
  O=json.load(open(f))
  for m in O['meshes']:
    if m['name'] in('heels','shoes','skin') or 'skinIndex' not in m:continue
    C=np.array(m['pos'],float).reshape(-1,3);d,i=T.query(C);s=((C-P[i])*N[i]).sum(1);W=wm(m,len(C));dw=np.abs(W-WB[i]).sum(1)/2
    near=d<0.5
    print(f.split('/')[-1].ljust(18),m['name'].ljust(10),'점',len(C),'뚫림 %4.1f%%'%(100*(s<-0.01).mean()),'가장 깊이 %.2f'%s.min(),'뜸 %4.1f%%'%(100*(d>0.6).mean()),'무게 차이(살 가까운 점) 평균 %.2f 큰 점 %4.1f%%'%(dw[near].mean(),100*(dw[near]>0.4).mean()))
