# 수건 옷 전용 몸 다듬기(2026-12-06 사용자: 살짝 보이는 아래 엉덩이를 조금 작게, 더 예쁘게)
# python3 towel_morph.py base.json towel.json  → towel.json에 morph([점 번호, dx,dy,dz, nx,ny,nz]×n)를 넣는다(Room1009·view.html이 입을 때만 적용)
# 엉덩이 아래쪽(허벅지 뒤 선보다 뒤로 나온 살)을 K만큼 앞으로 당기고(가장 나온 곳 YT 위는 그대로), 접히는 선을 LIFT만큼 올리고, 아래 폭을 NARROW만큼 줄인다
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from garment import Body
E = lambda k, d: float(os.environ.get(k, d))
M = json.load(open(sys.argv[1])); B = Body(M); P = B.P.copy()
K, LIFT, NARROW, YT, YF = E('K', 0.4), E('LIFT', 0.0), E('NARROW', 0.03), E('YT', 1.05), E('YF', 0.15)
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
x, y, z = P[:, 0], P[:, 1], P[:, 2]
ref = np.interp(np.abs(x), [0, 0.4, 0.8, 1.2, 1.5, 1.8], [-0.13, -0.13, -0.3, -0.33, -0.09, 0.2])   # 허벅지 뒤 선(높이 -0.1에서 잰 값)
reg = ~B.isarm & (z < 0.2) & (y > YF - 0.4) & (y < YT)
k = K * (1 - ss(YF, YT, y)) * ss(YF - 0.4, YF, y)
depth = np.clip(ref - z, 0, None)
D = np.zeros_like(P)
if E('ROUND', 1) > 0:   # 둥글게: 가장 나온 곳(YT)에서 접히는 선(FOLD)까지 4분원 모양으로 — 아래가 처지지 않고 접히는 선이 올라가 또렷해짐. SIZE로 아래쪽 크기를 줄임
    FOLD, SIZE = E('FOLD', 0.3), E('SIZE', 0.92)
    A = np.interp(np.abs(x), [0, 0.4, 0.8, 1.2, 1.5], [0.9, 0.97, 0.78, 0.57, 0.57])
    ell = np.sqrt(np.clip(1 - ((YT - y) / (YT - FOLD)) ** 2, 0, 1)) ** E('ELLP', 1.0)
    tgt = A * ell * (1 - (1 - SIZE) * (1 - ss(0.6, YT, y)))
    lat = (1 - ss(1.15, 1.6, np.abs(x))) * ss(0.05, 0.2, np.abs(x)) * ss(YF - 0.45, YF - 0.25, y) * E('ROUND', 1)
    D[:, 2] = reg * lat * np.clip(depth - tgt, 0, None)
else:
    D[:, 2] = reg * k * depth
D[:, 1] = reg * LIFT * np.exp(-((y - (YF + 0.15)) / 0.3) ** 2) * ss(0.02, 0.25, depth)
D[:, 0] = -1.0 * reg * NARROW * x * (1 - ss(YF, YT, y)) * ss(YF - 0.4, YF, y) * ss(0.9, 1.5, np.abs(x))
mv = np.nonzero(np.abs(D).sum(1) > 1e-4)[0]
P2 = P + D
fn = np.cross(P2[B.F[:, 1]] - P2[B.F[:, 0]], P2[B.F[:, 2]] - P2[B.F[:, 0]]); N = np.zeros_like(P2)
for j in range(3): np.add.at(N, B.F[:, j], fn)
g = np.unique(np.round(P, 4), axis=0, return_inverse=True)[1].ravel(); acc = np.zeros((g.max() + 1, 3)); np.add.at(acc, g, N); N = acc[g]
N /= np.linalg.norm(N, axis=1)[:, None] + 1e-12
# 다듬은 살과 맞닿은 점들도 법선을 새로(이음매가 보이지 않게)
nb = np.zeros(len(P), bool); nb[mv] = True; nb[B.F[nb[B.F].any(1)].ravel()] = True; mv = np.nonzero(nb)[0]
O = json.load(open(sys.argv[2]))
mo = np.round(np.concatenate([mv[:, None], D[mv], N[mv]], 1), 4).ravel().tolist()
O['morph'] = [int(v) if i % 7 == 0 else v for i, v in enumerate(mo)]
json.dump(O, open(sys.argv[2], 'w'), separators=(',', ':'))
print('morph verts', len(mv), 'max move', np.round(np.abs(D).max(0), 3), 'size', os.path.getsize(sys.argv[2]))
