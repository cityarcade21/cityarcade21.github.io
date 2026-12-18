# 케이 티셔츠를 예전처럼 한 덩어리로(2026-12-18 어려운 일 32, 케이 13이 넘김, 사용자 "케이 티셔츠 모양은 이전대로 한 덩어리가 되게").
# chars/kay/hero_game.json의 tee는 12-16 'K 가슴 F 반영'(b28b09cf) 뒤 가슴 둘을 따로 감싸 골이 파임. 가슴 크기(F)는 두고 티만 고침.
# python3 tools/kay_tee_onepiece.py <예전 모델(b28b09cf^의 hero_game.json)> <지금 모델> <출력> <방식> [값]
#   방식 smooth N : 예전 티 + (지금−예전 이동을 이웃끼리 N번 고르게 한 것) → 예전 모양 그대로 크기만 커짐
#   방식 hull B   : 지금 티 앞판에서 같은 높이(±B) 점들의 좌우 볼록 껍질까지 앞으로 밀어 골을 메움
#   방식 both N B : smooth 뒤 hull
import json,sys,numpy as np
old,new,out,mode=sys.argv[1:5];a=[float(x) for x in sys.argv[5:]]
Mo=json.load(open(old));M=json.load(open(new));g=lambda X:[m for m in X['meshes'] if m['name']=='tee'][0]
To,T=g(Mo),g(M);Po=np.array(To['pos'],float).reshape(-1,3);P=np.array(T['pos'],float).reshape(-1,3);I=np.array(T['idx']).reshape(-1,3)
key={};w=np.array([key.setdefault(tuple(np.round(p,3)),len(key)) for p in Po]);nw=len(key)   # 솔기에서 겹친 점은 한 점으로
E_=set()
for t in w[I]:
  for i in range(3):
    if t[i]!=t[(i+1)%3]:E_.add((t[i],t[(i+1)%3]));E_.add((t[(i+1)%3],t[i]))
E_=np.array(sorted(E_))
def smooth(D,n):
  Dw=np.zeros((nw,3));c=np.zeros(nw);np.add.at(Dw,w,D);np.add.at(c,w,1);Dw/=c[:,None];deg=np.bincount(E_[:,0],minlength=nw)[:,None]
  for _ in range(int(n)):
    S_=np.zeros((nw,3));np.add.at(S_,E_[:,0],Dw[E_[:,1]]);Dw=.5*Dw+.5*S_/np.maximum(deg,1)
  return Dw[w]
def hull(P,B):
  Q=P.copy();fr=np.where((P[:,2]>.6)&(P[:,1]>3.6)&(P[:,1]<5.9)&(np.abs(P[:,0])<1.5))[0]
  for i in fr:
    r=fr[np.abs(P[fr,1]-P[i,1])<B];p=sorted(map(tuple,P[r][:,[0,2]]));up=[]
    for x in p:
      while len(up)>1 and (up[-1][0]-up[-2][0])*(x[1]-up[-2][1])-(up[-1][1]-up[-2][1])*(x[0]-up[-2][0])>=0:up.pop()
      up.append(x)
    u=np.array(up);z=np.interp(P[i,0],u[:,0],u[:,1]);Q[i,2]=max(P[i,2],z)
  return Q
if mode in('smooth','both'):P=Po+smooth(P-Po,a[0])
if mode in('hull','both'):P=hull(P,a[-1])
# 법선 다시(솔기 점은 합쳐서)
N=np.zeros((nw,3));f=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]])
for k in range(3):np.add.at(N,w[I[:,k]],f)
N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
fl=isinstance(T['pos'][0],list);T['pos']=np.round(P,4).tolist() if fl else np.round(P,4).ravel().tolist()
if T.get('n'):T['n']=np.round(N[w],3).ravel().tolist()
json.dump(M,open(out,'w'),separators=(',',':'));print(mode,a,'옮긴 점',int((np.abs(P-np.array(g(json.load(open(new)))['pos'],float).reshape(-1,3)).max(1)>.005).sum()),'앞 끝 z %.2f'%P[:,2].max())
