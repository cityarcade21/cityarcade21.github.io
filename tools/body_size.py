#!/usr/bin/env python3
"""인물 몸 치수 표준 측정 도구 (2026-12-18 몸표준화1, 사용자 요청 "도구마다 수치가 달라 → 하나로 표준화").

쓰는 법:  python3 tools/body_size.py [인물id ...]        (없으면 표준 인물 전부)
          python3 tools/body_size.py --file <모델.json> [--skin <옷.json>] [--scale 1.0]
          --json 을 붙이면 기계용 JSON 한 줄씩

이 도구 하나만 쓴다(2026-12-18 사용자 "나머지 도구는 전체 폐기하고 표준만 남기세요": bess_size_fit·bess_bust_fit·bess_bust36·
bess38/mz·chk8·gap·mayparker/waist·body_std 초안을 지움, 예전 것은 git 기록 d271d79에 있음). 표준 치수표는 docs/body_sizes.md.
가슴 재는 법은 가슴 스킬(.claude/skills/bust-shape/SKILL.md)과 성형외과 기준 문서(.claude/skills/bust-shape/ideal.md)를 따름.

재는 법 (키 비교 사진 height_lineup 2026-12-18에서 쓴 방법을 다듬음, tools/body_std/README.md)
- 재료: 게임 모델 JSON의 쉬는 자세 점(pos). 1단위 = 10cm. 게임에서 키우거나 줄이는 배율(SCALE)을 곱함.
- 옷 밑 몸이 잘린 인물(케이·베스·세리나)은 맨몸 옷 파일(outfits/mh140.json, 하이힐 한 벌)의 skin(옷 밑을 메운 살)을
  몸(body)과 메모리에서 합쳐 잰다(임시 파일 없음). 둘레는 볼록 껍질이라 겹친 면은 상관없음.
  케이는 게임 몸 신발 속에 채운 발(body.feetIdx, tools/body_feet_fill.py)까지 합쳐 잰다(2026-12-18: 발 없이 재서 키가 157cm로 7cm 작게 나왔었음).
- 새 인물을 넣을 때는 이 표에 몸 파일과 skin 파일을 적고, 발·머리 끝이 다 있는지(가장 낮은 점이 발 공 뼈보다 아래인지) 확인.
- 팔: 팔·손 뼈 무게 합이 .3 넘는 점이 하나라도 있는 면은 뺌. |x|≥2.8 점도 뺌.
- 키 = 몸(body+skin) 가장 높은 점(정수리, 머리카락 제외) − 가장 낮은 점(발바닥, 신발 제외).
- 둘레 = 높이 y에서 자른 단면 점들의 볼록 껍질 둘레(줄자를 감은 길이).
  - 꼭지 = 피부 그림 자리(UV 0.4341,0.6979 / 0.3269,0.6979, 가슴 스킬 '재는 법'). 못 찾으면 가슴 덩어리의 가장 앞 점.
  - 가슴 = 두 꼭지 높이를 지나는 가로 둘레(줄자를 꼭지 위로 수평으로 감는 표준 방법)
  - 밑주름 = 꼭지 x의 세로 앞 윤곽에서, 꼭지 위·아래 11.5cm(키 157cm 기준, 키에 비례) 점을 이은 가슴벽 선보다
    8mm 넘게 나온 덩어리의 아래 끝(가슴 스킬 점검표 재는 법). 밑가슴 = 밑주름 높이 둘레(속옷 재는 법: 가슴 바로 밑)
  - 허리 = 58~66%에서 가장 가는 둘레
  - 엉덩이 = 샅(다리 갈라지는 곳) 5cm 위부터 허리 높이까지에서 가장 굵은 둘레.
    (예전 초안은 45~55%로 정해서, 다리가 긴 미도리는 샅 아래 두 허벅지를 감은 둘레를 엉덩이로 잡았음 → 고침)
- 몸무게 = 높이 5mm마다 자른 단면을 덩어리(팔·다리 따로)로 나눠 볼록 껍질 넓이를 더한 부피 × 1.0kg/L(살 밀도). 어림값(±5%).
- 성형외과 점검(ideal.md): 목 아래 패임(가운데선 앞면에서 쇄골과 목 사이 가장 들어간 곳)~꼭지, 꼭지 사이(정삼각형),
  꼭지 높이-위팔 가운데(팔을 내렸을 때), 꼭지 위:아래(45:55), 꼭지~밑주름, 앞으로 나온 정도, 가운데~안쪽 경계(골).
  ideal 값은 키 165cm 기준이라 키에 비례해 함께 적음.
- 인치 = cm / 2.54, 소수 1자리. 사용자에게는 반올림한 정수나 소수 1자리로 말함(CLAUDE.md: 둘레는 인치, 키는 cm).
"""
import json, math, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = os.path.join(ROOT, 'chars')

