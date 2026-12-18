#!/usr/bin/env python3
"""맨몸 얼룩 고치기(2026-12-18 몸표준화2): 살 조각(skin)이 덮고 있는데도 숨기지 않은 몸(body) 면을 hide에 더함.
몸과 살이 같은 자리에 겹쳐 그려지면 음영이 달라 얼룩처럼 보임(세리나 가슴·골반·팔).
python3 tools/body_overlap_hide.py <몸 모델.json> <옷.json> …   환경값 EPS(기본 0.35 = 3.5cm)
몸 면의 세 점과 가운데가 모두 살 표면에서 EPS 안이고 살 가장자리 안쪽이면 덮인 면(가장자리 밖 면은 남겨 구멍이 안 남).
해 본 것: 겹친 살 면을 빼는 쪽은 안 됨(세리나 몸은 비키니 밑이 비어 있어 구멍이 남), EPS 1cm는 가슴에서 모양이 다른 몸 조각이 남음. OVERLAPHIDE 표시(다시 돌려도 같은 결과). scipy 필요."""
import json, sys, os, numpy as np
from scipy.spatial import cKDTree
EPS = float(os.environ.get('EPS', .35))
FILL = int(os.environ.get('FILL', 16))


def tri_dist(p, a, b, c):
    ab = b - a; ac = c - a; ap = p - a
    d1 = (ab * ap).sum(1); d2 = (ac * ap).sum(1)
    bp = p - b; d3 = (ab * bp).sum(1); d4 = (ac * bp).sum(1)
    cp = p - c; d5 = (ab * cp).sum(1); d6 = (ac * cp).sum(1)
    va = d3 * d6 - d5 * d4; vb = d5 * d2 - d1 * d6; vc = d1 * d4 - d3 * d2
    den = va + vb + vc; den = np.where(np.abs(den) < 1e-20, 1e-20, den)
    r = a + ab * (vb / den)[:, None] + ac * (vc / den)[:, None]
    S = lambda x: np.where(x == 0, 1, x)
    m = (va <= 0) & ((d4 - d3) >= 0) & ((d5 - d6) >= 0); t = (d4 - d3) / S((d4 - d3) + (d5 - d6)); r[m] = (b + (c - b) * t[:, None])[m]
    m = (vb <= 0) & (d2 >= 0) & (d6 <= 0); t = d2 / S(d2 - d6); r[m] = (a + ac * t[:, None])[m]
    m = (vc <= 0) & (d1 >= 0) & (d3 <= 0); t = d1 / S(d1 - d3); r[m] = (a + ab * t[:, None])[m]
    m = (d6 >= 0) & (d5 <= d6); r[m] = c[m]
    m = (d3 >= 0) & (d4 <= d3); r[m] = b[m]
    m = (d1 <= 0) & (d2 <= 0); r[m] = a[m]
    return np.linalg.norm(p - r, axis=1)


def surf_dist(Q, P, F, k=16):
    """점 Q에서 면(P,F)까지 거리"""
    _, ix = cKDTree(P[F].mean(1)).query(Q, k=min(k, len(F)))
    best = np.full(len(Q), 9.)
    for j in range(ix.shape[1]):
        f = F[ix[:, j]]; best = np.minimum(best, tri_dist(Q, P[f[:, 0]], P[f[:, 1]], P[f[:, 2]]))
    return best


def run(body, f):
    b = next(m for m in json.load(open(body))['meshes'] if m['name'] == 'body')
    BP = np.array(b['pos'], float).reshape(-1, 3); BF = np.array(b['idx']).reshape(-1, 3)
    O = json.load(open(f)); s = [m for m in O['meshes'] if m['name'] == 'skin']
    if not s:
        return print(os.path.basename(f), 'skin 없음'), 0
    SP = np.array(s[0]['pos'], float).reshape(-1, 3); SF = np.array(s[0]['idx']).reshape(-1, 3)
    hid = np.zeros(len(BF), bool); H = O.get('hide', [])
    for a, n in zip(H[0::2], H[1::2]): hid[a:a + n] = 1
    vis = np.where(~hid)[0]
    # 살 조각의 가장자리(한 면에만 속한 변) — 가장자리 밖의 몸 면은 덮인 것이 아니므로 남김
    key = np.round(SP, 4); _, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.ravel()   # 이음매 점은 하나로
    D = np.concatenate([SF[:, [0, 1]], SF[:, [1, 2]], SF[:, [2, 0]]])            # 방향 있는 변
    u, ix, cnt = np.unique(np.sort(inv[D], 1), axis=0, return_index=True, return_counts=True)
    BE = D[ix[cnt == 1]]
    # 작은 구멍(변 FILL개 이하 고리: 꼭지·겨드랑이 등)은 메움 — 큰 고리(목·손목·발목)는 진짜 가장자리
    nx = {inv[a]: (a, b) for a, b in BE}; seen = set(); big = []; nfill = 0
    for a0, b0 in BE:
        if inv[a0] in seen: continue
        loop = []; k = inv[a0]
        while k in nx and k not in seen:
            seen.add(k); loop.append(nx[k]); k = inv[nx[k][1]]
        if len(loop) <= FILL and len(loop) >= 3 and k == inv[a0]:
            v0 = loop[0][0]
            for a, b in loop[1:-1]:
                s[0]['idx'] += [int(v0), int(b), int(a)]; nfill += 1
        else:
            big += loop
    SF = np.array(s[0]['idx']).reshape(-1, 3); BE = np.array(big).reshape(-1, 2)
    bt = cKDTree(np.concatenate([SP[BE[:, 0]] + (SP[BE[:, 1]] - SP[BE[:, 0]]) * t for t in np.linspace(0, 1, 9)])) if len(BE) else None
    def far(Q):   # 살 표면까지 거리(가장자리 밖이면 9)
        ds = surf_dist(Q, SP, SF)
        if bt is not None:
            db = bt.query(Q)[0]; ds = np.where(db > ds * 1.5 + .03, ds, 9.)
        return ds
    d = np.stack([far(BP[BF[vis, k]]) for k in range(3)] + [far(BP[BF[vis]].mean(1))], 1).max(1)
    add = vis[d < EPS]; hid[add] = 1
    L = np.where(hid)[0].tolist(); out = []; i = 0
    while i < len(L):
        j = i
        while j + 1 < len(L) and L[j + 1] == L[j] + 1: j += 1
        out += [L[i], j - i + 1]; i = j + 1
    O['hide'] = out; O['OVERLAPHIDE'] = EPS
    json.dump(O, open(f, 'w'), separators=(',', ':'))
    print(os.path.basename(f), '메운 살 면', nfill, '더 숨긴 몸 면', len(add), '숨김 합', len(L), '/', len(BF))


if __name__ == '__main__':
    for f in sys.argv[2:]:
        run(sys.argv[1], f)
