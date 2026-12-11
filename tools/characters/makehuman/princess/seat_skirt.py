# 운전석에 앉을 때 치마 (2026-12-11 공주3). 운전석 다리는 움직이지 않으므로 앉은 모양으로 미리 접은 치마(골반에만 묶임)를 따로 만든다
# python3 seat_skirt.py <hero_game.json> <출력.json> <모양 A|B|C>
#   A 무릎을 덮고 정강이를 따라 흘러내림, 옆·뒤는 좌석에 넓게 퍼짐 / B A와 같되 옆 폭을 좁혀 차 문·기어 쪽을 뚫지 않게 / C 무릎까지만 덮고 그 아래는 없앰
# 기준(모델 단위 0.1m): 엉덩이 관절 높이 1.05, 허벅지 길이 약 4.2(운전석 허벅지 -88도 = 거의 수평 앞으로), 정강이는 앞아래 52도(index.html kaySeat와 같음)
import json, sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../outfits'))
from garment import vnormals
SRC, DST, V = sys.argv[1], sys.argv[2], sys.argv[3]
M = json.load(open(SRC)); bn = [b['name'] for b in M['bones']]; PEL = bn.index('pelvis')
g = next(m for m in M['meshes'] if m['name'] == 'gown'); P = np.array(g['pos'], float)
si = np.array(g['skinIndex']).reshape(-1, 4); sw = np.array(g['skinWeight']).reshape(-1, 4)
Y0, YLAP, YSEAT, DK, YFL = 1.6, 1.95, 0.25, 4.5, -2.0          # 접기 시작 높이, 무릎 위 천 높이, 좌석 높이, 무릎 앞 거리, 차 바닥
CZ = 0.15; ss = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))
pel = (si[:, 0] == PEL) & (sw[:, 0] > 0.5); sk = pel & (P[:, 1] < Y0)
th = np.arctan2(P[:, 0], P[:, 2] - CZ)
band = pel & (np.abs(P[:, 1] - Y0) < 0.35); bt = th[band]; br = np.hypot(P[band, 0], P[band, 2] - CZ); o = np.argsort(bt)
r0 = np.interp(th, bt[o], br[o], period=2 * np.pi)
s = Y0 - P[:, 1]                                               # 접기 시작에서 내려온 길이
dx, dz = np.sin(th), np.cos(th)
# 앞 길: 무릎 위를 지나 정강이를 따라
z0 = r0 * dz; Lf = np.maximum(DK - z0, 0.2); a = np.deg2rad(52)
wl = {'A': 1.0, 'B': 0.85, 'C': 1.0}[V]
fx = dx * np.minimum(r0, {'A': 2.8, 'B': 2.1, 'C': 2.8}[V]) * wl;   # 무릎 위 폭(무릎 ±1.4)
s1 = np.minimum(s, Lf); s2 = np.minimum(np.maximum(s - Lf, 0), (YLAP - YFL) / np.cos(a))   # 바닥에 닿으면 남는 천은 밑단에 모임
F = np.stack([fx * (1 + 0.04 * s2), Y0 + (YLAP - Y0) * ss(s1 / 0.6) - s2 * np.cos(a), z0 + s1 + s2 * np.sin(a)], 1)
F[:, 1] = np.maximum(F[:, 1], YFL)
# 옆·뒤 길: 좌석까지 내려가서 바깥으로 퍼짐
hs = Y0 - YSEAT; sp = {'A': 0.55, 'B': 0.18, 'C': 0.55}[V]; rr = r0 * (0.85 if V == 'B' else 1.0) + np.minimum(np.maximum(s - hs, 0) * sp, {'A': 1.6, 'B': 0.4, 'C': 1.6}[V])
S_ = np.stack([dx * rr, np.maximum(Y0 - s, YSEAT) - 0.02 * np.maximum(s - hs, 0), CZ + dz * rr], 1)
f = ss((dz - 0.15) / 0.6)[:, None]                             # 앞쪽일수록 앞 길
N = f * F + (1 - f) * S_
P[sk] = N[sk]
si[sk] = [PEL, 0, 0, 0]; sw[sk] = [1, 0, 0, 0]; g['skinIndex'] = si.ravel().tolist(); g['skinWeight'] = sw.ravel().tolist()   # 앉은 다리 뼈에 끌려가지 않게 골반에만
idx = np.array(g['idx']).reshape(-1, 3)
SM = int(os.environ.get('SMOOTH', {'A': 0, 'B': 12, 'C': 0}[V]))   # 무릎 모서리·옆 날개를 매끈하게(라플라스 다듬기, 움직인 점만)
if SM:
    from scipy.sparse import coo_matrix
    key = np.unique(np.round(P, 3), axis=0, return_inverse=True)[1].ravel()   # 그림 이음매에서 갈라진 점을 하나로
    e = np.concatenate([idx[:, [0, 1]], idx[:, [1, 2]], idx[:, [2, 0]]]); e = key[e]; n_ = key.max() + 1
    A_ = coo_matrix((np.ones(len(e) * 2), (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), shape=(n_, n_)).tocsr(); A_.data[:] = 1
    deg = np.asarray(A_.sum(1)).ravel(); Q = np.zeros((n_, 3)); np.add.at(Q, key, P); cnt = np.bincount(key, minlength=n_); Q /= cnt[:, None]
    mv = np.zeros(n_, bool); mv[key[sk & (s > 0.3)]] = True
    for _ in range(SM): Q[mv] = Q[mv] * 0.4 + 0.6 * (A_ @ Q)[mv] / deg[mv, None]
    P = Q[key]
if V == 'C':                                                   # 무릎 조금 아래에서 자름
    cut = sk & (s > Lf + 0.8) & (dz > 0.15) | sk & (s > hs + 2.0)
    idx = idx[~cut[idx].any(1)]
g['pos'] = np.round(P, 4).tolist(); g['idx'] = idx.ravel().tolist()
if 'n' in g: g['n'] = np.round(vnormals(P, idx), 2).ravel().tolist()
json.dump(M, open(DST, 'w'), separators=(',', ':'))
print('seat skirt', V, int(sk.sum()), 'verts moved', len(idx), 'tris')
