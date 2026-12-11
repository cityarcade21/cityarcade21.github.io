# 귀 아래쪽(귓불 쪽)만 원래 사람 귀 크기로 되돌리기: python3 -I earlow.py <뾰족 귀 m.json> <귀 조절 없는 m.json> <출력.json> [a=0.15] [b=0.45] [적용할 다른 모델]
# 귀를 키우면(ear-scale) 귀 아래쪽도 같이 커져 귀밑 턱 모서리에 살덩이처럼 튀어나온다. 귀 높이 t<a는 조절 없는 모양, t>b는 뾰족 귀 그대로, 사이는 부드럽게 섞는다.
# 두 모델은 ears/ 조절값만 다른 같은 cfg(귓불 lobe-decr는 둘 다 둠). 마지막 인자를 주면 그 차이를 꼭짓점 순서가 같은 다른 얼굴형 모델에 적용한다. eartip.py 앞에 쓴다.
import sys,json,numpy as np
A=json.load(open(sys.argv[1])); E=json.load(open(sys.argv[2])); dst=sys.argv[3]; a=float(sys.argv[4]) if len(sys.argv)>4 else .15; b=float(sys.argv[5]) if len(sys.argv)>5 else .45
bd=lambda M:[m for m in M['meshes'] if m['name']=='body'][0]
P=np.array(bd(A)['pos']).reshape(-1,3); Q=np.array(bd(E)['pos']).reshape(-1,3); d=Q-P; e=np.linalg.norm(d,axis=1)>1e-5
y0,y1=Q[e,1].min(),Q[e,1].max(); t=np.clip(((Q[:,1]-y0)/(y1-y0)-a)/(b-a),0,1); g=(1-t*t*(3-2*t))*e
if len(sys.argv)>6: A=json.load(open(sys.argv[6])); P=np.array(bd(A)['pos']).reshape(-1,3)
sh=np.array(bd(A)['pos']).shape; bd(A)['pos']=(P+d*g[:,None]).reshape(sh).tolist()
R=(P+d*g[:,None]); lo=e&(Q[:,1]<y0+0.12*(y1-y0)); A['_earlow']=[R[lo&(R[:,0]*sg>0)].mean(0).tolist() for sg in (1,-1)]  # 귓불 자리(jawsmooth.py가 씀)
json.dump(A,open(dst,'w')); print('ear verts',int(e.sum()),'restored',int((g>0.5).sum()))
