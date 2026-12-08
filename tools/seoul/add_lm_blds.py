# 서울 map.js에 OSM '묶음 건물(relation)'이라 지도 만들 때 빠진 명소 건물을 넣는다(2026-12-08, 시안 docs/mockups/seoul_gangnam4.html ②③ A안).
# 좌표는 OSM(© OpenStreetMap contributors, ODbL) 관계 8311183·8311184·8311185(서초사옥 3동), 7747040(신논현 벽돌 쌍둥이 탑)에서 받아 m 단위(원점 127.0276·37.49795, x 동쪽, z 남쪽)로 옮긴 것.
# bcode 새 번호: 4 서초사옥 유리 탑, 5 붉은 벽돌 탑, 6 벽돌 탑 사이 유리, 7 정원 구멍 탑(부띠크모나코 자리, 관계 19640833, 2026-12-08 시안 ④ A안). cities/seoul/extras.js CX.building이 이 번호로 모양을 그린다.
# 여러 번 돌려도 같다(이미 4·5·6이 있으면 아무것도 안 함). 쓰는 법: python3 tools/seoul/add_lm_blds.py cities/seoul/map.js
import json,math,sys
p=sys.argv[1];s=open(p,encoding='utf-8').read();i=s.index('window.CITY_MAP=')+len('window.CITY_MAP=');head=s[:i];j=s.rindex('}')+1;M=json.loads(s[i:j]);tail=s[j:]
B,C=M['bld'],M['bcode']
HAVE=set(C)
def rect(cx,cz,ux,uz,hl,hw):
  vx,vz=uz,-ux;return [(cx+ux*a*hl+vx*b*hw,cz+uz*a*hl+vz*b*hw) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
L=math.hypot(43,112)
NEW=[  # (높이 m, 번호, 꼭짓점 m)
 (200,4,rect(-62,152,43/L,112/L,40,22)),   # C동: 실제 바닥(약 120×45m, 아래층 포함)에서 탑 몸통만 80×44m
 (150,4,[(-125,241),(-99,231),(-104,215),(-101,214),(-106,199),(-155,217),(-150,231),(-144,247),(-143,251),(-124,244)]),   # B동
 (105,5,[(-340,-666),(-318,-674),(-296,-682),(-288,-662),(-303,-657),(-319,-651),(-333,-646)]),   # 벽돌 탑 남쪽
 (105,5,[(-327,-629),(-313,-634),(-297,-640),(-282,-645),(-275,-625),(-319,-609)]),   # 벽돌 탑 북쪽
]
NEW+=[(117,7,[(-299,43),(-250,27),(-233,57),(-282,83)])]   # 정원 구멍 탑: 실제 바깥 윤곽(구멍이 많아 조각 5개로 들어가 있던 것)을 네 꼭짓점으로
NEW=[n for n in NEW if n[1] not in HAVE]
if not NEW:print('already');sys.exit()
def cen(r):return sum(r[1::2])/len(r[1::2])/10,sum(r[2::2])/len(r[2::2])/10
def inside(pts,x,z):
  c=False
  for k in range(len(pts)):
    a,b=pts[k],pts[k-1]
    if (a[1]>z)!=(b[1]>z) and x<(b[0]-a[0])*(z-a[1])/(b[1]-a[1])+a[0]:c=not c
  return c
drop=set()
for h,code,pts in NEW:
  nx=sum(q[0] for q in pts)/len(pts);nz=sum(q[1] for q in pts)/len(pts)
  for k,r in enumerate(B):
    x,z=cen(r);P=[(r[m]/10,r[m+1]/10) for m in range(1,len(r),2)]
    if inside(pts,x,z) or inside(P,nx,nz):drop.add(k)
# 서초사옥 A동(지도에 150m로 이미 있음)과 벽돌 탑 사이 유리(지도 23층 조각)는 번호만 바꾼다
for k,r in enumerate(B):
  x,z=cen(r)
  if 4 in HAVE:continue
  if math.hypot(x+168,z-125)<12 and r[0]>=1400:C[k]=4;drop.discard(k);print('A동',k,r[0]/10)
  if math.hypot(x+308,z+646)<8:r[0]=1000;C[k]=6;drop.discard(k);print('유리 사이',k)
print('뺀 건물',sorted(drop),[B[k][0]/10 for k in sorted(drop)])
B=[r for k,r in enumerate(B) if k not in drop];C=[c for k,c in enumerate(C) if k not in drop]
for h,code,pts in NEW:B.append([h*10]+[round(v*10) for q in pts for v in q]);C.append(code)
M['bld'],M['bcode']=B,C
open(p,'w',encoding='utf-8').write(head+json.dumps(M,ensure_ascii=False,separators=(',',':'))+tail);print('bld',len(B))
