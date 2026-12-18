#!/usr/bin/env python3
"""샅(성기 자리) 구멍 메우기 (2026-12-18 몸표준화1, 사용자 "여성 성기 부분 자연스럽게 개선").

원인: 케이·세리나·베스의 맨몸 살(outfits/mh140.json의 skin)은 그 자리에 면이 빠진 구멍이 있어(면을 줄일 때 생김),
      구멍으로 몸 안쪽 면이나 낮은 면 몸(body) 조각이 비쳐 각진 분홍 조각·아래로 튀어나온 덩어리처럼 보였음.
      메이·미도리(촘촘한 몸)는 구멍이 없어 매끈함.
고침: skin에서 샅 둘레의 구멍 테두리를 찾아, 둘레 살의 굽은 모양(2차 곡면 맞춤)을 따라 매끈한 면으로 메움.
      그림 좌표(uv)는 테두리 앞쪽 살색 한 자리로(무늬 없는 살색), 뼈 무게는 테두리에서 거리로 섞음.
      같은 자리의 body 면(낮은 면 조각)은 옷 파일 hide에 더해 숨김.

쓰는 법: python3 tools/body_crotch_fill.py <몸 모델.json> <옷 파일.json> [출력.json]   (출력 없으면 제자리, CROTCHFILL 표시가 있으면 건너뜀)
예:      python3 tools/body_crotch_fill.py chars/kay/hero_game.json chars/kay/outfits/mh140.json
확인:    표준 맨몸 사진(tools/body_shot/prep.py 머리말, ZOOM=1.3으로 확대 컷)
"""
import json, sys, math, collections
import numpy as np

SMOOTH = 6   # 고르기 횟수


def loops_of(P, I):
    key = {}
    rep = []
    for v, p in enumerate(P):
        k = tuple(round(x, 4) for x in p)
        rep.append(key.setdefault(k, v))
    E = collections.Counter()
    D = {}
    for i in range(0, len(I), 3):
        t = [rep[v] for v in I[i:i + 3]]
        for a, b in ((0, 1), (1, 2), (2, 0)):
            if t[a] != t[b]:
                E[tuple(sorted((t[a], t[b])))] += 1
                D[(t[a], t[b])] = (I[i + a], I[i + b])
    nb = collections.defaultdict(list)
    for (a, b), c in E.items():
        if c == 1:
            nb[a].append(b); nb[b].append(a)
    # 변을 따라 걷기. 한 점에서 고리 둘이 만나면(8자) 따로 떼어 냄
    used, out = set(), []
    def orient(loop):
        if (loop[0], loop[1]) in D:   # 테두리 변 a→b가 면에 있으면 메움은 b→a
            loop.reverse()
        return loop
    for s in list(nb):
        while True:
            free = [n for n in nb[s] if frozenset((s, n)) not in used]
            if not free:
                break
            path, cur = [s], s
            while True:
                nx = [n for n in nb[cur] if frozenset((cur, n)) not in used]
                if not nx:
                    path = None; break
                n = nx[0]; used.add(frozenset((cur, n))); cur = n
                if cur in path:
                    k = path.index(cur)
                    sub = path[k:]
                    if len(sub) >= 3:
                        out.append(orient(sub))
                    path = path[:k + 1]
                    if k == 0:
                        break
                else:
                    path.append(cur)
    return out


