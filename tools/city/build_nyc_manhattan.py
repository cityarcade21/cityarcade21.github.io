#!/usr/bin/env python3
"""맨해튼 지도(cities/manhattan/map.js)를 NYC Open Data로 다시 만든다. (2026-12-09 어려운 일 12)

영역: 9번 애비뉴 ~ 이스트강 강변 도로(FDR), 38번가 ~ 62번가.
옛 지도(10번가~렉싱턴, 42~72번가)를 만든 도구가 저장소에 없어서, 옛 지도에서 변환식을 거꾸로 구해 새로 썼다.

자료 받기(작업 폴더 밖 임시 폴더 D에):
  W="within_box(the_geom,40.778,-74.002,40.736,-73.948)"
  curl -sLG https://data.cityofnewyork.us/resource/inkn-q76z.geojson --data-urlencode "\\$where=$W" --data-urlencode '$limit=50000' -o D/cl.geojson      # 도로 중심선(CSCL)
  curl -sLG https://data.cityofnewyork.us/resource/5zhs-2jue.geojson --data-urlencode "\\$where=$W" --data-urlencode '$limit=20000' \\
       --data-urlencode '$select=the_geom,height_roof,feature_code,name,bin' -o D/b0.geojson                                                            # 건물 윤곽
  curl -sLG https://data.cityofnewyork.us/resource/59xk-wagz.geojson --data-urlencode "\\$where=intersects(the_geom,'POLYGON((-73.985 40.734,-73.930 40.734,-73.930 40.778,-73.985 40.778,-73.985 40.734))')" -o D/shore.geojson   # 물가선
  git show 055d986:cities/manhattan/map.js > D/old_map.js      # 옛 지도(겹치는 곳의 건물·공원·광장을 그대로 옮긴다. 명소가 옛 건물에 붙어 있어서)

만들기:
  python3 tools/city/build_nyc_manhattan.py D [--out cities/manhattan/map.js] [--box x0,z0,x1,z1 (m, 시험용)] [--no-fdr]

좌표: 옛 지도와 똑같은 식. 반지름 6371km 구, 원점 (-73.9825, 40.7605), 28.91도 회전, (-67, +72)m 옮김, 북쪽 -z, 단위 0.1m.
      (옛 지도 교차점 346곳과 맞춰 보면 오차 6cm. 엔진 LL은 city.js geo.k로 같은 식을 쓴다)
"""
import sys, json, math, collections, argparse

LON0, LAT0, ROT, OFF = -73.9825, 40.7605, 28.91, (-67.0, 72.0)
KY = 6371000.0 * math.pi / 180
KX = KY * math.cos(LAT0 * math.pi / 180)
_t = -ROT * math.pi / 180
_c, _s = math.cos(_t), math.sin(_t)


def LL(lon, lat):
    x = (lon - LON0) * KX
    z = -(lat - LAT0) * KY
    return (x * _c - z * _s + OFF[0], x * _s + z * _c + OFF[1])


# 새 영역(m). 경계 도로 중심선: 서 9번 애비뉴, 북 62번가, 남 38번가. 동쪽은 강(도로 없음, 강변 도로 바깥)
BOX = [-703.4, -919.5, 1870.0, 1004.0]
VIEW_PAD = 110          # 경계 밖으로 보이기만 하는 길 토막 길이
BLD_PAD = 135           # 경계 밖 건물(보이기만)
DRIVE_TOL = 10          # 경계선에서 이만큼 안쪽이면 달리는 길
AVES = {'PARK AVE', 'AVE OF THE AMERICAS', 'MADISON AVE', '5 AVE', 'LEXINGTON AVE', '3 AVE', '2 AVE', '1 AVE', '7 AVE', '8 AVE',
        '9 AVE', '10 AVE', 'COLUMBUS AVE', 'AMSTERDAM AVE', 'CENTRAL PARK W', 'CENTRAL PARK S', 'YORK AVE', 'SUTTON PL', 'SUTTON PL S', 'FDR DRIVE'}
FDR_NAME = 'FDR DRIVE'
FDR_W = 20.0            # 강변 도로 폭(양방향)
FDR_LINKS = ['E 38 ST', 'E 42 ST', 'E 48 ST', 'E 53 ST', 'E 61 ST', 'E 62 ST']   # 강변 도로와 잇는 거리(실제 진출입로가 있는 곳)


