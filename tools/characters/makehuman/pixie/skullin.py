# 뒤통수를 머리카락 안쪽으로 조금 넣기: python3 -I skullin.py <입력 m.json> <출력.json> [배율 0.95]
# 늘인 머리카락 틈으로 뒤통수 두피가 옅은 점처럼 비치는 것을 막는다. 눈높이 위·뒤쪽 몸 꼭짓점만 머리 가운데 쪽으로 부드럽게 당긴다(얼굴·목은 그대로).
import sys,json,numpy as np
src,dst=sys.argv[1],sys.argv[2]; k=float(sys.argv[3]) if len(sys.argv)>3 else 0.95
M=json.load(open(src)); ms={m['name']:m for m in M['meshes']}; hi=[b['name'] for b in M['bones']].index('head')
B=np.array(ms['body']['pos']); si=np.array(ms['body']['skinIndex']).reshape(-1,4); sw=np.array(ms['body']['skinWeight']).reshape(-1,4)
hw=(sw*(si==hi)).sum(1); ey=float(np.array(ms['eyes']['pos'])[:,1].mean()); H=B[hw>0.9]; top=H[:,1].max(); zc=(H[:,2].max()+H[:,2].min())/2
c=np.array([0,(ey+top)/2,zc]); ss=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
f=ss((B[:,1]-ey)/(0.35*(top-ey)))*ss((zc-B[:,2])/(0.5*(zc-H[:,2].min())))*(hw>0.5)
ms['body']['pos']=(B+(c-B)*((1-k)*f)[:,None]).tolist()
json.dump(M,open(dst,'w')); print('skull in',k,'verts',int((f>0.01).sum()))
