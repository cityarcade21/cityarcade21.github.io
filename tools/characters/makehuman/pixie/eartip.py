# 귀 끝만 바깥으로 벌리기: python3 -I eartip.py <귀 벌림 0 m.json> <귀 벌림 w m.json> <출력.json> <세기 s> [시작 높이 t0=0.45] [적용할 다른 모델]
# 두 모델(ear-wing-incr만 다른 같은 cfg)의 차이 = 귀 전체가 벌어지는 움직임. 이것을 귀 아래쪽(t<t0)은 0, 끝으로 갈수록 s배로 부드럽게 곱해
# 마지막 인자를 주면 귀 움직임을 그 모델(꼭짓점 순서가 같은 다른 얼굴형)에 더한다.
# 귀뿌리는 그대로 두고 끝만 벌린다(전체를 벌리면 정면에서 얼굴이 가로로 넓어 보임). skullin·headscale·scale 전에 쓴다.
import sys,json,numpy as np
a,b,dst,s=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]); t0=float(sys.argv[5]) if len(sys.argv)>5 else 0.45
A=json.load(open(a)); Bm=json.load(open(b)); ma=[m for m in A['meshes'] if m['name']=='body'][0]; mb=[m for m in Bm['meshes'] if m['name']=='body'][0]
P=np.array(ma['pos']).reshape(-1,3); Q=np.array(mb['pos']).reshape(-1,3); d=Q-P; e=np.linalg.norm(d,axis=1)>1e-5
y0,y1=P[e,1].min(),P[e,1].max(); t=np.clip(((P[:,1]-y0)/(y1-y0)-t0)/(1-t0),0,1); g=t*t*(3-2*t)*s*e

if len(sys.argv)>6: A=json.load(open(sys.argv[6])); ma=[m for m in A['meshes'] if m['name']=='body'][0]; P=np.array(ma['pos']).reshape(-1,3)
sh=np.array(ma['pos']).shape; ma['pos']=(P+d*g[:,None]).reshape(sh).tolist()
json.dump(A,open(dst,'w')); print('ear verts',int(e.sum()),'moved',int((g>0.01).sum()),'max',float((np.linalg.norm(d,axis=1)*g).max()))
