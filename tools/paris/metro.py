"""파리 메트로 출구 (2026-12-03 사용자 승인: 역마다 2개씩, 시안 metro mock).

OSM railway=subway_entrance(출구)와 railway=station+station=subway(역)를 받아
출구를 가장 가까운 역(300m 안)에 묶고, 역마다 2개를 고른다:
  문화재(heritage) 기마르 입구가 있으면 그것 먼저, 그다음 그것과 가장 멀리 떨어진 출구.
결과는 cities/paris/extras.js 안 /*METRO*/ ... /*/METRO*/ 자리에 적는다.
  METRO={n:[역 이름...], e:[x,z,기마르(1/0),역 번호, ...]}  (x,z는 0.1m 게임 좌표, 북쪽 -z)

쓰는 법
  python3 tools/paris/metro.py              # OSM에서 받아서 (mail.ru 거울 서버, overpass-api.de는 작업 환경에서 끊김)
  python3 tools/paris/metro.py 받은파일.json  # 이미 받은 파일로
"""
import json, math, sys, subprocess, re

S, W, N, E = 48.8164, 2.2253, 48.9017, 2.4685
Q = ('[out:json][timeout:200];(node["railway"="subway_entrance"](%s,%s,%s,%s);'
     'node["railway"="station"]["station"="subway"](%s,%s,%s,%s););out body;') % ((S, W, N, E) * 2)
EX = 'cities/paris/extras.js'


def load():
    if len(sys.argv) > 1:
        return json.load(open(sys.argv[1]))
    out = subprocess.run(['curl', '-s', '-m', '280', '--data-urlencode', 'data=' + Q,
                          'https://maps.mail.ru/osm/tools/overpass/api/interpreter'], capture_output=True, text=True).stdout
    return json.loads(out)


def main():
    el = load()['elements']
    ent = [x for x in el if x['tags'].get('railway') == 'subway_entrance']
    sta = [x for x in el if x['tags'].get('railway') == 'station' and x['tags'].get('name')]
    s = open(EX, encoding='utf-8').read()
    lon0, lat0 = 2.3205, 48.864
    kx = 111320 * math.cos(math.radians(lat0)); ky = 110574
    g = lambda p: ((p['lon'] - lon0) * kx, -(p['lat'] - lat0) * ky)
    m = json.loads(re.search(r'"box":(\[[^\]]*\])', open('cities/paris/map.js', encoding='utf-8').read(200000)).group(1))
    box = [v / 10 for v in m]
    D = lambda a, b: math.hypot(a[0] - b[0], a[1] - b[1])
    SP = [g(t) for t in sta]
    grp = {}
    for x in ent:
        p = g(x)
        if not (box[0] <= p[0] <= box[2] and box[1] <= p[1] <= box[3]): continue
        i = min(range(len(sta)), key=lambda k: D(p, SP[k]))
        if D(p, SP[i]) > 300: continue
        grp.setdefault(i, []).append((p, 1 if x['tags'].get('heritage') else 0))
    names, out = [], []
    for i, v in sorted(grp.items(), key=lambda kv: sta[kv[0]]['tags']['name']):
        v.sort(key=lambda q: -q[1])
        pick = [v[0]]
        if len(v) > 1:
            pick.append(max(v[1:], key=lambda q: D(q[0], v[0][0])))
        k = len(names); names.append(sta[i]['tags']['name'])
        for p, h in pick:
            out += [round(p[0] * 10), round(p[1] * 10), h, k]
    data = '/*METRO*/const METRO=' + json.dumps({'n': names, 'e': out}, ensure_ascii=False, separators=(',', ':')) + ';/*/METRO*/'
    s = re.sub(r'/\*METRO\*/.*?/\*/METRO\*/', lambda _: data, s, flags=re.S)
    open(EX, 'w', encoding='utf-8').write(s)
    print('역', len(names), '출구', len(out) // 4, '기마르', sum(out[2::4]))


if __name__ == '__main__':
    main()