def load_js(path):
    s = open(path, encoding='utf8').read()
    i = s.index('window.CITY_MAP=') + len('window.CITY_MAP=')
    return json.loads(s[i:].rstrip().rstrip(';'))


def lines_of(g):
    return g['coordinates'] if g['type'].startswith('Multi') else [g['coordinates']]


def clip_line(pts, R):
    """꺾은선을 네모 R=[x0,z0,x1,z1] 안쪽 토막들로 자른다."""
    out, cur = [], []
    ins = lambda p: R[0] <= p[0] <= R[2] and R[1] <= p[1] <= R[3]

    def cross(p, q):
        ts = []
        for k, c in ((0, R[0]), (0, R[2]), (1, R[1]), (1, R[3])):
            d = q[k] - p[k]
            if d == 0:
                continue
            t = (c - p[k]) / d
            if 0 < t < 1:
                o = 1 - k
                v = p[o] + (q[o] - p[o]) * t
                if R[o] - 1e-9 <= v <= R[o + 2] + 1e-9:
                    ts.append(t)
        return sorted(ts)
    for i in range(len(pts) - 1):
        p, q = pts[i], pts[i + 1]
        ts = cross(p, q)
        at = lambda t: (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
        if ins(p):
            if not cur:
                cur = [p]
            if ts:
                cur.append(at(ts[0])); out.append(cur); cur = []
                if len(ts) > 1:
                    cur = [at(ts[1])]
            else:
                cur.append(q)
                continue
        else:
            if len(ts) >= 2:
                out.append([at(ts[0]), at(ts[1])])
            elif len(ts) == 1:
                cur = [at(ts[0])]
        if cur and ins(q) and cur[-1] != q:
            cur.append(q)
    if len(cur) > 1:
        out.append(cur)
    return [c for c in out if len(c) > 1]


def clip_poly(pts, k, c, keep_ge):
    """다각형을 반평면(좌표 k가 c 이상/이하)으로 자른다."""
    out = []
    ins = lambda p: (p[k] >= c) if keep_ge else (p[k] <= c)
    n = len(pts)
    for i in range(n):
        p, q = pts[i], pts[(i + 1) % n]
        if ins(p):
            out.append(p)
        if ins(p) != ins(q):
            t = (c - p[k]) / (q[k] - p[k])
            out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
    return out


def in_poly(pts, x, z):
    r = False
    j = len(pts) - 1
    for i in range(len(pts)):
        a, b = pts[i], pts[j]
        if (a[1] > z) != (b[1] > z) and x < (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]) + a[0]:
            r = not r
        j = i
    return r


def dseg(p, a, b):
    vx, vz = b[0] - a[0], b[1] - a[1]
    L = vx * vx + vz * vz
    t = 0 if L == 0 else max(0, min(1, ((p[0] - a[0]) * vx + (p[1] - a[1]) * vz) / L))
    return math.hypot(p[0] - a[0] - vx * t, p[1] - a[1] - vz * t)


def simplify(pts, tol):
    """닫힌 윤곽에서 거의 일직선인 점을 뺀다."""
    out = list(pts)
    ch = True
    while ch and len(out) > 4:
        ch = False
        for i in range(len(out)):
            a, b, c = out[i - 1], out[i], out[(i + 1) % len(out)]
            if dseg(b, a, c) < tol:
                del out[i]; ch = True
                break
    return out


def rdp(pts, tol):
    if len(pts) < 3:
        return pts
    k, md = 0, 0
    for i in range(1, len(pts) - 1):
        d = dseg(pts[i], pts[0], pts[-1])
        if d > md:
            k, md = i, d
    if md <= tol:
        return [pts[0], pts[-1]]
    return rdp(pts[:k + 1], tol)[:-1] + rdp(pts[k:], tol)


def x_at(line, z):
    """z가 줄어드는(북쪽) 순서의 꺾은선에서 z일 때 x."""
    for i in range(len(line) - 1):
        a, b = line[i], line[i + 1]
        if (a[1] - z) * (b[1] - z) <= 0 and a[1] != b[1]:
            return a[0] + (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1])
    return line[0][0] if abs(line[0][1] - z) < abs(line[-1][1] - z) else line[-1][0]


