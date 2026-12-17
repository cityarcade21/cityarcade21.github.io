# EMBER 목걸이 (2026-12-11, 직접 만듦): python3 necklace_em.py 모델.json 출력.json 그림폴더
# 가는 금색 줄이 목 뒤를 돌아 앞가슴 가운데(PENDY)로 V자로 내려오고, 끝에 주황 불씨 보석(팔면체)을 단다.
# 줄은 몸 겉면에서 OFF만큼 띄운다. 뼈 묶음은 가장 가까운 몸 점 것을 쓴다. 실제 작품의 소품을 본뜨지 않은 단순한 모양.
import json, sys, os
import numpy as np
from PIL import Image
SRC, DST, TEXDIR = sys.argv[1:4]
E = lambda k, d: float(os.environ.get(k, d))
NY, PY_, OFF, R = E('NECKY', 6.12), E('PENDY', 5.05), E('NKOFF', 0.035), E('NKR', 0.018)
M = json.load(open(SRC)); b = next(m for m in M['meshes'] if m['name'] == 'body')
P = np.array(b['pos']).reshape(-1, 3); SI = np.array(b['skinIndex']).reshape(len(P), -1); SW = np.array(b['skinWeight']).reshape(len(P), -1)
T = P[(P[:, 1] > PY_ - 0.5) & (P[:, 1] < NY + 0.4) & (np.abs(P[:, 0]) < 1.2)]
q = T[np.abs(T[:, 1] - NY) < 0.08]; cz = (q[:, 2].max() + q[:, 2].min()) / 2
def rad(th):   # 목 둘레(높이 NY)에서 방향 th의 반지름
    a = np.arctan2(q[:, 0], q[:, 2] - cz); d = np.abs((a - th + np.pi) % (2 * np.pi) - np.pi); k = d < 0.3
    return np.hypot(q[k, 0], q[k, 2] - cz).max()
def zfront(x, y):   # 앞쪽 몸 겉면의 z
    d = np.hypot(T[:, 0] - x, T[:, 1] - y); k = np.argsort(d)[:8]; return float(T[k, 2].max())   # 가까운 점 8개 중 가장 앞(줄이 살에 묻히지 않게)
path = []
for th in np.linspace(np.pi / 2, 3 * np.pi / 2, 17):   # 목 뒤 반 바퀴(왼쪽 옆 → 뒤 → 오른쪽 옆)
    r = rad(th) + OFF; path.append([np.sin(th) * r, NY, cz + np.cos(th) * r])
a, e = np.array(path[-1]), np.array(path[0]); K = 12
for i in range(1, K + 1):   # 오른쪽 옆 → 보석
    t = i / K; x, y = a[0] * (1 - t), a[1] + (PY_ - a[1]) * t; path.append([x, y, max(zfront(x, y), a[2] * (1 - t)) + OFF])
for i in range(1, K):       # 보석 → 왼쪽 옆
    t = i / K; x, y = e[0] * t, PY_ + (e[1] - PY_) * t; path.append([x, y, max(zfront(x, y), e[2] * t) + OFF])
C = np.array(path); n = len(C); ip = 16 + K
for _ in range(2):   # 꺾이는 곳을 둥글게(보석 자리는 그대로)
    C2 = (np.roll(C, 1, 0) + 2 * C + np.roll(C, -1, 0)) / 4; C2[ip] = C[ip]; C = C2
pend = C[ip].copy()
tan = np.roll(C, -1, 0) - np.roll(C, 1, 0); tan /= np.linalg.norm(tan, axis=1)[:, None]
out = C - [0, C[:, 1].mean(), cz]; out -= (out * tan).sum(1)[:, None] * tan; out /= np.linalg.norm(out, axis=1)[:, None] + 1e-9
side = np.cross(tan, out); pos, nrm, idx = [], [], []
for j in range(4):
    d = np.cos(j * np.pi / 2) * out + np.sin(j * np.pi / 2) * side; pos.append(C + d * R); nrm.append(d)
pos = np.stack(pos, 1).reshape(-1, 3); nrm = np.stack(nrm, 1).reshape(-1, 3)
for i in range(n):
    for j in range(4):
        a0, a1 = i * 4 + j, i * 4 + (j + 1) % 4; b0, b1 = ((i + 1) % n) * 4 + j, ((i + 1) % n) * 4 + (j + 1) % 4; idx += [a0, b0, a1, a1, b0, b1]
uv = np.tile([[0.25, 0.5]], (len(pos), 1))
gw, gh = E('GEMW', 0.085), E('GEMH', 0.13); g0 = pend + [0, -gh * 0.9, 0.035]   # 보석: 줄 끝 아래에 매달린 팔면체
gv = np.array([[0, gh, 0], [gw, 0, 0], [0, 0, gw * 0.7], [-gw, 0, 0], [0, 0, -gw * 0.7], [0, -gh, 0]]); base = len(pos)
for f in ([0, 2, 1], [0, 3, 2], [0, 4, 3], [0, 1, 4], [5, 1, 2], [5, 2, 3], [5, 3, 4], [5, 4, 1]):   # 면마다 점을 따로(각진 반짝임)
    v = gv[f]; fn = np.cross(v[1] - v[0], v[2] - v[0]); fn /= np.linalg.norm(fn); k = len(pos)
    pos = np.concatenate([pos, v + g0]); nrm = np.concatenate([nrm, np.tile(fn, (3, 1))]); uv = np.concatenate([uv, np.tile([[0.75, 0.5]], (3, 1))]); idx += [k, k + 1, k + 2]
d = ((pos[:, None, :] - P[None, :, :]) ** 2).sum(2).argmin(1)
nk = {'name': 'necklace', 'pos': np.round(pos, 4).tolist(), 'uv': uv.tolist(), 'idx': idx, 'n': np.round(nrm, 3).ravel().tolist(),
      'skinIndex': SI[d].ravel().tolist(), 'skinWeight': SW[d].ravel().tolist(), 'tex': 'em_neck.jpg', 'col': [1.0] * len(pos), 'double': True, 'rough': 0.35, 'order': 0}
im = Image.new('RGB', (64, 32), (206, 162, 72)); im.paste((240, 120, 30), (32, 0, 64, 32)); im.save(os.path.join(TEXDIR, 'em_neck.jpg'), quality=95)
M['meshes'].append(nk); json.dump(M, open(DST, 'w'), separators=(',', ':'))
print('necklace verts', len(pos), 'pendant', np.round(g0, 2).tolist())
