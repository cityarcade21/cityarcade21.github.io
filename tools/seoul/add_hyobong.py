# 서울 map.js에 효봉빌딩(강남대로65길 1, 지오다노 자리)을 넣는다. OSM 묶음 건물(relation 7718465)이라 지도 만들 때 빠졌다(2026-12-08 seoul3).
# 좌표 © OpenStreetMap contributors (ODbL), m 단위(원점 127.0276·37.49795, x 동쪽, z 남쪽). 높이 42m. 여러 번 돌려도 같다. 쓰는 법: python3 tools/seoul/add_hyobong.py cities/seoul/map.js
import json,sys
p=sys.argv[1];s=open(p,encoding='utf-8').read();i=s.index('window.CITY_MAP=')+len('window.CITY_MAP=');head=s[:i];j=s.rindex('}')+1;M=json.loads(s[i:j]);tail=s[j:]
B,C=M['bld'],M['bcode']
PTS=[(-167.1,-283.3),(-164.2,-275.7),(-161.3,-268.1),(-141.3,-275.7),(-147.1,-290.9)]
row=[420]+[round(v*10) for q in PTS for v in q]
if row in B:print('already');sys.exit()
def inside(pts,x,z):
  c=False
  for k in range(len(pts)):
    a,b=pts[k],pts[k-1]
    if (a[1]>z)!=(b[1]>z) and x<(b[0]-a[0])*(z-a[1])/(b[1]-a[1])+a[0]:c=not c
  return c
nx=sum(q[0] for q in PTS)/len(PTS);nz=sum(q[1] for q in PTS)/len(PTS);drop=[]
for k,r in enumerate(B):
  P=[(r[m]/10,r[m+1]/10) for m in range(1,len(r),2)];x=sum(q[0] for q in P)/len(P);z=sum(q[1] for q in P)/len(P)
  if inside(PTS,x,z) or inside(P,nx,nz):drop.append(k)
print('뺀 건물',drop,[B[k][0]/10 for k in drop],'bcode 예',sorted(set(C))[:8])
B=[r for k,r in enumerate(B) if k not in drop];C=[c for k,c in enumerate(C) if k not in drop]
B.append(row);C.append(0)
M['bld'],M['bcode']=B,C
open(p,'w',encoding='utf-8').write(head+json.dumps(M,ensure_ascii=False,separators=(',',':'))+tail);print('bld',len(B))
