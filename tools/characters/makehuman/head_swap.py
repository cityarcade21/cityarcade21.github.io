# 머리 면 옮기기(2026-12-15 댄스게임8 "세리나 표정 안어색개선"): 같은 인물 다른 게임 모델 몸에서 얼굴만 다르게 줄여져(눈꺼풀 점이 빠져)
# 눈이 다 안 감기는 몸에, 잘 된 모델의 얼굴 면을 옮겨 붙인다. 두 몸에서 같은 자리·같은 모양인 삼각형(공유 면)은 두고,
# 머리(y>YMIN) 안에서 다른 삼각형만 바꾼다. 경계는 공유 점이라 이음매가 생기지 않는다(열린 모서리 수를 전후로 찍어 확인).
# python3 -I head_swap.py <받을.json> <줄.json> [YMIN=6.8]
import json,sys
import numpy as np
dst,src=sys.argv[1],sys.argv[2];YMIN=float(sys.argv[3]) if len(sys.argv)>3 else 6.8
D=json.load(open(dst));S=json.load(open(src))
assert [b['name'] for b in D['bones']]==[b['name'] for b in S['bones']],'뼈 순서가 다름'
db=[m for m in D['meshes'] if m['name']=='body'][0];sb=[m for m in S['meshes'] if m['name']=='body'][0]
P=np.array(db['pos']);Q=np.array(sb['pos'])
hq=np.where(Q[:,1]>YMIN-.3)[0];hp=np.where(P[:,1]>YMIN-.3)[0]
UP=np.array(db['uv']);UQ=np.array(sb['uv'])
Dm=np.sqrt(((Q[hq][:,None]-P[hp][None])**2).sum(-1))+np.abs(UQ[hq][:,None]-UP[hp][None]).sum(-1)*10   # 자리와 uv가 모두 같아야 같은 점(uv 이음매 점은 자리가 같아도 따로)
mp={int(q):int(hp[j]) for q,j,d in zip(hq,Dm.argmin(1),Dm.min(1)) if d<1e-4}   # 줄 점 → 받을 점
T=lambda a:[tuple(a[i:i+3]) for i in range(0,len(a),3)]
dt=T(db['idx']);st=T(sb['idx'])
key=lambda t:frozenset(t)
dset={key(t) for t in dt}
def headT(t,PP):return any(PP[i][1]>YMIN for i in t)
shared=set()
for t in st:
  if all(i in mp for i in t) and key([mp[i] for i in t]) in dset: shared.add(key([mp[i] for i in t]))
# 바꿀 면: 머리 안 다른 면에서 시작해, 두 몸의 바꿀 면 테두리가 같아질 때까지 이웃 면(공유 면 포함)을 넓힌다 → 이음매에 구멍 없음
oid=lambda q:mp.get(q,('o',q))
Rb={n for n,t in enumerate(dt) if headT(t,P) and key(t) not in shared}
Ro={n for n,t in enumerate(st) if headT(t,Q) and not (all(i in mp for i in t) and key([mp[i] for i in t]) in shared)}
from collections import defaultdict
vb=defaultdict(set);vo=defaultdict(set)
for n,t in enumerate(dt):
  for i in t:vb[i].add(n)
for n,t in enumerate(st):
  for i in t:vo[oid(i)].add(n)
def bd(R,tris,f):
  c={}
  for n in R:
    t=[f(i) for i in tris[n]]
    for a,b in ((t[0],t[1]),(t[1],t[2]),(t[2],t[0])):k=frozenset((a,b));c[k]=c.get(k,0)+1
  return {k for k,v in c.items() if v==1}
OB=bd(range(len(dt)),dt,lambda i:i);OS=bd(range(len(st)),st,oid)   # 원래 열린 모서리(uv 이음매·잘린 곳)는 테두리로 안 셈
for it in range(200):
  B1=bd(Rb,dt,lambda i:i)-OB;B2=bd(Ro,st,oid)-OS;X=B1^B2
  if not X:break
  vs={v for e in X for v in e}
  for v in vs:
    Rb|=vb.get(v,set());Ro|=vo.get(v,set())
print('넓힘',it,'남은 다른 테두리',len(X))
rm=[dt[n] for n in Rb];add=[st[n] for n in Ro]
def openE(tris):
  c={}
  for t in tris:
    for a,b in ((t[0],t[1]),(t[1],t[2]),(t[2],t[0])):k=(min(a,b),max(a,b));c[k]=c.get(k,0)+1
  return sum(1 for v in c.values() if v==1)
e0=openE(dt)
# 새 점 붙이기
nv=len(db['pos']);new={}
def vid(q):
  global nv
  if q in mp:return mp[q]
  if q not in new:
    new[q]=nv;nv+=1
    db['pos'].append(sb['pos'][q]);db['uv'].append(sb['uv'][q]);db['n']+=sb['n'][3*q:3*q+3]
    db['skinIndex']+=sb['skinIndex'][4*q:4*q+4];db['skinWeight']+=sb['skinWeight'][4*q:4*q+4]
  return new[q]
rms={key(t) for t in rm}
out=[t for t in dt if key(t) not in rms]+[tuple(vid(i) for i in t) for t in add]
db['idx']=[i for t in out for i in t]
# 표정 unit: 바뀐 얼굴 점은 줄 모델 값으로
inv={}
for q,j in mp.items():inv[j]=q
for q,j in new.items():inv[j]=q
for k,u in sb['morph'].items():
  sd={i:u['d'][3*n:3*n+3] for n,i in enumerate(u['i'])}
  old=db['morph'].get(k,{'i':[],'d':[]});cur={i:old['d'][3*n:3*n+3] for n,i in enumerate(old['i'])}
  for j,q in inv.items():
    if P.shape[0]>j and P[j][1]<=YMIN-.3:continue
    if q in sd:cur[j]=sd[q]
    elif j in cur:del cur[j]
  ii=sorted(cur);db['morph'][k]={'i':ii,'d':[x for i in ii for x in cur[i]]}
print('공유 면',len(shared),'뺀 면',len(rm),'붙인 면',len(add),'새 점',len(new),'열린 모서리',e0,'→',openE(out))
json.dump(D,open(dst,'w'),separators=(',',':'))