# 인물id: (모델 파일, 합칠 옷 파일(skin) 또는 None, 게임 배율, 이름, 메모)
PEOPLE = {
    # 케이: 발은 게임 몸에 채운 발(body.feetIdx, tools/body_feet_fill.py)을 씀
    'kay':     ('kay/hero_game.json',       ['kay/outfits/mh140.json'], 1.0, '케이', ''),
    'ember':   ('ember/bikini_game.json',   'ember/outfits/mh140.json', 1.0, '세리나', ''),
    'bess':    ('bess/longtee_game.json',   'bess/outfits/mh140.json', 1.0,  '베스', ''),
    'mayparker': ('mayparker/maybare_game.json', None,                     1.0,  '메이', ''),
    # 미도리: 모델 파일 자체가 배율 1(키는 이 도구로 확인, 2026-12-18 사용자 "배율 다 삭제")
    'midori':  ('midori/midori_game.json',  None,                      1.0, '미도리', ''),
    # 유진(2026-12-18 몸표준화4, 사용자 선택): 유진 브랜치(claude/eugene-1797587803 3125ca7) make_eugene.py N R16 + brow_shape.py로 만든 맨몸(얼굴 A·웨이브 보브). 2026-12-18 배포 0.551부터 이 파일이 댄스 게임 유진(확정 얼굴·목, 맨몸, 표정 굳힘 tools/eugene_face_bake.py). 유진 몸이 바뀌면 이 파일을 다시 만들어 넣을 것
    'eugene':   ('eugene/eugene_game.json',    None,                      1.0, '유진', ''),
}
ARM = ('upperarm', 'lowerarm', 'lowertwist', 'uppertwist', 'hand', 'finger', 'thumb', 'index', 'middle', 'ring', 'pinky')   # twist: 베스 팔 비틀림 뼈


def skins(skin):
    """skin 인자: None / 파일 / [파일 또는 (파일, 이 높이보다 낮은 면만)]"""
    if not skin:
        return []
    L = skin if isinstance(skin, list) else [skin]
    return [x if isinstance(x, tuple) else (x, None) for x in L]


