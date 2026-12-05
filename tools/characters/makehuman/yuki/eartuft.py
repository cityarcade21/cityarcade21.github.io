# 귀 뒤로 넘긴 머리 다발 덧붙이기 (2026-12-05, 사용자가 고른 절충안: 귀 앞 머리는 eartuck.py로 비운 채, 넘긴 다발만 덧붙여 걸린 것처럼)
# python3 eartuft.py 입력.json 출력.json   (입력은 finish.sh까지 끝난 모델, 예: draft/p16.json)
# 방법: 옆에서 본 (z, y)에서 "관자놀이 → 귀 위 → 귀 뒤 → 목덜미"로 휘는 길을 따라 머리 띠를 새로 만들어 머리 메시에 붙인다.
#       띠의 결(그림의 세로)이 길을 따라 휘므로, 세로로만 떨어지던 머리가 귀를 돌아 넘어간 것처럼 보인다.
#       띠는 가운데가 볼록하고 양 가장자리와 시작점은 원래 머리 면 아래로 묻힌다. 끝은 머리 그림 아래쪽의 가는 가닥 끝을 쓴다.
#       머리 그림은 그대로 쓴다(새 그림 없음). 단위 0.1m. 값은 headnarrow까지 끝난 모델 기준
import json, os, sys
import numpy as np
SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, v: float(os.environ.get(k, v))
RZ, RY = E('RZ', 0.21), E('RY', 0.31)          # 귀 가운데에서 띠 안쪽 가장자리까지(앞뒤, 위)
WID, LIFT, SINK = E('WID', 0.26), E('LIFT', 0.013), E('SINK', 0.035)   # 띠 폭, 가운데가 솟는 높이, 가장자리가 묻히는 깊이
ZS, YE = E('ZS', 0.88), E('YE', 6.0)           # 시작(관자놀이 쪽 z), 끝(목덜미 쪽 y)
SLOPE, FWD = E('SLOPE', 0.22), E('FWD', 0.06)  # 귀 앞 구간의 기울기(양수: eartuck이 비운 선을 따라 관자놀이로 내려가 톱니 선을 덮는다. 음수로 앞쪽 위에서 내려오게 했더니 시작이 뭉툭한 얼룩이 됐다), 귀 아래에서 앞으로 흐르는 정도
N, K = int(E('N', 44)), int(E('K', 10))
RAD, COL, OVER, SINK0 = E('RAD', 0.045), E('COL', 1.5), E('OVER', 0.09), E('SINK0', 0.04)   # 밑면을 재는 반경, 띠 밝기(꼭짓점 음영. 1이면 주변 머리보다 어둡게 찍혀서 올림, 까닭은 못 찾음), 귀 쪽으로 넘치는 폭, 시작점이 묻히는 깊이
# 귀 쪽 가장자리는 묻지 않고 띄운다(묻으면 eartuck의 톱니 가닥 뒤에 숨어 선을 못 덮는다). 바깥 가장자리만 원래 면 아래로 묻는다
M = json.load(open(SRC)); d = {m['name']: m for m in M['meshes']}
h = d['hair']; P = np.array(h['pos']); B = np.array(d['body']['pos'])
ear = B[(np.abs(B[:, 0]) > 0.66) & (B[:, 1] > 6.0) & (B[:, 1] < 7.1)]
zc, yc = (ear[:, 2].min() + ear[:, 2].max()) / 2, (ear[:, 1].min() + ear[:, 1].max()) / 2
# 길(안쪽 가장자리): 관자놀이에서 비스듬히 올라와 귀 위를 돌아 귀 뒤로 내려간다
pts = [(z, yc + RY - SLOPE * (z - zc) / (ZS - zc)) for z in np.linspace(ZS, zc, 14)[:-1]]
pts += [(zc - RZ * np.sin(a), yc + RY * np.cos(a)) for a in np.linspace(0, np.pi / 2, 14)]
pts += [(zc - RZ + FWD * (yc - y) / (yc - YE), y) for y in np.linspace(yc, YE, 14)[1:]]
pts = np.array(pts); seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
T = np.linspace(0, seg[-1], N); C = np.c_[np.interp(T, seg, pts[:, 0]), np.interp(T, seg, pts[:, 1])]
for _ in range(3): C[1:-1] = (C[:-2] + 2 * C[1:-1] + C[2:]) / 4          # 꺾인 곳 둥글게
tan = np.gradient(C, axis=0); tan /= np.linalg.norm(tan, axis=1)[:, None]
nor = np.c_[tan[:, 1], -tan[:, 0]]                                        # 귀 바깥쪽(위·뒤)
nor *= np.sign(((C - [zc, yc]) * nor).sum(1))[:, None]
t = T / seg[-1]
wid = WID * np.clip(t / 0.22, 0.04, 1) ** 0.8 * np.clip((1 - t) / 0.3, 0.03, 1) ** 0.7   # 시작은 뾰족하게(그림의 가닥 끝을 쓰면 끝이 뭉툭한 톱니가 됐다), 끝은 좁게
env = np.clip(t / 0.15, 0, 1) * np.clip((1 - t) / 0.2, 0, 1) ** 0.5               # 시작과 끝은 원래 면에 붙게
V0, V1, U0, DU = E('V0', 0.66), E('V1', 0.135), E('U0', 0.925), E('DU', 0.07)       # 머리 그림에서 쓰는 띠(끝은 가닥 끝이 가늘어지는 곳, 바깥 가장자리는 그림 오른쪽 끝의 흐려지는 가닥. 왼쪽 u 0.05~0.33, v 0.07~0.47은 eartuck이 비운 자리라 쓰면 안 된다)
I = np.array(h['idx']).reshape(-1, 3)
alla = np.r_[P, B]
newP, newUV, newI, src = [], [], [], []
for s in (1, -1):
    A = alla[alla[:, 0] * s > 0.3]
    base = len(P) + len(newP); grid = np.zeros((N, K, 3))
    for i in range(N):
        for k in range(K):
            q = 2 * k / (K - 1) - 1
            z, y = C[i] + nor[i] * (q + 1) / 2 * wid[i] - nor[i] * OVER      # 안쪽 가장자리는 귀 쪽으로 조금 넘쳐 톱니 선을 덮는다
            r = np.hypot(A[:, 2] - z, A[:, 1] - y); near = A[r < RAD]
            sx = np.abs(near[:, 0]).max() if len(near) else 0.7
            grid[i, k] = [sx, y, z]
    for _ in range(2):                                                       # 밑면을 길 방향으로 고르게
        grid[1:-1, :, 0] = (grid[:-2, :, 0] + 2 * grid[1:-1, :, 0] + grid[2:, :, 0]) / 4
    for i in range(N):
        for k in range(K):
            q = 2 * k / (K - 1) - 1
            x = grid[i, k, 0] + env[i] * LIFT * (1 - max(q, 0) ** 2) - SINK * max(q, 0) ** 2 - SINK0 * (1 - np.clip(t[i] / 0.15, 0, 1))
            p = [s * x, grid[i, k, 1], grid[i, k, 2]]
            newP.append(p); newUV.append([U0 + DU * (q + 1) / 2 + 0, V0 + (V1 - V0) * t[i]])
            src.append(int(np.argmin(((P - p) ** 2).sum(1))))
    for i in range(N - 1):
        for k in range(K - 1):
            a, b, c, e = base + i * K + k, base + i * K + k + 1, base + (i + 1) * K + k, base + (i + 1) * K + k + 1
            for f in ((a, c, b), (b, c, e)):
                pa, pb, pc = (np.array(newP[j - len(P)]) for j in f)
                newI.append(f if np.cross(pb - pa, pc - pa)[0] * s > 0 else (f[0], f[2], f[1]))   # 바깥을 보게
h['pos'] = h['pos'] + newP; h['uv'] = h['uv'] + newUV; h['idx'] = h['idx'] + [int(j) for f in newI for j in f]
if 'col' in h: h['col'] = h['col'] + [COL] * len(src)
for key in ('skinIndex', 'skinWeight'):
    a = np.array(h[key]).reshape(-1, 4); h[key] = h[key] + a[src].reshape(-1).tolist()
json.dump(M, open(DST, 'w'))
print('eartuft: verts +%d faces +%d | ear centre z y %.2f %.2f | path length %.2f' % (len(newP), len(newI), zc, yc, seg[-1]))
