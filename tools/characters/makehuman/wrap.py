# 손 붕대 (2026-12-04 사용자 선택: 시안 C 흰 붕대, 손목~손가락 뿌리 마디 + 엄지 뿌리, 손가락은 맨살). 릴스용 고해상도 모델에만 쓴다.
# 2026-12-04 사용자: 붕대는 안 어울려서 풀었다. make_reel_hi.sh에서 뺐고, 이 스크립트는 기록으로만 남긴다.
# 손 피부 그림(body.jpg)에 붕대 무늬를 칠하고, 붕대 자리 피부를 1.5mm 부풀린다. 그림은 2048로 키워서 칠한다.
# python3 wrap.py 모델폴더   (한 번만 돌릴 것: 두 번 돌리면 두께가 두 배)
# 환경 변수: WRAP_COLOR=f0ede4(붕대 색) THICK=0.015(두께, 모델 단위 약 10cm → 1.5mm) UP=0.55(손목에서 팔 쪽으로 감는 길이, 5.5cm) KN=0.04(손가락 뿌리 마디를 넘어 덮는 길이, 손가락은 맨살)
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

D = sys.argv[1]; P = os.path.join(D, 'hero_game.json'); M = json.load(open(P))
COL = np.array([int(os.environ.get('WRAP_COLOR', 'f0ede4')[i:i + 2], 16) for i in (0, 2, 4)], float)
TH = float(os.environ.get('THICK', 0.015)); UP = float(os.environ.get('UP', 0.55)); KN = float(os.environ.get('KN', 0.04))
B = {b['name']: (np.array(b['head']), np.array(b['tail'])) for b in M['bones']}
body = [m for m in M['meshes'] if m['name'] == 'body'][0]
X = np.array(body['pos']); UV = np.array(body['uv']); F = np.array(body['idx']).reshape(-1, 3)

# 정점 법선
N = np.zeros_like(X); fn = np.cross(X[F[:, 1]] - X[F[:, 0]], X[F[:, 2]] - X[F[:, 0]])
for k in range(3): np.add.at(N, F[:, k], fn)
N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
# 같은 위치에 겹친 정점(피부 그림 조각 경계)은 법선을 합쳐서 같은 방향으로 민다. 아니면 두께를 더할 때 틈이 벌어진다
_, inv = np.unique(np.round(X, 4), axis=0, return_inverse=True); inv = inv.ravel()
G = np.zeros((inv.max() + 1, 3)); np.add.at(G, inv, N); N = G[inv]; N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9

def sg(x, k=0.03): return 1 / (1 + np.exp(-x / k))   # 부드러운 경계(약 3mm)
cov = np.zeros(len(X)); T_ = np.zeros(len(X)); A_ = np.zeros(len(X))   # cov: 붕대 덮임 0~1, T_·A_: 손 축 방향 거리와 둘레 각도(줄무늬용)
for s in 'lr':
    w = B['hand_' + s][0]; mcp = (B['index_01_' + s][0] + B['pinky_01_' + s][0]) / 2
    ax = mcp - w; L = np.linalg.norm(ax); ax /= L
    side = B['pinky_01_' + s][0] - B['index_01_' + s][0]; side -= ax * (side @ ax); side /= np.linalg.norm(side); up = np.cross(ax, side)
    v = X - w; t = v @ ax; r = np.linalg.norm(v - np.outer(t, ax), axis=1)
    c = sg(t + UP) * sg(L + KN - t, 0.02) * (r < 0.8)
    for f in ('index', 'middle', 'ring', 'pinky'):      # 손가락은 뿌리 마디 근처까지만
        h, tl = B[f + '_01_' + s]; d = (tl - h) / np.linalg.norm(tl - h); tf = (X - h) @ d
        near = sg(0.17 - np.linalg.norm((X - h) - np.outer(tf, d), axis=1), 0.02)
        c *= 1 - near * sg(tf - KN)
    h, tl = B['thumb_01_' + s]; d = tl - h; Lt = np.linalg.norm(d); d /= Lt; tf = (X - h) @ d   # 엄지는 뿌리까지만
    near = sg(0.2 - np.linalg.norm((X - h) - np.outer(tf, d), axis=1), 0.02)
    c *= 1 - near * sg(tf - 0.8 * Lt)
    c *= sg(np.linalg.norm(X - B['thumb_02_' + s][0], axis=1) - 0.05)
    m = c > cov; cov[m] = c[m]; T_[m] = t[m]; A_[m] = np.arctan2(v @ up, v @ side)[m]
    print(s, int((c > 0.5).sum()), 'verts')
