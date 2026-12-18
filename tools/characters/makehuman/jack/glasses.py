# 뿔테 안경 만들기 (2026-12-07, 잭): python3 glasses.py <모델.json>  → 같은 파일에 'glasses' 그물을 더하고 같은 폴더에 glasses.jpg
# 직접 만든 모양이라 라이선스 걱정 없음. 머리뼈(head)에 100% 붙인다. 렌즈는 없음(투명 재질은 렌더러가 잘라 버림)
# 크기 단위 0.1m. 눈 위치를 모델에서 재서 맞추고, 다리는 머리 표면 밖으로 밀어 낸다. 크기 줄이기(scale.py) 전에 붙인다
import json, os, sys
import numpy as np
from PIL import Image
DST = sys.argv[1]
LW = float(os.environ.get('GL_W', '0.47'))     # 렌즈 하나 너비(5.3cm)
LH = float(os.environ.get('GL_H', '0.34'))     # 렌즈 높이
RIM = float(os.environ.get('GL_RIM', '0.034'))  # 테 굵기(반지름, 뿔테라 두껍게)
TOP = float(os.environ.get('GL_TOP', '1.0'))  # 윗테만 더 굵게(뿔테 느낌)
FZ = float(os.environ.get('GL_Z', '0.07'))     # 눈알 앞에서 띄우는 거리
ROUND = os.environ.get('GL_ROUND') == '1'
COL = [int(v) for v in os.environ.get('GL_COL', '24,19,17').split(',')]   # 테 색(기본 검정 뿔테)
M = json.load(open(DST)); M['meshes'] = [m for m in M['meshes'] if m['name'] != 'glasses']
G = lambda n: np.array([p for m in M['meshes'] if m['name'] == n for p in m['pos']])
E = G('eyes'); B = G('body')
eyeR = E[E[:, 0] > 0]; cx = abs(eyeR[:, 0].mean()) + 0.03; z0 = E[:, 2].max() + FZ
cy = eyeR[:, 1].mean() + float(os.environ.get('GL_DY', '-0.04'))  # 눈썹이 테 위로 보이게 살짝 아래로
nose = B[(abs(B[:, 0]) < 0.12) & (abs(B[:, 1] - cy) < 0.15)]
zb = max(z0, nose[:, 2].max() + 0.05) if len(nose) else z0
head = [b['name'] for b in M['bones']].index('head')
pos, uv, idx = [], [], []
def tube(path, rad, closed, wfun=lambda t: 1.0, nseg=10):
    P = np.array(path); n = len(P); base = len(pos)
    for i in range(n):
        t = (P[(i + 1) % n] if closed or i < n - 1 else P[i]) - (P[i - 1] if closed or i > 0 else P[i]); t /= np.linalg.norm(t)
        a = np.array([0, 0, 1.0]) if abs(t[2]) < 0.9 else np.array([1.0, 0, 0])
        u = np.cross(t, a); u /= np.linalg.norm(u); v = np.cross(t, u)
        w = wfun(i / n)
        for j in range(nseg):
            b = 2 * np.pi * j / nseg
            pos.append((P[i] + rad * w * np.cos(b) * u + rad * 0.8 * np.sin(b) * v).tolist()); uv.append([i / n, j / nseg])
    m = n if closed else n - 1
    for i in range(m):
        for j in range(nseg):
            a = base + i * nseg + j; b = base + i * nseg + (j + 1) % nseg
            c = base + ((i + 1) % n) * nseg + j; d = base + ((i + 1) % n) * nseg + (j + 1) % nseg
            idx.extend([a, c, b, b, c, d])
    if not closed:   # 끝 막기
        for e in (0, n - 1):
            cc = len(pos); pos.append(P[e].tolist()); uv.append([0, 0])
            for j in range(nseg):
                a = base + e * nseg + j; b = base + e * nseg + (j + 1) % nseg
                idx.extend([cc, b, a] if e == 0 else [cc, a, b])
def rim(side):
    c = np.array([side * cx, cy, z0]); out = []
    N = 64
    for k in range(N):
        a = 2 * np.pi * k / N; ca, sa = np.cos(a), np.sin(a)
        # 둥근 사각형(초 타원), 위가 조금 넓고 아래로 갈수록 좁게
        x = np.sign(ca) * abs(ca) ** 0.45 * LW / 2 * (1 - 0.08 * max(0, -sa)); y = np.sign(sa) * abs(sa) ** 0.55 * LH / 2
        if ROUND: x = ca * LW / 2; y = sa * LH / 2   # 동그란 안경(GL_ROUND=1, 메이 2026-12-17)
        z = -0.05 * (abs(x) / (LW / 2)) ** 2 * (1 if side * np.sign(x) > 0 else 0.3)   # 얼굴 둘레를 따라 바깥쪽이 뒤로
        out.append(c + [x, y, z])
    return out
for s in (1, -1):
    tube(rim(s), RIM, True, lambda t: 1 + (TOP - 1) * max(0.0, np.sin(2 * np.pi * t)) ** 1.5)
# 코다리(브리지)
inner = cx - LW / 2
tube([[-inner - 0.01, cy + LH * 0.18, z0], [0, cy + LH * 0.22, zb], [inner + 0.01, cy + LH * 0.18, z0]], RIM * 0.75, False)
# 다리: 바깥 위 모서리(경첩) → 귀 위 → 귀 뒤로 살짝 내려감. 머리 표면 밖으로 밀어 냄
for s in (1, -1):
    hx = s * (cx + LW / 2 + 0.02); hz = z0 - 0.06
    ctrl = np.array([[hx, cy + LH * 0.25, hz], [s * 0.86, cy + 0.08, 0.9], [s * 0.93, cy - 0.02, 0.45], [s * 0.9, cy - 0.3, 0.12]])
    path = []
    for k in range(40):
        t = k / 39 * 3; i = min(int(t), 2); f = t - i; p = ctrl[i] * (1 - f) + ctrl[i + 1] * f
        near = B[(abs(B[:, 1] - p[1]) < 0.08) & (abs(B[:, 2] - p[2]) < 0.08) & (B[:, 0] * s > 0)]
        if len(near): p[0] = s * max(abs(p[0]), abs(near[:, 0]).max() + RIM * 1.3)
        path.append(p)
    tube(path, RIM * 0.7, False)
Image.fromarray(np.clip(np.random.default_rng(1).normal(0, 4, (64, 64, 1)) + COL, 0, 255).astype(np.uint8)).save(os.path.join(os.path.dirname(DST) or '.', 'glasses.jpg'), quality=90)
n = len(pos)
M['meshes'].append(dict(name='glasses', pos=np.round(pos, 4).tolist(), uv=uv, idx=idx, tex='glasses.jpg', alpha=False, order=0,
                        skinIndex=[head, 0, 0, 0] * n, skinWeight=[1, 0, 0, 0] * n))
json.dump(M, open(DST, 'w')); print('glasses verts', n, 'tris', len(idx) // 3, 'eye', round(cx, 3), round(cy, 3), round(z0, 3), 'bridge z', round(zb, 3))
