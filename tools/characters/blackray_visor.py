# 블랙레이(파일 이름 blackred) 눈: 흰 렌즈 두 개 → 흰 한 줄 바이저(2026-12-13 사용자 선택 "H 조금 두껍게", 세션 블랙레이1)
# 하는 일: ① lens·eyes 조각을 뺀다 ② 렌즈가 덮던 눈구멍을 렌즈 높이까지 메운다(몸 점을 앞으로, 법선 다시 계산)
#          ③ 몸 그림(body.jpg)의 검은 눈가 위에 양끝이 뾰족하고 가운데가 두꺼운 흰 줄을 그린다(얼굴 3D 좌표로 그려 이음매 없음)
# 쓰는 법(원본은 커밋 7c8cc0cd의 chars/blackred/): python3 tools/characters/blackray_visor.py <원본 json> <원본 body.jpg> <출력 json> <출력 body.jpg>
import json, sys, numpy as np
from PIL import Image, ImageFilter

SRC, TEX, OUT, OTEX = sys.argv[1:5]
d = json.load(open(SRC))
body = next(m for m in d['meshes'] if m['name'] == 'body')
lens = next(m for m in d['meshes'] if m['name'] == 'lens')
BP0 = np.array(body['pos'], float)
U = np.array(body['uv'], float)
I = np.array(body['idx']).reshape(-1, 3)
LP = np.array(lens['pos'], float)

# ── 그림: 2048로 그려 1024로 줄인다
N = 2048
pm = np.full((N, N, 3), np.nan, np.float32)
px = np.stack([U[:, 0] * N, (1 - U[:, 1]) * N], 1)
for t in I:
    c = BP0[t].mean(0)
    if not (c[1] > 9.1 and c[2] > -0.2):
        continue
    a = px[t]
    x0, y0 = np.floor(a.min(0)).astype(int); x1, y1 = np.ceil(a.max(0)).astype(int)
    xs, ys = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5)
    v0 = a[1] - a[0]; v1 = a[2] - a[0]; den = v0[0] * v1[1] - v1[0] * v0[1]
    if abs(den) < 1e-9:
        continue
    dx = xs - a[0, 0]; dy = ys - a[0, 1]
    l1 = (dx * v1[1] - v1[0] * dy) / den; l2 = (v0[0] * dy - dx * v0[1]) / den; l0 = 1 - l1 - l2
    m = (l0 >= -.03) & (l1 >= -.03) & (l2 >= -.03)
    pos = l0[..., None] * BP0[t[0]] + l1[..., None] * BP0[t[1]] + l2[..., None] * BP0[t[2]]
    X = (xs[m] - .5).astype(int); Y = (ys[m] - .5).astype(int)
    ok = (X >= 0) & (X < N) & (Y >= 0) & (Y < N)
    pm[Y[ok], X[ok]] = pos[m][ok]
img = np.array(Image.open(TEX).convert('RGB').resize((N, N), Image.LANCZOS)).astype(np.float32)
valid = ~np.isnan(pm[..., 0])
X, Y, Z = [np.nan_to_num(pm[..., i]) for i in range(3)]
ax = np.abs(X); cy = 9.57
front = valid & (Z > 0.75) & (Y > 9.2) & (Y < 10.0)
center = cy + 0.04 - 0.12 * (ax / 0.6) ** 2          # 가운데가 조금 높은 활 모양
half = 0.08 * np.sqrt(np.clip(1 - (ax / 0.56) ** 2, 0, 1))   # 가운데 두께 0.16, 양끝 0(뾰족)
visor = front & (np.abs(Y - center) < half) & (ax < 0.56)
a = np.array(Image.fromarray((visor * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.3)))[..., None] / 255.
img = img * (1 - a) + np.array([250, 250, 246], np.float32) * a
Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((1024, 1024), Image.LANCZOS).save(OTEX, quality=92)

# ── 눈구멍 메우기: 렌즈 면 높이(가까운 렌즈 점의 거리 가중 평균 − 4mm)보다 안쪽인 몸 점을 앞으로
BP = BP0.copy(); moved = []
for i, (x, y, z) in enumerate(BP0):
    if z < 0.9 or y < 9.3 or y > 9.85 or abs(x) > 0.65:
        continue
    dd = (LP[:, 0] - x) ** 2 + (LP[:, 1] - y) ** 2
    if dd.min() > 0.012:
        continue
    w = 1 / (dd + 1e-4) ** 2
    lz = (w * LP[:, 2]).sum() / w.sum() - 0.004
    if z < lz:
        BP[i, 2] = lz; moved.append(i)
if 'n' in body:
    Nn = np.array(body['n'], float).reshape(-1, 3)
    fn = np.cross(BP[I[:, 1]] - BP[I[:, 0]], BP[I[:, 2]] - BP[I[:, 0]])
    acc = np.zeros_like(BP)
    for k in range(3):
        np.add.at(acc, I[:, k], fn)
    ms = set(moved)
    near = set(int(v) for t in I if ms.intersection(t.tolist()) for v in t)
    for v in near:
        l = np.linalg.norm(acc[v])
        if l > 0:
            Nn[v] = acc[v] / l
    body['n'] = [round(float(v), 4) for v in Nn.ravel()]
body['pos'] = [[round(float(c), 4) for c in p] for p in BP]
d['meshes'] = [m for m in d['meshes'] if m['name'] not in ('lens', 'eyes')]
json.dump(d, open(OUT, 'w'), separators=(',', ':'))
print('메운 점', len(moved), '조각', [m['name'] for m in d['meshes']])
