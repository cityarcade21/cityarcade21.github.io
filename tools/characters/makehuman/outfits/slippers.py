# 호텔 슬리퍼 (2026-12-04): 흰 타월 천 밑창 + 발등을 덮는 넓은 띠(앞이 트인 슬리퍼). 기본 몸(base.json)에 'slippers' 메시로 더한다.
# python3 slippers.py 기본몸.json   (같은 파일을 고친다. 한 번만)
# 발 단면을 재서 직접 짠다(남의 파일 없음). 밑창 두께만큼 발이 바닥에서 뜨므로 보는 쪽은 가장 낮은 점을 바닥에 둔다(지금 Room1009도 그렇게 함)
import json, os, sys
import numpy as np
from scipy.spatial import ConvexHull
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from garment import Body, hull_radius, mesh_json

DST = sys.argv[1]
E = lambda k, d: float(os.environ.get(k, d))
SOLE = E('SOLE', 0.14); RIM = E('RIM', 0.10); BAND_OFF = E('BANDOFF', 0.06)
M = json.load(open(DST)); M['meshes'] = [m for m in M['meshes'] if m['name'] != 'slippers']
B = Body(M)
P_all, U_all, F_all, W_all = [], [], [], []


def add(P, U, F, W):
    base = sum(len(p) for p in P_all); P_all.append(P); U_all.append(U); F_all.append(F + base); W_all.append(W)


def plane_section(Ftri, axis, val):
    pts = []
    for a, b in ((0, 1), (1, 2), (2, 0)):
        pa, pb = B.P[Ftri[:, a]], B.P[Ftri[:, b]]
        ok = (pa[:, axis] - val) * (pb[:, axis] - val) <= 0
        d = pb[ok, axis] - pa[ok, axis]; t = (val - pa[ok, axis]) / np.where(np.abs(d) < 1e-9, 1, d)
        pts.append(pa[ok] + (pb[ok] - pa[ok]) * t[:, None])
    return np.concatenate(pts)


for s in ('l', 'r'):
    fw = B.bonew(('foot_' + s, 'ball_' + s))
    fv = fw > 0.4; FP = B.P[fv]
    y0 = FP[:, 1].min()
    low = FP[FP[:, 1] < y0 + 0.45]
    h = ConvexHull(low[:, [0, 2]]); c = low[:, [0, 2]][h.vertices].mean(0)
    N = 40; th = np.linspace(0, 2 * np.pi, N, endpoint=False)
    r = hull_radius(low[:, [0, 2]], c, th) + RIM
    ring = np.stack([c[0] + np.sin(th) * r, c[1] + np.cos(th) * r], 1)
    # 밑창: 윗면(발바닥 높이), 옆면 2단(둥근 모서리), 아랫면
    lv = [(y0 + 0.01, 1.0), (y0 - SOLE * 0.5, 1.03), (y0 - SOLE, 0.97)]
    P = []; U = []
    for k, (y, sc) in enumerate(lv):
        for j in range(N + 1):
            q = c + (ring[j % N] - c) * sc; P.append([q[0], y, q[1]]); U.append([j / N * 0.5, 0.52 + 0.06 * k])
    P += [[c[0], lv[0][0], c[1]], [c[0], lv[-1][0], c[1]]]; U += [[0.25, 0.75], [0.75, 0.75]]
    P = np.array(P); U = np.array(U, float); F = []
    for k in range(len(lv) - 1):
        for j in range(N):
            a = k * (N + 1) + j; b = a + 1; d = a + N + 1; e = d + 1; F += [[a, d, b], [b, d, e]]
    ct, cb = len(P) - 2, len(P) - 1; L = len(lv) - 1
    for j in range(N):
        F.append([ct, j, j + 1]); F.append([cb, L * (N + 1) + j + 1, L * (N + 1) + j])
    # 윗면·아랫면은 그림의 다른 자리(타월 면 / 고무 바닥)
    U[: N + 1] = np.stack([0.5 + 0.22 * np.sin(th.tolist() + [0]) , 0.75 + 0.2 * np.cos(th.tolist() + [0])], 1)
    U[ct] = [0.5, 0.75]
    U[2 * (N + 1): 3 * (N + 1)] = np.stack([0.85 + 0.12 * np.sin(th.tolist() + [0]), 0.75 + 0.2 * np.cos(th.tolist() + [0])], 1)
    U[cb] = [0.85, 0.75]
    Wd = np.zeros((len(P), B.NB)); Wd[:, B.bn.index('foot_' + s)] = 1
    add(P, U, np.array(F), Wd)
    # 발등 띠: 발 길이의 앞쪽 45~70% 구간, 발 단면을 감싸는 아치
    z0, z1 = FP[:, 2].min(), FP[:, 2].max()
    Ff = B.F[fv[B.F].all(1)]
    rows = []
    for t in np.linspace(E('BAND0', 0.42), E('BAND1', 0.68), 5):
        z = z0 + (z1 - z0) * t; sec = plane_section(Ff, 2, z)[:, :2]
        cx = 0.5 * (sec[:, 0].min() + sec[:, 0].max()); cc = np.array([cx, y0 + 0.02])
        ang = np.linspace(-np.pi / 2 - 0.05, np.pi / 2 + 0.05, 17)     # 바깥 옆 → 발등 → 안쪽 옆 (각 0 = 위)
        rr = hull_radius(np.vstack([sec, [[sec[:, 0].min(), y0], [sec[:, 0].max(), y0]]]), cc, ang) + BAND_OFF
        # hull_radius 는 (x, z) 평면용: 여기서는 (x, y). 각 0이 '앞'(두 번째 축 +) = 위
        pts = np.stack([cc[0] + np.sin(ang) * rr, np.maximum(cc[1] + np.cos(ang) * rr, y0 + 0.01), np.full(len(ang), z)], 1)
        rows.append(pts)
    X = np.array(rows); R_, C_ = X.shape[:2]
    P = X.reshape(-1, 3); U = np.stack(np.meshgrid(np.linspace(0.05, 0.95, C_), np.linspace(0.05, 0.45, R_)), -1).reshape(-1, 2)
    F = []
    for i in range(R_ - 1):
        for j in range(C_ - 1):
            a = i * C_ + j; F += [[a, a + C_, a + 1], [a + 1, a + C_, a + C_ + 1]]
    Wd = np.zeros((len(P), B.NB)); Wd[:, B.bn.index('foot_' + s)] = 1
    add(P, U, np.array(F), Wd)

P = np.concatenate(P_all); U = np.concatenate(U_all); F = np.concatenate(F_all); W = np.concatenate(W_all)
m = mesh_json('slippers', P, U, F, W, B.NB, 'slippers.jpg', {'double': True, 'rough': 0.95})
M['meshes'].append(m)
json.dump(M, open(DST, 'w'), separators=(',', ':'))
print('slippers verts', len(P), 'tris', len(F))