sel = cov > 0.5

# 1) 그림 칠하기: 삼각형 안을 픽셀마다 덮임·줄무늬 값을 보간해서 칠한다(경계가 매끈하게)
tex = os.path.join(D, body['tex']); im = Image.open(tex).convert('RGB')
if im.size[0] < 2048: im = im.resize((2048, 2048), Image.LANCZOS)
W, H = im.size; base = np.array(im, float); out = base.copy(); hit = np.zeros((H, W), bool)
rng = np.random.default_rng(1)
for tri in F[(cov[F] > 0.15).any(1)]:
    p = np.stack([UV[tri, 0] * W, (1 - UV[tri, 1]) * H], 1)
    a = A_[tri].copy()
    if a.max() - a.min() > np.pi: a[a < 0] += 2 * np.pi
    x0, y0 = np.floor(p.min(0)).astype(int); x1, y1 = np.ceil(p.max(0)).astype(int) + 1
    xs, ys = np.meshgrid(np.arange(max(x0, 0), min(x1, W)), np.arange(max(y0, 0), min(y1, H)))
    if xs.size == 0: continue
    q = np.stack([xs + 0.5, ys + 0.5], -1); v0, v1 = p[1] - p[0], p[2] - p[0]; den = v0[0] * v1[1] - v0[1] * v1[0]
    if abs(den) < 1e-9: continue
    d = q - p[0]; l1 = (d[..., 0] * v1[1] - d[..., 1] * v1[0]) / den; l2 = (v0[0] * d[..., 1] - v0[1] * d[..., 0]) / den; l0 = 1 - l1 - l2
    ins = (l0 > -0.02) & (l1 > -0.02) & (l2 > -0.02)
    cv = l0 * cov[tri[0]] + l1 * cov[tri[1]] + l2 * cov[tri[2]]
    bd = (l0 * T_[tri[0]] + l1 * T_[tri[1]] + l2 * T_[tri[2]]) / 0.2 + (l0 * a[0] + l1 * a[1] + l2 * a[2]) / (2 * np.pi) * 1.6
    fr = bd - np.floor(bd); shade = 0.86 + 0.14 * np.sin(np.pi * fr) ** 0.5; shade[fr < 0.05] = 0.74   # 천이 겹친 줄
    on = ins & (cv > 0.5)
    yy, xx = ys[on], xs[on]
    out[yy, xx] = COL * shade[on][:, None]; hit[yy, xx] = True
# 이음매 메우기: 칠한 색을 바깥으로 14픽셀 번지게 (피부 그림 조각 경계에서 검은 줄 방지)
for _ in range(14):
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        src = np.roll(hit, (dy, dx), (0, 1)); grow = src & ~hit
        out[grow] = np.roll(out, (dy, dx), (0, 1))[grow]; hit |= grow
out[hit] += rng.normal(0, 5, (hit.sum(), 1))   # 천 결
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(tex, quality=92)

# 2) 두께: 덮인 만큼만
cg = np.zeros(inv.max() + 1); np.maximum.at(cg, inv, cov); X += N * (TH * np.clip(cg[inv], 0, 1))[:, None]   # 겹친 정점은 같은 두께; body['pos'] = np.round(X, 5).tolist()
json.dump(M, open(P, 'w'), separators=(',', ':')); print('wrap', int(sel.sum()), 'verts, tex', W)
