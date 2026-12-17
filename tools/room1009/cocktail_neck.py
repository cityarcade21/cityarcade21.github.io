# 칵테일 원피스 앞단을 가운데로 V처럼 내려 가슴골이 드러나게 (2026-12-07 사용자 요청 시안)
# 사용: DEPTH=0.5 W=0.35 python3 tools/room1009/cocktail_neck.py <base.json> <cocktail.json 입력> <출력>
#  DEPTH 앞 가운데를 내리는 깊이(1=약 10cm), W 폭(x), CLR 가장자리를 몸에 붙일 때 띄울 거리, BAND 붙이는 띠 높이
# 고리 52개 × 점 65개(0번 고리=윗단, 0번 줄=뒤 가운데) 구조 전제. 위쪽 K개 고리를 열마다 새 윗단에서 다시 나눠 놓고,
# 새 윗단 근처 점을 몸 앞면에 붙인 뒤, 새로 드러난 몸 면을 hide에서 뺀다
import json, os, sys, numpy as np
from scipy.spatial import cKDTree
E = lambda k, d: float(os.environ.get(k, d))
DEPTH, W, CLR, BAND, K = E('DEPTH', .5), E('W', .35), E('CLR', .025), E('BAND', .45), int(E('K', 20))
# FLAT=1: 일자(앞판 전체를 같은 깊이로, |x|가 XF를 넘으면 FW 폭에 걸쳐 원래 높이로), 가운데를 가슴골로 당기지 않음(WRAP 0)
FLAT, XF, FW, WRAP = int(E('FLAT', 0)), E('XF', .7), E('FW', .35), E('WRAP', 1)
b = json.load(open(sys.argv[1])); B = b['meshes'][0]; BP = np.array(B['pos']); BI = np.array(B['idx']).reshape(-1, 3)
d = json.load(open(sys.argv[2])); m = d['meshes'][0]
P = np.array(m['pos']); U = np.array(m['uv'], float); N = np.array(m['n'], float).reshape(-1, 3)
SI = np.array(m['skinIndex']).reshape(-1, 4); SW = np.array(m['skinWeight'], float).reshape(-1, 4)
C = 65; R = len(P) // C
id_ = lambda i, j: i * C + j
P2, U2, N2, SI2, SW2 = P.copy(), U.copy(), N.copy(), SI.copy(), SW.copy()
drop = np.zeros(C)
YTOP = max(P[id_(0, j), 1] for j in range(C)) - DEPTH   # FLAT=2: 몸 둘레 전체를 이 높이에서 수평으로 자름(진짜 일자)
for j in range(C):
    x0, z0 = P[id_(0, j), 0], P[id_(0, j), 2]
    if FLAT == 2:
        dj = max(0., P[id_(0, j), 1] - YTOP)
    elif z0 <= 0.3: continue
    else: dj = DEPTH * (np.clip((XF + FW - abs(x0)) / FW, 0, 1) if FLAT else np.exp(-(x0 / W) ** 2))
    if dj < 1e-3: continue
    drop[j] = dj
    col = [id_(i, j) for i in range(K + 1)]
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P[col], axis=0), axis=1))]
    if FLAT == 2:   # 열을 따라 내려가다 높이가 YTOP이 되는 자리(경사진 가슴 위에서도 정확히 수평)
        ys = P[col, 1]; k = np.argmax(ys < YTOP)
        dj = s[k - 1] + (s[k] - s[k - 1]) * (ys[k - 1] - YTOP) / (ys[k - 1] - ys[k]) if k > 0 else 0.
    sn = dj + (s[-1] - dj) * s / s[-1]
    for i, t in enumerate(sn):
        k = min(np.searchsorted(s, t, 'right') - 1, K - 1); f = (t - s[k]) / (s[k + 1] - s[k])
        a, c = col[k], col[k + 1]; v = col[i]
        P2[v] = P[a] * (1 - f) + P[c] * f; U2[v] = U[a] * (1 - f) + U[c] * f
        n = N[a] * (1 - f) + N[c] * f; N2[v] = n / np.linalg.norm(n)
        src = a if f < .5 else c; SI2[v] = SI[src]; SW2[v] = SW[src]
# 새 윗단 근처를 몸 앞면에 붙임
front = BP[:, 2] > 0.6; FP = BP[front]; tree = cKDTree(FP[:, :2])
top_y = np.array([P2[id_(0, j), 1] for j in range(C)])
for j in range(C):
    if drop[j] <= 0 or not WRAP: continue
    w0 = np.exp(-(P[id_(0, j), 0] / (W * 1.4)) ** 2)
    for i in range(K):
        v = id_(i, j); y = P2[v, 1]; w = w0 * np.clip(1 - (top_y[j] - y) / BAND, 0, 1) ** 1.5
        if w <= 0: continue
        nb = tree.query_ball_point(P2[v, :2], .06)
        if not nb: continue
        tz = FP[nb, 2].max() + CLR
        if P2[v, 2] > tz: P2[v, 2] -= w * (P2[v, 2] - tz)