def fill(m, loop, RINGS=None):
    P = [list(p) for p in m['pos']]
    L = np.array([P[v] for v in loop], float)
    n = len(loop)
    if n == 3:
        m['idx'] += list(loop); return L.min(0), L.max(0), 1
    C = L.mean(0)
    rad = np.linalg.norm(L - C, axis=1).mean()
    edge = np.linalg.norm(L - np.roll(L, -1, 0), axis=1).mean()
    R = RINGS or max(3, int(round(rad / edge)) + 1)
    # 둘레 살(테두리에서 .35 안)로 2차 곡면 맞춤
    A = np.array(m['pos'], float)
    d = np.min(np.linalg.norm(A[:, None, :] - L[None, :, :], axis=2), axis=1)
    Nb = A[d < .35]
    Q = Nb - C
    w, V = np.linalg.eigh(Q.T @ Q)
    ax_u, ax_v, ax_w = V[:, 2], V[:, 1], V[:, 0]
    uvw = lambda X: np.stack([(X - C) @ ax_u, (X - C) @ ax_v, (X - C) @ ax_w], -1)
    q = uvw(Nb)
    G = np.stack([np.ones(len(q)), q[:, 0], q[:, 1], q[:, 0] ** 2, q[:, 0] * q[:, 1], q[:, 1] ** 2], 1)
    co = np.linalg.lstsq(G, q[:, 2], rcond=None)[0]
    fit = lambda u, v: co[0] + co[1] * u + co[2] * v + co[3] * u * u + co[4] * u * v + co[5] * v * v
    lq = uvw(L)
    res = lq[:, 2] - fit(lq[:, 0], lq[:, 1])
    # 그림 좌표: 앞판 조각(가장 앞 점과 같은 조각)에 있는 테두리 점은 제 좌표를 쓰고 안쪽은 가운데로 이어 감(주변 살 그림과 이어짐).
    # 다른 조각(뒤판)에 있는 테두리 점은 가장 가까운 앞판 점의 좌표를 빌림(그 점만 복제 → 이음매는 아래·뒤쪽에만)
    U = np.array([m['uv'][v] for v in loop], float)
    f0 = U[int(np.argmax(L[:, 2]))]
    isf = np.linalg.norm(U - f0, axis=1) < .09
    for i in range(n):
        if not isf[i]:
            k = min((k for k in range(n) if isf[k]), key=lambda k: np.linalg.norm(L[k] - L[i]))
            U[i] = U[k]
    Uc = U[isf].mean(0)
    SI, SW = m['skinIndex'], m['skinWeight']
    def weights(p):
        dd = np.linalg.norm(L - p, axis=1) + 1e-4
        ww = 1 / dd ** 2
        acc = collections.defaultdict(float)
        for k, v in enumerate(loop):
            for j in range(4):
                acc[SI[4 * v + j]] += ww[k] * SW[4 * v + j]
        top = sorted(acc.items(), key=lambda x: -x[1])[:4]
        s = sum(x[1] for x in top) or 1
        top += [(0, 0.0)] * (4 - len(top))
        return [x[0] for x in top], [x[1] / s for x in top]
    new_idx = []
    def add(p, uv):
        m['pos'].append([round(float(x), 5) for x in p]); m['uv'].append([round(float(uv[0]), 5), round(float(uv[1]), 5)])
        si, sw = weights(np.array(p)); m['skinIndex'] += si; m['skinWeight'] += [round(x, 4) for x in sw]
        return len(m['pos']) - 1
    rings = []
    for r in range(R):               # r=0 은 테두리 자리의 새 점(그림 좌표를 따로 주려고 복제)
        t = r / R
        ring = []
        for i in range(n):
            u, v = lq[i, 0] * (1 - t), lq[i, 1] * (1 - t)
            wv = fit(u, v) + (1 - t) ** 2 * res[i]
            uv = U[i] + t * (Uc - U[i])
            ring.append(add(C + u * ax_u + v * ax_v + wv * ax_w, uv) if r else (loop[i] if isf[i] else add(L[i], uv)))
        rings.append(ring)
    c = add(C + fit(0, 0) * ax_w, Uc)
    for r in range(R - 1):
        a, b = rings[r], rings[r + 1]
        for i in range(n):
            j = (i + 1) % n
            new_idx += [a[i], a[j], b[j], a[i], b[j], b[i]]
    last = rings[-1]
    for i in range(n):
        new_idx += [last[i], last[(i + 1) % n], c]
    # 메운 안쪽 점을 이웃 평균으로 고르게(테두리는 그대로) — 다리 사이 위쪽 톱니를 없앰
    inner = set(v for ring in rings[1:] for v in ring) | {c}
    nbr = collections.defaultdict(set)
    for i in range(0, len(new_idx), 3):
        t = new_idx[i:i + 3]
        for x in t:
            nbr[x] |= set(t) - {x}
    for _ in range(SMOOTH):
        newp = {v: np.mean([m['pos'][q] for q in nbr[v]], 0) for v in inner}
        for v, q in newp.items():
            m['pos'][v] = [round(float(x), 5) for x in (.5 * np.array(m['pos'][v]) + .5 * q)]
    m['idx'] += new_idx
    return L.min(0), L.max(0), len(new_idx) // 3


def main(a):
    body_f, out_f = a[0], a[1]
    dst = a[2] if len(a) > 2 else out_f
    B = json.load(open(body_f))
    O = json.load(open(out_f))
    if O.get('CROTCHFILL'):
        print('이미 메움(CROTCHFILL):', out_f); return
    bones = {b['name']: b for b in B['bones']}
    ty = bones['thigh_l']['head'][1]
    m = [x for x in O['meshes'] if x['name'] == 'skin'][0]
    done = []
    for loop in loops_of(m['pos'], m['idx']):
        L = np.array([m['pos'][v] for v in loop])
        if np.abs(L[:, 0]).max() < .6 and ty - 1.6 < L[:, 1].min() and L[:, 1].max() < ty + .2 and L[:, 2].max() > .3:
            done.append(fill(m, loop))
    if not done:
        print('샅 구멍 없음:', out_f); return
    # 같은 자리 body 면 숨김
    bm = [x for x in B['meshes'] if x['name'] == 'body'][0]
    P, I = bm['pos'], bm['idx']
    hide = list(O.get('hide') or [])
    if isinstance(hide, str):
        hide = json.loads(hide)
    add = []
    for lo, hi, _ in done:
        lo, hi = lo - .06, hi + .06
        for t in range(len(I) // 3):
            vs = [P[v] for v in I[3 * t:3 * t + 3]]
            if all(lo[k] <= p[k] <= hi[k] for p in vs for k in range(3)):
                add.append(t)
    for t in sorted(set(add)):
        hide += [t, 1]
    O['hide'] = hide
    O['CROTCHFILL'] = 1
    json.dump(O, open(dst, 'w'), separators=(',', ':'))
    print(out_f, '메운 구멍', len(done), '새 면', sum(d[2] for d in done), '숨긴 body 면', len(set(add)))


if __name__ == '__main__':
    main(sys.argv[1:])
