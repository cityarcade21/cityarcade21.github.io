"""서울 공원 윤곽 목록 만들기 (cities/seoul/extras.js의 PARKS에 붙여 넣는다)
쓰기: python3 tools/seoul/park_list.py 받은파일.json   (fetch_osm.sh로 받은 OSM 자료)
- OSM leisure=park 중 게임 범위 안(가운데 점 기준), 넓이 1000㎡ 이상
- 좌표는 map.js와 같은 0.1m 정수(원점 강남역 사거리, 북쪽 -z)
- 출력 한 줄: [이름(영어), 넓이㎡, x0,z0,x1,z1,...]"""
import json, math, sys

LON0, LAT0 = 127.0276, 37.49795
KX, KY = 111320 * math.cos(LAT0 * math.pi / 180), 110574
W, S, E, N = 127.0205, 37.4895, 127.0375, 37.5065
EN = {'역삼공원': 'YEOKSAM PARK', '명달공원': 'MYEONGDAL PARK', '용허리근린공원': 'YONGHEORI PARK', '누리숲 어린이공원': 'NURISUP PARK',
      '역삼개나리공원': 'GAENARI PARK', '고무래어린이공원': 'GOMURAE PARK', '으뜸어린이공원': 'EUTTEUM PARK'}

d = json.load(open(sys.argv[1], encoding='utf-8'))
out = []
for e in d['elements']:
    t = e.get('tags', {})
    if e['type'] != 'way' or t.get('leisure') != 'park':
        continue
    g = [(p['lon'], p['lat']) for p in e.get('geometry') or []]
    if len(g) < 4:
        continue
    cx, cy = sum(p[0] for p in g) / len(g), sum(p[1] for p in g) / len(g)
    if not (W < cx < E and S < cy < N):
        continue
    pts = [((lon - LON0) * KX, -(lat - LAT0) * KY) for lon, lat in g]
    if pts[0] == pts[-1]:
        pts = pts[:-1]
    a = abs(sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))) / 2
    if a < 1000:
        continue
    nm = t.get('name:en') or EN.get(t.get('name', ''), 'PARK')
    out.append([nm.upper(), round(a)] + [v for p in pts for v in (round(p[0] * 10), round(p[1] * 10))])
out.sort(key=lambda r: -r[1])
for r in out:
    print(json.dumps(r, ensure_ascii=False, separators=(',', ':')) + ',')
