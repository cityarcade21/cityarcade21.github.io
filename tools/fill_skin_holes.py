# 옷 json의 살(skin) 조각에 난 작은 구멍 메우기(2026-12-15 댄스게임6: 세리나 속옷 mh23 가슴 끝 구멍)
# 경계 고리(점 MAXN개 이하)마다 가운데 점 하나를 더해 부채꼴로 막음. 새 점의 uv·뼈 무게는 고리 평균. 면 방향은 이웃 면을 따름
# 쓰는 법: python3 tools/fill_skin_holes.py chars/ember/outfits/mh23.json [MAXN=13]
import json,sys
from collections import defaultdict
fn=sys.argv[1];MAXN=int(sys.argv[2]) if len(sys.argv)>2 else 13
d=json.load(open(fn));m=[x for x in d['meshes'] if x['name']=='skin'][0]
P,UV,I,SI,SW=m['pos'],m['uv'],m['idx'],m['skinIndex'],m['skinWeight']
key={};wid=[key.setdefault(tuple(round(c,4) for c in p),len(key)) for p in P]
cnt=defaultdict(int);dirE={}
for t in range(0,len(I),3):
  f=I[t:t+3]
  for a,b in ((f[0],f[1]),(f[1],f[2]),(f[2],f[0])):
    k=tuple(sorted((wid[a],wid[b])));cnt[k]+=1;dirE[k]=(a,b)
bE=[dirE[k] for k,c in cnt.items() if c==1]
adj=defaultdict(list)
for a,b in bE:adj[wid[a]].append(wid[b]);adj[wid[b]].append(wid[a])
comp={};c=0
for s in adj:
  if s in comp:continue
  st=[s]
  while st:
    v=st.pop()
    if v in comp:continue
    comp[v]=c;st+=adj[v]
  c+=1
G=defaultdict(list)
for a,b in bE:G[comp[wid[a]]].append((a,b))
add=0
for g,es in G.items():
  vs=sorted({v for e in es for v in e})
  if len({wid[v] for v in vs})>MAXN:continue
  n=len(vs);ci=len(P)
  P.append([round(sum(P[v][k] for v in vs)/n,4) for k in range(3)]);UV.append([round(sum(UV[v][k] for v in vs)/n,6) for k in range(2)])
  acc=defaultdict(float)
  for v in vs:
    for j in range(4):acc[SI[4*v+j]]+=SW[4*v+j]/n
  top=sorted(acc.items(),key=lambda x:-x[1])[:4];s=sum(w for _,w in top);top+=[(0,0)]*(4-len(top))
  SI+= [b for b,_ in top];SW+=[round(w/s,4) for _,w in top]
  for a,b in es:I+=[b,a,ci]
  add+=1
json.dump(d,open(fn,'w'),separators=(',',':'))
print('메운 구멍',add)