# 법선 다시(이음매 같은 자리 평균)
I = np.array(m['idx']).reshape(-1, 3); fn = np.cross(P2[I[:, 1]] - P2[I[:, 0]], P2[I[:, 2]] - P2[I[:, 0]])
vn = np.zeros_like(P2)
for k in range(3): np.add.at(vn, I[:, k], fn)
for i in range(R): vn[id_(i, 0)] = vn[id_(i, C - 1)] = vn[id_(i, 0)] + vn[id_(i, C - 1)]
vn /= np.linalg.norm(vn, axis=1, keepdims=True) + 1e-9
# 원래 법선 방향(안/밖)과 맞춤
if (vn * N).sum() < 0: vn = -vn
changed = np.abs(P2 - P).sum(1) > 1e-6
N2[changed] = vn[changed]
# hide: (시작, 개수) 쌍. 새 윗단보다 위로 드러난 앞 몸 면을 뺌
H = np.array(d['hide']).reshape(-1, 2); F = np.concatenate([np.arange(a, a + n) for a, n in H])
cen = BP[BI[F]].mean(1)
# 각도(몸 가운데 축 기준)로 열마다 새 윗단 높이를 찾아, 그보다 0.04 아래까지 드러난 몸 면을 숨김에서 뺌
ax, az = P[:, 0].mean(), P[:, 2].mean()
ang = lambda x, z: np.arctan2(x - ax, z - az)
ca = np.array([ang(P2[id_(0, j), 0], P2[id_(0, j), 2]) for j in range(C)]); o = np.argsort(ca)
lim = np.interp(ang(cen[:, 0], cen[:, 2]), ca[o], top_y[o], period=2 * np.pi)
orig = np.interp(ang(cen[:, 0], cen[:, 2]), ca[o], np.array([P[id_(0, j), 1] for j in range(C)])[o], period=2 * np.pi)
MG = 0.04 + E('CMARG', .25) * np.exp(-(cen[:, 0] / .2) ** 2)   # 가운데(가슴골)는 옷 다리 밑 깊은 면도 드러남 → 더 아래까지 숨김 해제(옷 뒤라 안 보임)
keep = ~((cen[:, 1] > lim - MG) & (cen[:, 1] < orig + 0.6) & ((lim < orig - 1e-3) | (E('SIDEFIX', 0) > 0)))   # SIDEFIX(2026-12-07): 윗단을 안 내린 옆쪽도 윗단 위로 숨긴 살을 되살림(살 구멍으로 옷 안쪽이 삐죽 비치던 것)
if E('SIDEFIX', 0) > 0:   # 숨긴 살 삼각형 중 꼭짓점 하나라도 윗단 위로 나온 것은 되살림
    keep &= ~(BP[BI[F]][:, :, 1].max(1) > lim + 0.003)
    # 겨드랑이 쪽처럼 윗단이 가파른 곳은 각도 보간이 틀려 남음 → 꼭짓점마다 가까운 윗단 점(xz 거리)의 높이와 비교
    from scipy.spatial import cKDTree as _KD
    T0 = np.array([P2[id_(0, j)] for j in range(C)]); kt = _KD(T0[:, [0, 2]])
    VV = BP[BI[F]].reshape(-1, 3); _, jj = kt.query(VV[:, [0, 2]], k=2)
    ey = T0[jj, 1].mean(1).reshape(-1, 3); near = np.abs(VV[:, 1].reshape(-1, 3) - ey) < 0.4
    keep &= ~(((VV[:, 1].reshape(-1, 3) > ey + E('SFE', 0.0)) & near).any(1))
F = np.sort(F[keep]); runs = []
for f in F:
    if runs and runs[-1][0] + runs[-1][1] == f: runs[-1][1] += 1
    else: runs.append([int(f), 1])
d['hide'] = [x for r in runs for x in r]
m['pos'] = [[round(a, 5) for a in p] for p in P2]; m['uv'] = [[round(a, 4) for a in p] for p in U2]
m['n'] = [round(a, 3) for a in N2.ravel()]; m['skinIndex'] = [int(a) for a in SI2.ravel()]; m['skinWeight'] = [round(a, 3) for a in SW2.ravel()]
json.dump(d, open(sys.argv[3], 'w'), separators=(',', ':'))
print('drop max', drop.max().round(3), 'hide faces', len(H and F) if False else int(keep.size), '->', int(keep.sum()))