UN_Z = (45, 786)        # 유엔 앞 1번 애비뉴를 다시 만드는 구간(z, 50번가~41번가)
QB_Z, QB_X1 = -720.0, 1468.0   # 퀸즈보로 다리 진입로 토막: 59~60번가 사이, 1번 애비뉴 앞까지
OUT_NEAR, OUT_TALL = 45, 400   # 경계 밖 건물: 45m 안(첫 줄)은 모두, 그 밖은 높이 40m 이상만 남긴다(보이기만 하는 건물 솎기)
key10 = lambda p: (round(p[0] * 10), round(p[1] * 10))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('data')
    ap.add_argument('--out', default='cities/manhattan/map.js')
    ap.add_argument('--box')
    ap.add_argument('--no-fdr', action='store_true')
    A = ap.parse_args()
    D = A.data
    box = [float(v) for v in A.box.split(',')] if A.box else BOX
    fdr_on = not A.no_fdr
    view = [box[0] - VIEW_PAD, box[1] - VIEW_PAD, box[2] + VIEW_PAD, box[3] + VIEW_PAD]
    old = load_js(D + '/old_map.js')
    OB = [v / 10 for v in old['box']]
    cl = json.load(open(D + '/cl.geojson'))['features']

    # ---------- 강변 도로(FDR) 중심선과 물가 ----------
    zs = [view[3] + 40 - 10 * i for i in range(int((view[3] - view[1] + 80) // 10) + 1)]
    fdr = None
    if fdr_on:
        # 본선(rw_type 2) 두 방향의 가운데를 10m마다 잡는다
        main_pts = collections.defaultdict(list)
        for f in cl:
            p = f['properties']
            if p['rw_type'] != '2' or 'ROOSEVELT' not in p['stname_label']:
                continue
            for ln in lines_of(f['geometry']):
                q = [LL(a, b) for a, b in ln]
                for i in range(len(q) - 1):
                    a, b = q[i], q[i + 1]
                    for z in zs:
                        if (a[1] - z) * (b[1] - z) <= 0 and a[1] != b[1]:
                            main_pts[z].append(a[0] + (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]))
        fx = {}
        for z in zs:
            v = [x for x in main_pts.get(z, []) if x > 1500]
            if v:
                fx[z] = (min(v) + max(v)) / 2
        zk = sorted(fx)
        for z in zs:                      # 빈 곳은 가까운 값으로
            if z not in fx:
                n = min(zk, key=lambda q: abs(q - z)); fx[z] = fx[n]
        fdr = {'mid': dict(fx)}

    # ---------- 건물 ----------
    def cen(pts):
        return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
    bview = [box[0] - BLD_PAD, box[1] - BLD_PAD, box[2] + BLD_PAD, box[3] + BLD_PAD]
    inr = lambda c, R: R[0] <= c[0] <= R[2] and R[1] <= c[1] <= R[3]
    OV = [OB[0] - 100, OB[1] - 100, OB[2] + 100, OB[3] + 100]      # 옛 지도가 건물을 빠짐없이 가진 범위
    blds = []       # (h, pts, 옛것?)
    for b in old['bld']:
        pts = [(b[i] / 10, b[i + 1] / 10) for i in range(1, len(b), 2)]
        c = cen(pts)
        if inr(c, OV) and inr(c, bview):
            blds.append((b[0], pts, 1))
    nold = len(blds)
    for f in json.load(open(D + '/b0.geojson'))['features']:
        pr = f['properties']
        try:
            h = float(pr.get('height_roof') or 0)
        except ValueError:
            h = 0
        if h <= 0 or pr.get('feature_code') not in ('2100', '2110', None):
            continue
        g = f['geometry']
        for poly in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]):
            pts = [LL(a, b) for a, b in poly[0]][:-1]
            if len(pts) < 3:
                continue
            c = cen(pts)
            if inr(c, OV) or not inr(c, bview):
                continue
            pts = simplify(pts, .15)
            blds.append((max(40, round(h * 3.048)), pts, 0))
    # 옛 건물과 겹치는 새 건물은 뺀다(범위 경계에 걸친 것)
    og = collections.defaultdict(list)
    for i in range(nold):
        c = cen(blds[i][1]); og[(int(c[0] // 60), int(c[1] // 60))].append(i)
    keep = blds[:nold]
    for b in blds[nold:]:
        c = cen(b[1]); hit = False
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                for k in og.get((int(c[0] // 60) + i, int(c[1] // 60) + j), []):
                    if in_poly(blds[k][1], c[0], c[1]) or in_poly(b[1], *cen(blds[k][1])):
                        hit = True
        if not hit:
            keep.append(b)
    blds = keep

    # ---------- 강변 도로를 건물 밖으로 밀고, 물가를 정한다 ----------
    water_east = None
    fdr_line = None
    if fdr_on:
        mid = fdr['mid']
        hw = FDR_W / 2
        # 본선 가운데보다 동쪽(강 쪽)에 중심이 있는 건물은 뺀다(부두·헬기장 등)
        def midx(z):
            zz = min(mid, key=lambda q: abs(q - z)); return mid[zz]
        blds = [b for b in blds if cen(b[1])[0] < midx(cen(b[1])[1]) - 4]
        need = dict(mid)
        for b in blds:
            x1 = max(p[0] for p in b[1]); za = min(p[1] for p in b[1]); zb = max(p[1] for p in b[1])
            if x1 < min(mid.values()) - 40:
                continue
            for z in mid:
                if za - 8 <= z <= zb + 8:
                    # 그 z 띠에서 건물의 동쪽 끝
                    xe = max((p[0] for p in b[1] if za <= p[1] <= zb), default=x1)
                    need[z] = max(need[z], xe + hw + 3.5)
        # 급하게 꺾이지 않게 다듬는다(10m에 최대 1.2m 옆으로, 밀어낸 값보다 서쪽으로는 안 감)
        zo = sorted(need, reverse=True)
        xs = [need[z] for z in zo]
        for _ in range(3):
            for i in range(1, len(xs)):
                xs[i] = max(xs[i], xs[i - 1] - 1.2)
            for i in range(len(xs) - 2, -1, -1):
                xs[i] = max(xs[i], xs[i + 1] - 1.2)
        fdr_line = rdp([(xs[i], zo[i]) for i in range(len(zo))], .35)      # 남→북
        # 물가: 실제 물가선과 (강변 도로 동쪽 끝 + 6m) 가운데 더 동쪽
        shore = collections.defaultdict(list)
        for f in json.load(open(D + '/shore.geojson'))['features']:
            for ln in lines_of(f['geometry']):
                q = [LL(a, b) for a, b in ln]
                if not any(1300 < p[0] < 2000 and view[1] - 300 < p[1] < view[3] + 300 for p in q):
                    continue
                for i in range(len(q) - 1):
                    a, b = q[i], q[i + 1]
                    for z in zo:
                        if (a[1] - z) * (b[1] - z) <= 0 and a[1] != b[1]:
                            x = a[0] + (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1])
                            if 1500 < x < 1990:
                                shore[z].append(x)
        sx = []
        for i, z in enumerate(zo):
            s = min(shore[z]) if shore.get(z) else xs[i] + hw + 6
            sx.append(max(s, xs[i] + hw + 6))
        sl = rdp([(sx[i], zo[i]) for i in range(len(zo))], .5)
        far = box[2] + 900
        water_east = [(sl[0][0], sl[0][1] + 300)] + sl + [(sl[-1][0], sl[-1][1] - 300), (far, sl[-1][1] - 300), (far, sl[0][1] + 300)]
        blds = [b for b in blds if not in_poly(water_east, *cen(b[1]))]

    # ---------- 길 ----------
    segs = []       # dict(pts, name, w, ow)
    wmed = collections.defaultdict(list)
    for f in cl:
        p = f['properties']
        if p['streetwidth']:
            wmed[p['stname_label']].append(float(p['streetwidth']))
    for f in cl:
        p = f['properties']
        nm = p['stname_label']
        if p['rw_type'] != '1':
            continue
        grade = p['from_level_code'] == '13' and p['to_level_code'] == '13'
        for ln in lines_of(f['geometry']):
            q = [LL(a, b) for a, b in ln]
            if not grade and not (nm == 'PARK AVE VIADUCT' and max(z for _, z in q) < 692):
                continue          # 땅 높이가 아닌 길(터널·고가)은 뺀다. 그랜드 센트럴을 도는 고가는 옛 지도처럼 둔다
            if fdr_on and 'ROOSEVELT' in nm:
                continue          # 강변 도로는 따로 만든다
            if fdr_on and nm in ('1 AVE', 'UNITED NATIONS PLZ') and all(UN_Z[0] < z < UN_Z[1] and x > 1440 for x, z in q):
                continue          # 유엔 앞 1번 애비뉴(41~51번가)는 지하차도 들머리 때문에 여러 갈래라, 아래에서 한 줄로 다시 만든다
            if nm in ('DRIVEWAY', 'ALLEY', 'CONNECTOR') and not inr(q[0], OB):
                continue
            if nm.endswith(' DR') or nm.startswith('CENTRAL PARK EXIT'):
                continue          # 센트럴 파크 안 찻길은 옛 지도처럼 공원 길(park)로만 둔다
            w = float(p['streetwidth']) if p['streetwidth'] else 30.0      # 폭이 비어 있는 토막(3번 애비뉴 57번가 갈라진 곳 등)은 9m
            td = p['trafdir']
            if td == 'TF':
                q = q[::-1]
            if fdr_on:            # 강변 도로 동쪽(물)으로 나간 토막은 버린다
                q2 = [pt for pt in q if pt[0] < x_at(fdr_line, pt[1]) - 1]
                if len(q2) < 2:
                    continue
                q = q2
            for part in clip_line(q, view):
                segs.append({'pts': part, 'name': nm, 'w': round(w * 3.048), 'ow': 0 if td == 'TW' else 1})

    if fdr_on:
        # 유엔 앞 1번 애비뉴: 남쪽 끝(41번가)과 북쪽 끝(51번가)을 곧게 잇고, 끊긴 거리 끝을 그 선에 붙인다
        ends = [s_['pts'][e] for s_ in segs if s_['name'] == '1 AVE' for e in (0, -1)]
        pS = min(ends, key=lambda p: math.hypot(p[0] - 1494, p[1] - UN_Z[1]))
        pN = min(ends, key=lambda p: math.hypot(p[0] - 1495, p[1] - UN_Z[0]))
        lx = lambda z: pS[0] + (pN[0] - pS[0]) * (z - pS[1]) / (pN[1] - pS[1])
        near = lambda p: pN[1] + 3 < p[1] < pS[1] - 3 and abs(p[0] - lx(p[1])) < 32
        for s_ in segs:               # 선 둘레(32m) 안의 중간 꺾임점은 버린다
            if s_['name'] != '1 AVE':
                s_['pts'] = [s_['pts'][0]] + [p for p in s_['pts'][1:-1] if not near(p)] + [s_['pts'][-1]]
        loose = [(s_, e) for s_ in segs for e in (0, -1) if s_['name'] != '1 AVE' and near(s_['pts'][e])]
        loose.sort(key=lambda t: -t[0]['pts'][t[1]][1])
        groups = []
        for s_, e in loose:
            z = s_['pts'][e][1]
            if groups and abs(groups[-1][0][0]['pts'][groups[-1][0][1]][1] - z) < 15:
                groups[-1].append((s_, e))
            else:
                groups.append([(s_, e)])
        cutz = []
        for g in groups:
            zc = sum(s_['pts'][e][1] for s_, e in g) / len(g)
            pt = (lx(zc), zc)
            for s_, e in g:
                s_['pts'] = ([pt] + s_['pts'][1:]) if e == 0 else (s_['pts'][:-1] + [pt])
            cutz.append(pt)
        segs = [s_ for s_ in segs if sum(math.hypot(s_['pts'][i + 1][0] - s_['pts'][i][0], s_['pts'][i + 1][1] - s_['pts'][i][1]) for i in range(len(s_['pts']) - 1)) > 1]
        chain = [pS] + cutz + [pN]
        for i in range(len(chain) - 1):
            segs.append({'pts': [chain[i], chain[i + 1]], 'name': '1 AVE', 'w': 213, 'ow': 1})
        print('1 AVE (UN) rebuilt, cross streets', len(cutz))
        # 퀸즈보로 다리 진입로: 2번 애비뉴에서 동쪽으로 뻗은 막힌 길 토막(달리지 못함, 들머리에 바리케이드). 다리 모양은 나중에 명소로
        for s_ in list(segs):
            if s_['name'] != '2 AVE':
                continue
            P = s_['pts']
            for i in range(len(P) - 1):
                a, b = P[i], P[i + 1]
                if (a[1] - QB_Z) * (b[1] - QB_Z) < 0:
                    m = (a[0] + (b[0] - a[0]) * (QB_Z - a[1]) / (b[1] - a[1]), QB_Z)
                    segs.remove(s_)
                    segs.append(dict(s_, pts=P[:i + 1] + [m])); segs.append(dict(s_, pts=[m] + P[i + 1:]))
                    segs.append({'pts': [m, (QB_X1, QB_Z)], 'name': 'QUEENSBORO BRIDGE', 'w': 180, 'ow': 0, 'exit': 1})
                    n0 = len(blds)
                    blds[:] = [b_ for b_ in blds if not any(m[0] + 8 < x < QB_X1 + 2 and abs(z - QB_Z) < 10.5 for x, z in b_[1] + [cen(b_[1])])]
                    print('queensboro stub from', [round(v, 1) for v in m], 'buildings removed', n0 - len(blds))
                    break
            else:
                continue
            break
    if fdr_on:
        # 강변 도로와 잇는 거리 끝의 짧은 막다른 가지(48번가 끝 15m)는 뺀다(이음 길과 겹쳐 꼬여 보임)
        cnt = collections.Counter(key10(s_['pts'][e]) for s_ in segs for e in (0, -1))
        seglen = lambda s_: sum(math.hypot(s_['pts'][i + 1][0] - s_['pts'][i][0], s_['pts'][i + 1][1] - s_['pts'][i][1]) for i in range(len(s_['pts']) - 1))
        segs = [s_ for s_ in segs if not (s_['name'] in FDR_LINKS and s_['pts'][0][0] > 1600 and seglen(s_) < 25 and min(cnt[key10(s_['pts'][0])], cnt[key10(s_['pts'][-1])]) == 1)]
    # 원본에 토막이 빠져 끊긴 곳(서 53번가 5~6번 애비뉴 사이 10m)을 잇는다: 같은 이름의 막다른 끝이 15m 안에서 마주 보면 붙인다
    endc = collections.Counter()
    for s in segs:
        endc[(round(s['pts'][0][0] * 10), round(s['pts'][0][1] * 10))] += 1; endc[(round(s['pts'][-1][0] * 10), round(s['pts'][-1][1] * 10))] += 1
    dead_ends = [(s, e) for s in segs for e in (0, -1) if endc[(round(s['pts'][e][0] * 10), round(s['pts'][e][1] * 10))] == 1]
    for i, (s, e) in enumerate(dead_ends):
        for t, f in dead_ends[i + 1:]:
            if s is t or s['name'] != t['name']:
                continue
            p, q = s['pts'][e], t['pts'][f]
            if 0 < math.hypot(p[0] - q[0], p[1] - q[1]) < 15:
                if e == -1:
                    s['pts'] = s['pts'] + [q]
                else:
                    s['pts'] = [q] + s['pts']
                print('gap joined', s['name'], [round(v, 1) for v in p + q])
                break
    # 강변 도로와 잇기: 거리의 동쪽 끝에서 곧게 뻗어 강변 도로에 닿는다
    if fdr_on:
        fl = clip_line(fdr_line, view)[0]
        cuts = []
        for nm in FDR_LINKS:
            best = None
            for s in segs:
                if s['name'] != nm:
                    continue
                for e in (0, -1):
                    pt = s['pts'][e]
                    if best is None or pt[0] > best[0]:
                        best = pt
            if not best:
                continue
            z = best[1]
            x = x_at(fl, z)
            ref = next(s for s in segs if s['name'] == nm)
            if x - best[0] > 1:
                segs.append({'pts': [best, (x, z)], 'name': nm, 'w': ref['w'], 'ow': 0})
            for s in segs:        # 1번 애비뉴 동쪽 토막은 양방향으로(강변 도로를 드나들 수 있게)
                if s['name'] == nm and min(pt[0] for pt in s['pts']) > 1480:
                    s['ow'] = 0
            cuts.append(z)
        # 강변 도로를 이음 자리에서 나눈다
        cuts = sorted(set(cuts), reverse=True)
        cur = [fl[0]]
        for i in range(1, len(fl)):
            a, b = fl[i - 1], fl[i]
            for z in [c for c in cuts if a[1] > c > b[1]]:
                m = (a[0] + (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]), z)
                cur.append(m)
                segs.append({'pts': cur, 'name': FDR_NAME, 'w': round(FDR_W * 10), 'ow': 0}); cur = [m]
            cur.append(b)
            if b[1] in cuts and i < len(fl) - 1:
                segs.append({'pts': cur, 'name': FDR_NAME, 'w': round(FDR_W * 10), 'ow': 0}); cur = [b]
        if len(cur) > 1:
            segs.append({'pts': cur, 'name': FDR_NAME, 'w': round(FDR_W * 10), 'ow': 0})

    # 교차점: 끝점을 0.1m로 맞춰 묶는다
    key = lambda p: (round(p[0] * 10), round(p[1] * 10))
    deg = collections.Counter()
    for s in segs:
        deg[key(s['pts'][0])] += 1; deg[key(s['pts'][-1])] += 1
    # 2갈래 점에서 이름·폭·통행이 같은 토막은 하나로 잇는다
    ch = True
    while ch:
        ch = False
        at = collections.defaultdict(list)
        for i, s in enumerate(segs):
            at[key(s['pts'][0])].append((i, 0)); at[key(s['pts'][-1])].append((i, 1))
        dead = set()
        for k, v in at.items():
            if len(v) != 2:
                continue
            (i, ei), (j, ej) = v
            if i == j or i in dead or j in dead:
                continue
            a, b = segs[i], segs[j]
            if (a['name'], a['w'], a['ow']) != (b['name'], b['w'], b['ow']):
                continue
            if a['ow'] and ei == ej:
                continue                      # 일방통행 방향이 서로 맞서면 잇지 않는다
            pa = a['pts'] if ei == 1 else a['pts'][::-1]
            pb = b['pts'] if ej == 0 else b['pts'][::-1]
            if a['ow'] and ei == 0:           # a가 k에서 시작하면 b→a 순서
                pa, pb = b['pts'], a['pts']
            a['pts'] = pa + pb[1:]
            dead.add(j); ch = True
        segs = [s for i, s in enumerate(segs) if i not in dead]

    names, nidx = [], {}
    def nm_i(n):
        if n not in nidx:
            nidx[n] = len(names); names.append(n)
        return nidx[n]
    nodes, nid = [], {}
    def node(p):
        k = key(p)
        if k not in nid:
            nid[k] = len(nodes); nodes.append(k)
        return nid[k]
    def in_box(p):
        if not (box[0] - DRIVE_TOL <= p[0] <= box[2] + DRIVE_TOL and box[1] - DRIVE_TOL <= p[1] <= box[3] + DRIVE_TOL):
            return False
        return True
    edges, exits = [], []
    for s in segs:
        pts = s['pts']
        if key(pts[0]) == key(pts[-1]) and len(pts) < 3:
            continue
        if s.get('exit'):
            exits.append(len(edges))
        a, b = node(pts[0]), node(pts[-1])
        nm = s['name']
        cls = 1 if nm == 'BROADWAY' else 0 if nm in AVES else 2
        drive = 1 if in_box(pts[0]) and in_box(pts[-1]) and not s.get('exit') else 0
        r = [a, b, s['w'], s['ow'], nm_i(nm), cls, drive]
        mid = rdp(pts, .25)[1:-1]
        for p in mid:
            r += [round(p[0] * 10), round(p[1] * 10)]
        edges.append(r)

    # ---------- 옛 지도에서 옮기는 것: 광장, 공원 길, 공원 경계, 연못 ----------
    on = old['names']
    plaza = []
    for p in old['plaza']:
        pts = [(p[i] / 10, p[i + 1] / 10) for i in range(2, len(p), 2)]
        if all(inr(q, box) for q in pts):
            plaza.append([p[0], nm_i(on[p[1]])] + p[2:])
    pz = view[1]                         # 공원은 보이는 북쪽 끝까지만
    park = []
    for p in old['park']:
        pts = [(p[i] / 10, p[i + 1] / 10) for i in range(2, len(p), 2)]
        for part in clip_line(pts, [-1e6, pz, 1e6, 1e6]):
            if sum(math.hypot(part[i + 1][0] - part[i][0], part[i + 1][1] - part[i][1]) for i in range(len(part) - 1)) < 3:
                continue
            r = [p[0], nm_i(on[p[1]])]
            for q in part:
                r += [round(q[0] * 10), round(q[1] * 10)]
            park.append(r)
    flat = lambda pts: [v for q in pts for v in (round(q[0] * 10), round(q[1] * 10))]
    pp = [(old['parkPoly'][i] / 10, old['parkPoly'][i + 1] / 10) for i in range(0, len(old['parkPoly']), 2)]
    parkPoly = flat(clip_poly(pp, 1, pz, True))
    water = []
    for w in old['water']:
        pts = [(w[i] / 10, w[i + 1] / 10) for i in range(0, len(w), 2)]
        pts = clip_poly(pts, 1, pz, True)
        if len(pts) > 2:
            water.append(flat(pts))
    if water_east:
        water.append(flat(water_east))

    # ---------- 경계 밖 건물 솎기 ----------
    def out_d(c):
        return max(box[0] - c[0], c[0] - box[2], box[1] - c[1], c[1] - box[3], 0)
    def area(pts):
        return abs(sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))) / 2
    n0 = len(blds)
    blds = [b for b in blds if out_d(cen(b[1])) == 0 or (out_d(cen(b[1])) <= OUT_NEAR and area(b[1]) >= 25) or b[0] >= OUT_TALL]
    print('outside buildings thinned', n0, '->', len(blds))

    # ---------- 경계 ----------
    def out_on(k, c, sg):          # 경계 도로의 바깥쪽 끝(중심선이 조금씩 어긋나므로 가장 바깥 것) + 0.8m
        v = [sg * (nodes[n][k] / 10 - c) + e[2] / 20 for e in edges if e[6] and abs(nodes[e[0]][k] / 10 - c) < DRIVE_TOL and abs(nodes[e[1]][k] / 10 - c) < DRIVE_TOL for n in e[:2]]
        return (max(v) + .8) if v else 0
    curb = [box[0] - out_on(0, box[0], -1), box[1] - out_on(1, box[1], -1), box[2] + out_on(0, box[2], 1), box[3] + out_on(1, box[3], 1)]
    out = {'origin': [0, 0], 'rot': ROT, 'box': [round(v * 10) for v in box], 'curb': [round(v * 10) for v in curb], 'names': names,
           'nodes': [v for n in nodes for v in n], 'edges': edges, 'plaza': plaza, 'park': park, 'parkPoly': parkPoly, 'water': water,
           'bld': [[b[0]] + flat(b[1]) for b in blds]}
    if exits:
        out['exits'] = exits       # 막힌 길 토막(엔진이 들머리에 바리케이드를 세운다)
    head = ('/* 맨해튼 실제 지도 (9번 애비뉴~이스트강 강변 도로, 38번가~62번가, 센트럴 파크 남쪽 끝 포함). '
            '출처: NYC Open Data (도로 중심선 CSCL, 건물 윤곽, 물가선). 좌표 단위 0.1m, 애비뉴가 세로가 되게 28.9도 돌림. '
            '만드는 법: tools/city/build_nyc_manhattan.py */\n')
    open(A.out, 'w', encoding='utf8').write(head + 'window.CITY_MAP=' + json.dumps(out, separators=(',', ':'), ensure_ascii=False) + ';\n')
    print('nodes', len(nodes), 'edges', len(edges), 'drive', sum(e[6] for e in edges), 'bld', len(blds), '(old kept', sum(b[2] for b in blds), ')',
          'park', len(park), 'water', len(water), 'plaza', len(plaza), 'box', out['box'], 'curb', out['curb'])
    if fdr_line:
        print('fdr pts', len(fdr_line), 'x', round(min(p[0] for p in fdr_line)), round(max(p[0] for p in fdr_line)))


if __name__ == '__main__':
    main()