def load(path, names, bn=None, ymax=None):
    """옷 파일에는 뼈 목록이 없어 몸 모델의 뼈 이름(bn)을 씀."""
    d = json.load(open(path))
    if 'bones' in d:
        bn = [b['name'] for b in d['bones']]
    T = []
    for m in d['meshes']:
        if m['name'] not in names:
            continue
        P, I, SI, SW = m['pos'], m['idx'] + m.get('feetIdx', []), m['skinIndex'], m['skinWeight']   # feetIdx: 신발 속에 채운 발(tools/body_feet_fill.py)
        V = [tuple(v) for v in P] if P and isinstance(P[0], list) else [tuple(P[3 * i:3 * i + 3]) for i in range(len(P) // 3)]
        arm = [sum(SW[4 * v + j] for j in range(4) if any(k in bn[SI[4 * v + j]] for k in ARM)) > .3 for v in range(len(V))]
        for i in range(0, len(I), 3):
            a, b, c = I[i:i + 3]
            if ymax is not None and max(V[a][1], V[b][1], V[c][1]) >= ymax:
                continue
            if not (arm[a] or arm[b] or arm[c]):
                T.append((V[a], V[b], V[c]))
    return T, bn


def hull_len(P):
    P = sorted(set(P))
    if len(P) < 3:
        return 0.0
    cr = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in P:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(P):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    h = lo[:-1] + up[:-1]
    return sum(math.dist(h[i], h[(i + 1) % len(h)]) for i in range(len(h)))


def cut(T, y):
    pts = []
    for tri in T:
        for a, b in ((tri[0], tri[1]), (tri[1], tri[2]), (tri[2], tri[0])):
            if (a[1] - y) * (b[1] - y) < 0:
                t = (y - a[1]) / (b[1] - a[1])
                pts.append((a[0] + t * (b[0] - a[0]), a[2] + t * (b[2] - a[2])))
    return [p for p in pts if abs(p[0]) < 2.8]


def crotch_y(T, y0, H):
    """샅 높이: 키 35~60% 사이에서 아래에서부터 올라가며, 단면이 x=0 근처(|x|<.15)에 점을 처음 가지는 높이."""
    n = 200
    for k in range(n + 1):
        y = y0 + H * (.35 + .25 * k / n)
        if any(abs(p[0]) < .15 for p in cut(T, y)):
            return y
    return y0 + H * .47


def tris_all(path, names, bn=None, arm=None, ymax=None):
    """몸무게용 면. arm=True 팔 면만, False 팔 뺀 면만."""
    d = json.load(open(path))
    bn = [b['name'] for b in d['bones']] if 'bones' in d else bn
    T = []
    for m in d['meshes']:
        if m['name'] not in names:
            continue
        P, I = m['pos'], m['idx']
        V = [tuple(v) for v in P] if P and isinstance(P[0], list) else [tuple(P[3 * i:3 * i + 3]) for i in range(len(P) // 3)]
        SI, SW = m['skinIndex'], m['skinWeight']
        A = [sum(SW[4 * v + j] for j in range(4) if any(q in bn[SI[4 * v + j]] for q in ARM)) > .5 for v in range(len(V))]
        T += [(V[I[i]], V[I[i + 1]], V[I[i + 2]]) for i in range(0, len(I), 3)
              if (arm is None or (A[I[i]] and A[I[i + 1]] and A[I[i + 2]]) == arm)
              and (ymax is None or max(V[I[i]][1], V[I[i + 1]][1], V[I[i + 2]][1]) < ymax)]
    return T


def nipples(paths):
    """UV로 꼭지 찾기: [(x,y,z) 왼, 오른] 또는 None."""
    out = []
    for t in ((0.4341, 0.6979), (0.3269, 0.6979)):
        best = None
        for path, name in paths:
            for m in json.load(open(path))['meshes']:
                if m['name'] != name or 'uv' not in m:
                    continue
                U, P = m['uv'], m['pos']
                U = U if isinstance(U[0], list) else [U[2 * i:2 * i + 2] for i in range(len(U) // 2)]
                P = P if isinstance(P[0], list) else [P[3 * i:3 * i + 3] for i in range(len(P) // 3)]
                for k, u in enumerate(U):
                    dd = (u[0] - t[0]) ** 2 + (u[1] - t[1]) ** 2
                    if dd < 1e-6 and (best is None or P[k][2] > best[2]):
                        best = tuple(P[k])
        out.append(best)
    return out if all(out) else None


def front_z(T, y, x0, w=.12):
    z = [p[1] for p in cut(T, y) if abs(p[0] - x0) < w]
    return max(z) if z else None


def clusters_area(pts, gap=.15):
    """단면 점을 덩어리로 나눠 볼록 껍질 넓이 합."""
    if len(pts) < 3:
        return 0.0
    pts = sorted(set(pts))
    par = list(range(len(pts)))
    def f(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    for a in range(len(pts)):
        for b in range(a + 1, len(pts)):
            if pts[b][0] - pts[a][0] > gap:
                break
            if math.dist(pts[a], pts[b]) < gap:
                par[f(a)] = f(b)
    G = {}
    for a in range(len(pts)):
        G.setdefault(f(a), []).append(pts[a])
    tot = 0.0
    for g in G.values():
        h = hull_pts(g)
        tot += abs(sum(h[i][0] * h[(i + 1) % len(h)][1] - h[(i + 1) % len(h)][0] * h[i][1] for i in range(len(h)))) / 2 if len(h) >= 3 else 0
    return tot


def hull_pts(P):
    P = sorted(set(P))
    if len(P) < 3:
        return P
    cr = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in P:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(P):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def measure(model, skin=None, scale=1.0, weight=True):
    T, bn = load(model, ('body',))
    SK = skins(skin)
    for f, ym in SK:
        T += load(f, ('skin',), bn, ym)[0]
    bones = {b['name']: b for b in json.load(open(model))['bones']}
    ys = [p[1] for t in T for p in t]
    y0, y1 = min(ys), max(ys)
    H = y1 - y0
    k = H / 15.74                      # 케이 키 기준 비율(모델 단위)
    girth = lambda y: hull_len(cut(T, y))
    rng = lambda a, b, n=60: [a + (b - a) * i / n for i in range(n + 1)]
    srcs = [(model, 'body')] + [(f, 'skin') for f, ym in SK if ym is None]
    N = nipples(srcs)
    if not N:   # 가슴 덩어리 가장 앞 점
        pts = [p for t in T for p in t if .3 < abs(p[0]) < 1.8 and y0 + .66 * H < p[1] < y0 + .8 * H]
        a = max((p for p in pts if p[0] > 0), key=lambda p: p[2]); b = max((p for p in pts if p[0] < 0), key=lambda p: p[2])
        N = [a, b]
    ny = (N[0][1] + N[1][1]) / 2
    nx = (abs(N[0][0]) + abs(N[1][0])) / 2
    nz = (N[0][2] + N[1][2]) / 2
    bust = girth(ny)
    # 밑주름·윗극: 꼭지 x 세로 앞 윤곽, 가슴벽 선(위·아래 11.5cm*k 점을 이음)보다 .08 넘게 나온 곳
    st = .025
    yy = [ny + i * st for i in range(int(-1.15 * k / st), int(1.15 * k / st) + 1)]
    zz = [front_z(T, y, nx) for y in yy]
    ok = [(y, z) for y, z in zip(yy, zz) if z is not None]
    (ya, za), (yb, zb) = ok[0], ok[-1]
    wall = lambda y: za + (zb - za) * (y - ya) / (yb - ya)
    on = [y for y, z in ok if z - wall(y) > .08]
    imf, top = min(on), max(on)
    under = girth(imf)
    waist = min((g, y) for g, y in ((girth(y), y) for y in rng(y0 + .58 * H, imf)) if g > 0)
    cy = crotch_y(T, y0, H)
    hip = max((girth(y), y) for y in rng(cy + .5 / scale, waist[1]))
    # 목 아래 패임: 가운데선 앞면, 쇄골 머리~목 뼈 머리+3cm 사이에서 z가 가장 작은 곳
    yc, yn = bones['clavicle_l']['head'][1], bones['neck_01']['head'][1] + .3 * k
    nc = min(((front_z(T, y, 0, .06), y) for y in rng(yc, yn, 40) if front_z(T, y, 0, .06) is not None))
    notch = (0.0, nc[1], nc[0])
    # 위팔 가운데(팔을 내렸을 때): 어깨 뼈 머리 높이 − 위팔 길이/2
    ua, la = bones['upperarm_l']['head'], bones['lowerarm_l']['head']
    arm_mid = ua[1] - math.dist(ua, la) / 2
    # 골: 꼭지 2cm 아래에서 가운데선~안쪽 경계(가운데보다 .5cm 넘게 나온 곳)
    yg = ny - .2 * k
    zs = [(x, front_z(T, yg, x, .03)) for x in [i * .02 for i in range(int(nx / .02) + 1)]]
    zs = [(x, z) for x, z in zs if z is not None]
    inner = next((x for x, z in zs if z - zs[0][1] > .05), nx)
    cm = lambda v: round(v * 10 * scale, 1)
    inch = lambda v: round(v * 10 * scale / 2.54, 1)
    r = {
        'height_cm': cm(H), 'bust_in': inch(bust), 'underbust_in': inch(under),
        'waist_in': inch(waist[0]), 'hip_in': inch(hip[0]),
        'bust_minus_under_cm': cm(bust - under),
        'ideal': {
            'notch_nipple_cm': cm(math.dist(notch, N[0])), 'nipple_nipple_cm': cm(math.dist(N[0], N[1])),
            'nipple_minus_armmid_cm': cm(ny - arm_mid),
            'upper_lower': '%d:%d' % (round(100 * (top - ny) / (top - imf)), round(100 * (ny - imf) / (top - imf))),
            'nipple_imf_cm': cm(ny - imf), 'projection_cm': cm(nz - wall(ny)),
            'midline_inner_cm': cm(inner),
            'ref_165': '목패임-꼭지·꼭지 사이 19~21cm, 꼭지-밑주름 5~7cm, 앞으로 약 6cm, 안쪽 경계 1.5~2cm, 위:아래 45:55, 꼭지≈위팔 가운데',
            'ref_scaled': '목패임-꼭지·꼭지 사이 %.1f~%.1fcm' % (19 * H * 10 * scale / 165, 21 * H * 10 * scale / 165),
        },
        'y': {'sole': round(y0, 3), 'top': round(y1, 3), 'nipple': round(ny, 3), 'imf': round(imf, 3),
              'waist': round(waist[1], 3), 'hip': round(hip[1], 3), 'crotch': round(cy, 3), 'notch': round(nc[1], 3)},
        'scale': scale,
        # 몸 맞춤 도구(body_fit.py)가 쓰는 자리 값(모델 단위): 꼭지 x·z, 꼭지 높이의 가슴벽 z
        'ideal_raw': {'top': round(top, 4)},
        'raw_in': {'bust': bust * 10 * scale / 2.54, 'under': under * 10 * scale / 2.54, 'waist': waist[0] * 10 * scale / 2.54, 'hip': hip[0] * 10 * scale / 2.54},
        'nip': [round(nx, 4), round(ny, 4), round(nz, 4)], 'wall_z': round(wall(ny), 4),
    }
    if weight:
        vol = 0.0
        for armp in (False, True):   # 팔과 몸통을 따로(팔이 몸통 껍질에 붙지 않게)
          TA = tris_all(model, ('body',), None, armp) + sum((tris_all(f, ('skin',), bn, armp, ym) for f, ym in SK), [])
          dy = .05
          y = y0 + dy / 2
          while y < y1:
            P = []
            for tri in TA:
                for a, b in ((tri[0], tri[1]), (tri[1], tri[2]), (tri[2], tri[0])):
                    if (a[1] - y) * (b[1] - y) < 0:
                        t = (y - a[1]) / (b[1] - a[1])
                        P.append((round(a[0] + t * (b[0] - a[0]), 4), round(a[2] + t * (b[2] - a[2]), 4)))
            vol += clusters_area(P, .45) * dy
            y += dy
        r['weight_kg'] = round(vol * scale ** 3, 1)   # 1단위³ = 1L
    return r


def main(a):
    js = '--json' in a
    a = [x for x in a if x != '--json']
    if '--file' in a:
        f = a[a.index('--file') + 1]
        s = a[a.index('--skin') + 1] if '--skin' in a else None
        sc = float(a[a.index('--scale') + 1]) if '--scale' in a else 1.0
        jobs = [(os.path.basename(f), f, s, sc, '', '')]
    else:
        ids = a or list(PEOPLE)
        jobs = []
        for i in ids:
            m, s, sc, nm, note = PEOPLE[i]
            jobs.append((i, os.path.join(C, m), [(os.path.join(C, x[0]), x[1]) if isinstance(x, tuple) else os.path.join(C, x) for x in skins(s)], sc, nm, note))
    for i, m, s, sc, nm, note in jobs:
        r = measure(m, s, sc)
        if js:
            print(json.dumps(dict(id=i, **r), ensure_ascii=False))
        else:
            q = r['ideal']
            print('%s(%s) 키 %.1fcm 몸무게 약 %skg  %.1f-%.1f-%.1f-%.1f인치(가슴-밑가슴-허리-엉덩이)  배율 %s %s' % (
                nm or i, i, r['height_cm'], r.get('weight_kg', '-'), r['bust_in'], r['underbust_in'], r['waist_in'], r['hip_in'], sc, note))
            print('   성형외과 점검: 목패임-꼭지 %.1fcm, 꼭지 사이 %.1fcm (%s), 꼭지-위팔가운데 %+.1fcm, 위:아래 %s, 꼭지-밑주름 %.1fcm, 앞으로 %.1fcm, 가운데-안쪽경계 %.1fcm' % (
                q['notch_nipple_cm'], q['nipple_nipple_cm'], q['ref_scaled'], q['nipple_minus_armmid_cm'], q['upper_lower'], q['nipple_imf_cm'], q['projection_cm'], q['midline_inner_cm']))


if __name__ == '__main__':
    main(sys.argv[1:])
