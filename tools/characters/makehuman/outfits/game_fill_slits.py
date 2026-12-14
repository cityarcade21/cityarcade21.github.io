# 게임 옷 조각의 이음매에 난 아주 작은 구멍(점 3~5개짜리 열린 고리)을 면으로 메움(2026-12-13 세리나비키니5: 후디·오프숄더 니트 등 가운데 가는 검은 틈)
#  원인: 면 수를 줄일 때 이음매 한쪽에만 점이 남아(T자 이음), 서 있을 때는 붙어 보여도 춤출 때 벌어짐
# python3 game_fill_slits.py <chars/kay/outfits/옷.json> <조각> [최대 점 수=5]
import json,sys,numpy as np
from collections import defaultdict,Counter
src,name=sys.argv[1:3];MX=int(sys.argv[3]) if len(sys.argv)>3 else 5
M=json.load(open(src));m=[x for x in M['meshes'] if x['name']==name][0];P=np.array(m['pos'],float);U=np.array(m['uv'],float);I=np.array(m['idx']).reshape(-1,3)
g=defaultdict(list)
for i,p in enumerate(P):g[tuple(np.round(p,3))].append(i)
rep=np.array([g[tuple(np.round(p,3))][0] for p in P]);c=Counter()
for f in rep[I]:
  for a,b in((0,1),(1,2),(2,0)):c[tuple(sorted((int(f[a]),int(f[b]))))]+=1
adj=defaultdict(set)
for (a,b),k in c.items():
  if k==1:adj[a].add(b);adj[b].add(a)
seen=set();add=[]
for s in list(adj):
  if s in seen:continue
  comp=[];st=[s]
  while st:
    x=st.pop()
    if x in seen:continue
    seen.add(x);comp.append(x);st.extend(adj[x]-seen)
  if not(3<=len(comp)<=MX) or any(len(adj[x])!=2 for x in comp):continue
  L=[comp[0]];
  while len(L)<len(comp):L.append(next(x for x in adj[L[-1]] if x not in L))
  best=None                                   # 고리 점마다 같은 자리 점 가운데 그림판 같은 쪽(u 0 또는 1 가까운 쪽) 것을 고름
  for t in (0.,1.):
    pk=[min(g[tuple(np.round(P[x],3))],key=lambda i:abs(U[i,0]-t)) for x in L];sc=sum(abs(U[i,0]-t) for i in pk)
    if best is None or sc<best[0]:best=(sc,pk)
  pk=best[1]
  for k in range(1,len(pk)-1):add.append([pk[0],pk[k],pk[k+1]])
m['idx']=I.reshape(-1).tolist()+[int(v) for t in add for v in t];json.dump(M,open(src,'w'),separators=(',',':'));print(name,'메운 면',len(add))
