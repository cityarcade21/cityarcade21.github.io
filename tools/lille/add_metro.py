#!/usr/bin/env python3
"""릴 지하철 1호선(VAL)을 map.js에 넣는다(2026-12-09, 사용자 선택: 실제처럼 고가·땅 파인 길·지하 섞기).
사용: python3 tools/lille/add_metro.py rail.json cities/lille/map.js [campus.json]
- campus.json(있으면): Overpass `way["amenity"~"^(university|college)$"](같은 BOX); relation[...]; out body geom;` → map.js campus=[[x,z,...],...] (캠퍼스 건물 벽 = 회색 금속판)
- rail.json: Overpass `way["railway"~"^(subway|rail|light_rail)$"](50.600,3.114,50.636,3.158); out body geom;`
- OSM 'Ligne 1' 선로(차량기지 service=yard 빼고)를 이어 4 Cantons 역 쪽 끝에서 서쪽 끝까지 가장 짧은 길 하나를 고른다.
  두 방향 선로가 따로 그려져 있어도 게임에서는 가운데 선 하나로 두고 엔진(extras.js)이 양쪽 1.6m에 선로를 놓는다.
- map.js에 metro={p:[x,z,종류,...](0.1m, 종류 0 지상·1 고가·2 땅 파인 길·3 지하), st:[[이름,x,z],...]}를 넣는다.
"""
import json, math, heapq, re, sys
raw, mp = sys.argv[1], sys.argv[2]
js = open(mp).read()
D = json.loads(re.search(r'window\.CITY_MAP=(\{.*\});\s*$', js, re.S).group(1))
lon0, lat0 = D['origin']
kx = 111320*math.cos(math.radians(lat0)); ky = 110574
P = lambda lon, lat: ((lon-lon0)*kx, -(lat-lat0)*ky)
els = json.load(open(raw))['elements']
W = [e for e in els if e['type'] == 'way' and e['tags'].get('railway') == 'subway' and e['tags'].get('service') != 'yard' and e['tags'].get('name') == 'Ligne 1']
def kind(t):
    if t.get('tunnel'): return 3
    if t.get('bridge'): return 1
    if t.get('cutting'): return 2
    return 0
G = {}; XY = {}
for e in W:
    k = kind(e['tags'])
    for a, b, ga, gb in zip(e['nodes'], e['nodes'][1:], e['geometry'], e['geometry'][1:]):
        XY[a] = P(ga['lon'], ga['lat']); XY[b] = P(gb['lon'], gb['lat'])
        d = math.dist(XY[a], XY[b])
        G.setdefault(a, []).append((b, d, k)); G.setdefault(b, []).append((a, d, k))
# 시작: 4 Cantons 역에 가장 가까운 점, 끝: 가장 서쪽 점
st4 = P(3.13904, 50.60536)
s = min(XY, key=lambda n: math.dist(XY[n], st4))
t = min(XY, key=lambda n: XY[n][0])
dist = {s: 0}; prev = {}; q = [(0, s)]
while q:
    dd, n = heapq.heappop(q)
    if n == t: break
    if dd > dist[n]: continue
    for m, w, k in G[n]:
        if dd+w < dist.get(m, 1e18): dist[m] = dd+w; prev[m] = (n, k); heapq.heappush(q, (dd+w, m))
path = [t]; kinds = []
while path[-1] != s:
    n, k = prev[path[-1]]; kinds.append(k); path.append(n)
path.reverse(); kinds.reverse(); kinds.append(kinds[-1])
pts = []
for n, k in zip(path, kinds):
    x, z = XY[n]; pts += [round(x*10), round(z*10), k]
# 역(게임 안 이름 = 실제 역 이름, 지명)
STA = [('QUATRE CANTONS', 3.13904, 50.60536), ('CITE SCIENTIFIQUE', 3.14241, 50.6116), ('TRIOLO', 3.14067, 50.61687),
       ('HOTEL DE VILLE', 3.13085, 50.61911), ('PONT DE BOIS', 3.12801, 50.62427)]
st = [[nm, *[round(v*10) for v in P(lo, la)]] for nm, lo, la in STA]
D['metro'] = {'p': pts, 'st': st}
if len(sys.argv) > 3:
    camp = []
    for e in json.load(open(sys.argv[3]))['elements']:
        b = e.get('bounds')
        if not b or (b['maxlon']-b['minlon'])*kx*(b['maxlat']-b['minlat'])*ky < 20000: continue
        geos = [e['geometry']] if e['type'] == 'way' else [m['geometry'] for m in e.get('members', []) if m.get('role') == 'outer' and m.get('geometry')]
        for g in geos: camp.append([round(v*10) for q in g for v in P(q['lon'], q['lat'])])
    D['campus'] = camp; print('캠퍼스 고리', len(camp))
L = sum(math.dist(XY[a], XY[b]) for a, b in zip(path, path[1:]))
seg = {}
for a, b, k in zip(path, path[1:], kinds): seg[k] = seg.get(k, 0)+math.dist(XY[a], XY[b])
head = js[:js.index('window.CITY_MAP=')]
open(mp, 'w').write(head+'window.CITY_MAP='+json.dumps(D, separators=(',', ':'), ensure_ascii=False)+';\n')
print('선로 m', round(L), '점', len(path), '종류별 m', {['지상', '고가', '땅파인', '지하'][k]: round(v) for k, v in sorted(seg.items())})
