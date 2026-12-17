# 야구 모자(2026-12-08 K 의상 18): 머리+머리카락을 감싸는 둥근 모자 몸통 + 앞 챙. 모든 점은 head 뼈를 따라간다.
# 몸통: 머리 가운데에서 방향마다 머리·머리카락 점의 가장 먼 거리 + GAP(이웃 방향과 부드럽게), 아랫단은 앞이 높고 뒤가 낮은 비스듬한 면.
# 사용: python3 bb_cap.py base.json 출력.json [GAP=0.06 YF=8.0 YB=7.55 BL=0.75]
import json, sys, os, numpy as np
base, out = sys.argv[1:3]
E = lambda k, d: float(os.environ.get(k, d))
GAP, YF, YB, BL = E('GAP', 0.06), E('YF', 8.0), E('YB', 7.55), E('BL', 0.75)
b = json.load(open(base)); names = [x['name'] for x in b['bones']]; HI = names.index('head')
pts = []
for m in b['meshes']:
    if m['name'] in ('body', 'hair'):
        P = np.array(m['pos']).reshape(-1, 3); pts.append(P[P[:, 1] > 7.2])
A = np.concatenate(pts); C = np.array([0, 7.75, E('CZ', 0.35)])
D = A - C; r = np.linalg.norm(D, axis=1); dn = D / r[:, None]
NT, NE = 48, 14                                   # 둘레·위아래 칸
th = np.linspace(0, 2 * np.pi, NT, endpoint=False) + np.pi   # u 0 = 뒤(이음매), 0.5 = 앞
rim_y = lambda t: YB + (YF - YB) * (0.5 + 0.5 * np.cos(t))          # t=0 앞(z+)
rows = []
for j in range(NE + 1):
    s = j / NE                                    # 0 아랫단 → 1 꼭대기
    row = []
    for t in th:
        dir_h = np.array([np.sin(t), 0, np.cos(t)])
        # 아랫단 높이에서 꼭대기(위 방향)까지 각도를 나눔
        e0 = np.arcsin(np.clip((rim_y(t) - C[1]) / 1.0, -0.9, 0.9)); el = e0 + (np.pi / 2 - e0) * s
        d = np.cos(el) * dir_h + np.array([0, np.sin(el), 0]); d /= np.linalg.norm(d)
        near = dn @ d > np.cos(0.32)
        R = (r[near] * np.clip(dn[near] @ d, 0, 1)).max() if near.any() else 1.0
        row.append(C + d * (R + GAP))
    rows.append(row)
X = np.array(rows)                                  # (NE+1, NT, 3)
for _ in range(3):                                  # 둘레 방향 다듬기(바깥으로만)
    Y = 0.25 * np.roll(X, 1, 1) + 0.5 * X + 0.25 * np.roll(X, -1, 1)
    keep = np.linalg.norm(Y - C, axis=2) >= np.linalg.norm(X - C, axis=2)
    X = np.where(keep[..., None], Y, X)
X[-1] = X[-1].mean(0)                               # 꼭대기 한 점
# 아랫단 높이를 rim_y에 맞춤
for i, t in enumerate(th): X[0, i, 1] = max(X[0, i, 1], rim_y(t) - 0.02)
P, U, F = [], [], []
def vid(j, i): return j * (NT + 1) + i
for j in range(NE + 1):
    for i in range(NT + 1):
        P.append(X[j, i % NT]); U.append([i / NT, 0.02 + 0.66 * j / NE])
for j in range(NE):
    for i in range(NT):
        a, b2, c, d = vid(j, i), vid(j, i + 1), vid(j + 1, i), vid(j + 1, i + 1)
        F += [[a, b2, d], [a, d, c]]
# 챙: 앞쪽 둘레(±70도)에서 앞으로 BL, 살짝 아래로 굽고 가운데가 둥글게
n0 = len(P); fr = [i for i in range(NT + 1) if np.cos(th[i % NT]) > np.cos(np.radians(float(os.environ.get('BA', 58))))]
fr = sorted(fr, key=lambda i: np.sin(th[i % NT] if i < NT else 2 * np.pi))
fr = sorted(set(i % NT for i in fr), key=lambda i: np.sin(th[i]))
K = 6
for k in range(K + 1):
    s = k / K
    for q, i in enumerate(fr):
        e = X[0, i].copy(); t = th[i]
        out_ = np.array([np.sin(t) * 0.25, 0, np.cos(t)]); out_ /= np.linalg.norm(out_)
        L = BL * (0.2 + 0.8 * max(np.cos(t), 0) ** 1.5)
        p = e + out_ * L * s; p[1] -= 0.08 * s ** 1.3 + 0.12 * s * np.sin(t) ** 2
        P.append(p); U.append([0.05 + 0.9 * q / (len(fr) - 1), 0.74 + 0.24 * s])
nf = len(fr)
for k in range(K):
    for q in range(nf - 1):
        a = n0 + k * nf + q; b2 = a + 1; c = a + nf; d = c + 1
        F += [[a, d, b2], [a, c, d]]
P = np.array(P); F = np.array(F)
N = np.zeros_like(P); fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
for c in range(3): np.add.at(N, F[:, c], fn)
N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
cen = P[:n0] - C; flip = (np.sum(N[:n0] * cen, 1) < 0).mean() > 0.5
if flip: F = F[:, ::-1]; N = -N
nv = len(P)
mesh = {'name': 'bbcap', 'pos': np.round(P, 4).ravel().tolist(), 'uv': np.round(np.array(U), 4).ravel().tolist(),
        'idx': F.ravel().tolist(), 'tex': 'bbcap_01.jpg', 'order': 0, 'skinIndex': [HI, 0, 0, 0] * nv,
        'skinWeight': [1, 0, 0, 0] * nv, 'n': np.round(N, 4).ravel().tolist(), 'double': True, 'rough': 0.8}
json.dump({'shape': 'bbcap', 'meshes': [mesh], 'hide': []}, open(out, 'w'), separators=(',', ':'))
print('모자 점', nv, '삼각형', len(F), '뒤 높이', X[0, 0, 1].round(2), '앞', X[0, NT // 2, 1].round(2), '꼭대기', X[-1, 0, 1].round(2))
