"""카트만두 OSM 자료 거르기: 사원·사당 건물을 높이 0.6m 받침으로 낮추고(엔진이 상자로 세우면 안 되므로) 그 자리·윤곽을 extras.js에 적는다.
extras.js가 그 자리에 층층 지붕 탑(파고다)·스투파·작은 사당을 손으로 만든 모양으로 세운다.
또 카테심부 스투파(스리가 광장, OSM에 이름이 없음) 자리를 근처 가장 넓은 빈 땅으로 잡는다.
사용(받기 -> 거르기 -> 만들기 -> 하늘):
  BOX=27.698,85.298,27.722,85.324 bash tools/city/fetch_osm.sh /tmp/ktm_raw.json
  python3 tools/kathmandu/filter_osm.py /tmp/ktm_raw.json /tmp/ktm_f.json cities/kathmandu/extras.js
  python3 tools/city/build_osm_city.py /tmp/ktm_f.json cities/kathmandu --box 85.300,27.700,85.322,27.720 --origin 85.3115,27.7100 --names name:en,name
  python3 tools/nature/build_nature.py cities/kathmandu --hz-only --hz-km 35
  python3 tools/kathmandu/himal.py cities/kathmandu
"""
import json, sys, math, re
src, dst, extras = sys.argv[1], sys.argv[2], sys.argv[3]
d = json.load(open(src))
BOX = (85.300, 27.700, 85.322, 27.720)
kx, ky = 111320 * math.cos(math.radians(27.71)), 110574

def ring(e): return [(q['lon'], q['lat']) for q in e.get('geometry', [])]
def area(p):
    s = 0
    for (a, b), (c, dd) in zip(p, p[1:] + p[:1]): s += a * dd - c * b
    return abs(s) / 2 * kx * ky
def cen(p): return (sum(x for x, _ in p) / len(p), sum(y for _, y in p) / len(p))

temples, out = [], []
for e in d['elements']:
    t = e.get('tags', {})
    if e['type'] == 'way' and 'building' in t and e.get('geometry'):
        rel = t.get('religion')
        isT = t['building'] in ('temple', 'shrine', 'religious') or (t.get('amenity') == 'place_of_worship' and rel in ('hindu', 'buddhist', None))
        p = ring(e)
        if isT and len(p) >= 4:
            a = area(p); c = cen(p)
            nm = t.get('name:en') or t.get('name') or ''
            if a <= 800 or 'Taleju' in nm:
                stupa = t.get('man_made') == 'stupa' or re.search(r'stupa|chorten|chaitya', nm, re.I)
                kind = 's' if stupa else ('c' if a < 22 else 'p')   # s 스투파, c 작은 사당, p 층층 지붕 탑
                tiers = 3 if a > 300 or 'Taleju' in nm else 2 if a > 70 else 1
                if BOX[0] - .002 < c[0] < BOX[2] + .002 and BOX[1] - .002 < c[1] < BOX[3] + .002:
                    temples.append({'k': kind, 't': tiers, 'p': [[round(x, 6), round(y, 6)] for x, y in p[:-1]], 'n': nm[:40]})
                # 지도에는 낮은 받침(0.6m)으로 남긴다: 엔진의 차·걷기 충돌이 그대로 걸리고, 그 위에 extras.js가 탑을 세운다
                e['tags'] = {'building': 'yes', 'height': '0.6'}
    out.append(e)

# 카테심부 스투파: 스리가 광장 근처(85.3099,27.7087) 60m 안에서 건물에서 가장 먼 빈 땅
bl = []
for e in out:
    t = e.get('tags', {})
    if e['type'] == 'way' and 'building' in t and e.get('geometry'):
        p = ring(e); c = cen(p)
        if abs(c[0] - 85.3099) < .0012 and abs(c[1] - 27.7087) < .0012: bl.append([((x - 85.3099) * kx, (y - 27.7087) * ky) for x, y in p])
def inside(P, x, z):
    c = False
    for i in range(len(P)):
        a, b = P[i], P[i - 1]
        if (a[1] > z) != (b[1] > z) and x < (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]) + a[0]: c = not c
    return c
def segd(x, z, a, b):
    dx, dz = b[0] - a[0], b[1] - a[1]; L = dx * dx + dz * dz or 1
    t = max(0, min(1, ((x - a[0]) * dx + (z - a[1]) * dz) / L)); return math.hypot(x - a[0] - t * dx, z - a[1] - t * dz)
best = (0, 0, 0)
for i in range(-30, 31):
    for j in range(-30, 31):
        x, z = i * 2, j * 2
        if math.hypot(x, z) > 60 or any(inside(P, x, z) for P in bl): continue
        dm = min((segd(x, z, P[k - 1], P[k]) for P in bl for k in range(len(P))), default=99)
        if dm > best[0]: best = (dm, x, z)
r = max(3, min(8, best[0] - 2.5))
temples.append({'k': 's', 't': 1, 'c': [round(85.3099 + best[1] / kx, 6), round(27.7087 + best[2] / ky, 6)], 'r': round(r, 1), 'n': 'Kathesimbhu'})
print('빈 땅 반경 m', round(best[0], 1), '스투파 반지름', round(r, 1))

d['elements'] = out
json.dump(d, open(dst, 'w'))
js = open(extras).read()
blk = '/*TEMPLES*/' + json.dumps(temples, ensure_ascii=False, separators=(',', ':')) + '/*END*/'
js = re.sub(r'/\*TEMPLES\*/.*?/\*END\*/', lambda m: blk, js, flags=re.S)
open(extras, 'w').write(js)
from collections import Counter
print('사원', len(temples), Counter(x['k'] for x in temples), '층', Counter(x['t'] for x in temples))
