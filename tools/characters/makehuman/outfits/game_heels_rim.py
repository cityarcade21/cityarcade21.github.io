# 게임 옷 하이힐 윗단(발 넣는 구멍 가장자리) 톱니 펴기(2026-12-08 K 의상 17).
# game_heels_trim.py로 삼각형을 잘라 낸 뒤 가장자리가 들쭉날쭉해진 것을, 가장자리 고리를 따라 다듬는다.
# python3 game_heels_rim.py 옷.json [반복 10] [안쪽 줄도 다듬기 1]
import json,sys,numpy as np
from collections import Counter,defaultdict
p=sys.argv[1];IT=int(sys.argv[2]) if len(sys.argv)>2 else 10;RING2=int(sys.argv[3]) if len(sys.argv)>3 else 1
O=json.load(open(p));m=next(x for x in O['meshes'] if x['name']=='heels')
P=np.array(m['pos'],float).reshape(-1,3);I=np.array(m['idx']).reshape(-1,3)
_,G=np.unique(np.round(P,4),axis=0,return_inverse=True);G=G.ravel();ng=G.max()+1
Q=np.zeros((ng,3));Q[G]=P;T=G[I]
E=Counter()
for t in T:
  for a,b in ((t[0],t[1]),(t[1],t[2]),(t[2],t[0])):E[tuple(sorted((a,b)))]+=1
nb=defaultdict(set)
for (a,b),c in E.items():
  if c==1:nb[a].add(b);nb[b].add(a)
bv=[v for v in nb if len(nb[v])==2]
print('가장자리 점',len(nb),'고리 점',len(bv))
# 가장자리 바로 안쪽 점(한 줄)
adj=defaultdict(set)
for t in T:
  for a in t:
    for b in t:
      if a!=b:adj[a].add(b)
ring2=set(u for v in nb for u in adj[v] if u not in nb) if RING2 else set()
Q0=Q.copy()
for k in range(IT):
  for lam in (0.5,-0.52):
    N=Q.copy()
    for v in bv:N[v]=Q[v]+lam*(Q[list(nb[v])].mean(0)-Q[v])
    Q=N
# 안쪽 줄은 가장자리가 움직인 만큼 절반 따라가게
if ring2:
  d=Q-Q0
  for u in ring2:
    vs=[v for v in adj[u] if v in nb]
    if vs:Q[u]=Q0[u]+0.5*d[vs].mean(0)
print('가장 많이 움직인 거리',float(np.abs(Q-Q0).max()))
P=Q[G];m['pos']=[round(v,5) for v in P.ravel().tolist()]
json.dump(O,open(p,'w'),separators=(',',':'))
