# 귀 아랫부분을 머리 쪽(안쪽)으로 넣기: python3 -I earin.py <뾰족 귀 m.json> <귀 조절 없는 m.json> <입력 m.json> <출력.json> <비율 0~1> [위 끝 높이 0.6]
# 앞의 두 모델(earlow.py와 같은 짝)로 귀 꼭짓점과 귀 높이 t를 구하고, 입력 모델의 귀 꼭짓점을 머리 옆면보다 바깥으로 나온 거리를 t=0에서 비율만큼 줄이고, t가 위 끝 높이에 이르면 그대로 둔다.
# earlow.py 뒤, eartip.py·jawsmooth.py 앞에 쓴다.
import sys,json,numpy as np
A=json.load(open(sys.argv[1])); E=json.load(open(sys.argv[2])); M=json.load(open(sys.argv[3])); dst=sys.argv[4]; amt=float(sys.argv[5]); top=float(sys.argv[6]) if len(sys.argv)>6 else .6
bd=lambda X:[m for m in X['meshes'] if m['name']=='body'][0]
P=np.array(bd(A)['pos']).reshape(-1,3); Q=np.array(bd(E)['pos']).reshape(-1,3); e=np.linalg.norm(Q-P,axis=1)>1e-5
b=bd(M); X=np.array(b['pos']).reshape(-1,3); hi=[x['name'] for x in M['bones']].index('head')
si=np.array(b['skinIndex']).reshape(-1,4); sw=np.array(b['skinWeight']).reshape(-1,4); H=X[(sw*(si==hi)).sum(1)>0.9]; hh=H[:,1].max()-H[:,1].min()
y0,y1=Q[e,1].min(),Q[e,1].max(); t=np.clip((Q[:,1]-y0)/(y1-y0)/top,0,1); g=(1-t*t*(3-2*t))*e
# 볼·턱 살은 그대로 두고 머리 옆면보다 바깥으로 나온 만큼만 줄인다(그냥 옮기면 볼이 패임). 옆면 기준 xr = 아래쪽 귀 꼭짓점 |x|의 하위 15%
lo=e&(t<1); ax=np.abs(X[:,0]); xr=np.percentile(ax[lo],15); out=np.maximum(ax-xr,0)
X[:,0]=np.sign(X[:,0])*(ax-out*np.clip(amt*g,0,1))
if '_earlow' in M: M['_earlow']=[[np.sign(c[0])*(abs(c[0])-max(abs(c[0])-xr,0)*min(amt,1)),c[1],c[2]] for c in M['_earlow']]
sh=np.array(b['pos']).shape; b['pos']=X.reshape(sh).tolist(); json.dump(M,open(dst,'w')); print('ear in',amt,'verts',int((g>0.05).sum()))
