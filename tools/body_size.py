#!/usr/bin/env python3
"""인물 몸 치수 표준 측정 도구 (2026-12-18 몸표준화1, 사용자 요청 "도구마다 수치가 달라 → 하나로 표준화").

쓰는 법:  python3 tools/body_size.py [인물id ...]        (없으면 표준 인물 전부)
          python3 tools/body_size.py --file <모델.json> [--skin <옷.json>] [--scale 1.0]
          --json 을 붙이면 기계용 JSON 한 줄씩

이 도구가 표준이다. 다른 도구(bess_size_fit.py, bess_bust36.py, may 치수 등)가 낸 수치와 다르면 이 값을 쓴다.
표준 치수표는 docs/body_sizes.md.

재는 법 (키 비교 사진 height_lineup 2026-12-18에서 쓴 방법을 다듬음, tools/body_std/README.md)
- 재료: 게임 모델 JSON의 쉬는 자세 점(pos). 1단위 = 10cm. 게임에서 키우거나 줄이는 배율(SCALE)을 곱함.
- 옷 밑 몸이 잘린 인물(케이·베스·세리나)은 맨몸 옷 파일(outfits/mh140.json, 하이힐 한 벌)의 skin(옷 밑을 메운 살)을
  몸(body)과 메모리에서 합쳐 잰다(임시 파일 없음). 둘레는 볼록 껍질이라 겹친 면은 상관없음.
- 팔: 팔·손 뼈 무게 합이 .3 넘는 점이 하나라도 있는 면은 뺌. |x|≥2.8 점도 뺌.
- 키 = 몸(body+skin) 가장 높은 점(정수리, 머리카락 제외) − 가장 낮은 점(발바닥, 신발 제외).
- 둘레 = 높이 y에서 자른 단면 점들의 볼록 껍질 둘레(줄자를 감은 길이).
  - 가슴 = 키의 68~77% 높이에서 가장 굵은 둘레
  - 밑가슴 = 가슴 높이에서 9cm 아래 둘레
  - 허리 = 58~66%에서 가장 가는 둘레
  - 엉덩이 = 샅(다리 갈라지는 곳) 5cm 위부터 허리 높이까지에서 가장 굵은 둘레.
    (예전 초안은 45~55%로 정해서, 다리가 긴 미도리는 샅 아래 두 허벅지를 감은 둘레를 엉덩이로 잡았음 → 고침)
- 인치 = cm / 2.54, 소수 1자리. 사용자에게는 반올림한 정수나 소수 1자리로 말함(CLAUDE.md: 둘레는 인치, 키는 cm).
"""
import json, math, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = os.path.join(ROOT, 'chars')

# 인물id: (모델 파일, 합칠 옷 파일(skin) 또는 None, 게임 배율, 이름, 메모)
PEOPLE = {
    'kay':     ('kay/hero_game.json',       'kay/outfits/mh140.json',  1.0,  '케이', ''),
    'ember':   ('ember/bikini_game.json',   'ember/outfits/mh140.json', 1.0, '세리나', ''),
    'bess':    ('bess/longtee_game.json',   'bess/outfits/mh140.json', 1.0,  '베스', ''),
    'maypark': ('maypark/maybare_game.json', None,                     1.0,  '메이', ''),
    'midori':  ('midori/midori_game.json',  None,                      .969, '미도리', '댄스 배율 0.969(dance/index.html)'),
}
ARM = ('upperarm', 'lowerarm', 'hand', 'finger', 'thumb', 'index', 'middle', 'ring', 'pinky')


def load(path, names, bn=None):
    """옷 파일에는 뼈 목록이 없어 몸 모델의 뼈 이름(bn)을 씀."""
    d = json.load(open(path))
    if 'bones' in d:
        bn = [b['name'] for b in d['bones']]
    T = []
    for m in d['meshes']:
        if m['name'] not in names:
            continue
        P, I, SI, SW = m['pos'], m['idx'], m['skinIndex'], m['skinWeight']
        V = [tuple(v) for v in P] if P and isinstance(P[0], list) else [tuple(P[3 * i:3 * i + 3]) for i in range(len(P) // 3)]
        arm = [sum(SW[4 * v + j] for j in range(4) if any(k in bn[SI[4 * v + j]] for k in ARM)) > .3 for v in range(len(V))]
        for i in range(0, len(I), 3):
            a, b, c = I[i:i + 3]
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


def measure(model, skin=None, scale=1.0):
    T, bn = load(model, ('body',))
    if skin:
        T += load(skin, ('skin',), bn)[0]
    ys = [p[1] for t in T for p in t]
    y0, y1 = min(ys), max(ys)
    H = y1 - y0
    girth = lambda y: hull_len(cut(T, y))
    rng = lambda a, b, n=60: [a + (b - a) * k / n for k in range(n + 1)]
    bust = max((girth(y), y) for y in rng(y0 + .68 * H, y0 + .77 * H))
    under = girth(bust[1] - .9 / scale)
    waist = min((g, y) for g, y in ((girth(y), y) for y in rng(y0 + .58 * H, y0 + .66 * H)) if g > 0)
    cy = crotch_y(T, y0, H)
    hip = max((girth(y), y) for y in rng(cy + .5 / scale, waist[1]))
    inch = lambda v: v * 10 * scale / 2.54
    return {
        'height_cm': round(H * 10 * scale, 1),
        'bust_in': round(inch(bust[0]), 1), 'underbust_in': round(inch(under), 1),
        'waist_in': round(inch(waist[0]), 1), 'hip_in': round(inch(hip[0]), 1),
        'cup_diff_cm': round((bust[0] - under) * 10 * scale, 1),
        'y': {'sole': round(y0, 3), 'top': round(y1, 3), 'bust': round(bust[1], 3), 'waist': round(waist[1], 3),
              'hip': round(hip[1], 3), 'crotch': round(cy, 3)},
        'scale': scale,
    }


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
            jobs.append((i, os.path.join(C, m), s and os.path.join(C, s), sc, nm, note))
    for i, m, s, sc, nm, note in jobs:
        r = measure(m, s, sc)
        if js:
            print(json.dumps(dict(id=i, **r), ensure_ascii=False))
        else:
            print('%s(%s) 키 %.1fcm  %.1f-%.1f-%.1f-%.1f인치(가슴-밑가슴-허리-엉덩이)  가슴-밑가슴 %.1fcm  배율 %s %s' % (
                nm or i, i, r['height_cm'], r['bust_in'], r['underbust_in'], r['waist_in'], r['hip_in'], r['cup_diff_cm'], sc, note))


if __name__ == '__main__':
    main(sys.argv[1:])
