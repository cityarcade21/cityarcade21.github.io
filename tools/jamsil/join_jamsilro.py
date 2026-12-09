"""잠실로 지하차도 구간을 땅 위 길로 잇는다(2026-12-09 사용자 신고 "원래 길이 있는데 끊어져 있음").
build_osm_map.py가 tunnel=yes 길을 빼서 잠실로 양방향이 (-10,-271)~(139,-359) 약 170m 끊겨 막다른 길이 됐다.
그 사이엔 건물이 없으므로 한 방향 차로 둘(폭 7m)을 곧게 잇고, 그 구간을 가로지르는 지하차도 회차 고리(이름 없는 한 방향 6.5m)는 뺀다.
한 번만 돌리는 도구(이미 이었으면 멈춤). build_osm_map.py로 지도를 새로 만들면 다시 돌린다.
쓰는 법: python3 tools/jamsil/join_jamsilro.py cities/jamsil/map.js"""
import json,sys,math
P=sys.argv[1];s=open(P,encoding='utf-8').read();head,body=s.split('window.CITY_MAP=',1);D=json.loads(body.rstrip().rstrip(';'))
N=D['nodes'];E=D['edges']
def nid(x,z):
    best=min(range(len(N)//2),key=lambda i:math.hypot(N[2*i]-x*10,N[2*i+1]-z*10))
    assert math.hypot(N[2*best]-x*10,N[2*best+1]-z*10)<20,(x,z);return best
def has(a,b):return any({e[0],e[1]}=={a,b} for e in E)
W1,E1=nid(-10,-271),nid(139,-359)   # 서쪽으로 가는 차로: (139,-359) → (-10,-271)
W2,E2=nid(-7,-265),nid(143,-353)    # 동쪽으로 가는 차로: (-7,-265) → (143,-353)
if has(E1,W1) or has(W2,E2):print('이미 이어져 있음');sys.exit()
nm=D['names'].index('Jamsil-ro')
E.append([E1,W1,70,1,nm,1,1]);E.append([W2,E2,70,1,nm,1,1])
# 회차 고리: 양 끝이 (261,-429)·(259,-412)이고 x≈121까지 내려와 새 길과 겹친다
loop=[i for i,e in enumerate(E) if {e[0],e[1]}=={nid(261,-429),nid(259,-412)} and e[4]!=nm and len(e)>40]
print('loop removed',loop)
for i in sorted(loop,reverse=True):E.pop(i)
open(P,'w',encoding='utf-8').write(head+'window.CITY_MAP='+json.dumps(D,separators=(',',':'),ensure_ascii=False)+';\n')
print('joined Jamsil-ro, edges',len(E))
