# 코끝 옆에 점 하나 (2026-12-04 사용자: 코끝 살짝 우측으로 점 하나)
# python3 mole.py 폴더   → 폴더/hero_game.json의 몸 그물에서 자리를 찾아 폴더/body.jpg에 점을 그린다(게임용 그림을 만든 뒤 마지막에)
# MOLE_X: 인물 기준 x(+ = 인물의 왼쪽 = 정면에서 보는 사람의 오른쪽), MOLE_DY: 코끝 높이에서 위(+)/아래(-), MOLE_MM: 지름(mm)
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

D = sys.argv[1]
MX = float(os.environ.get('MOLE_X', '0.07')); DY = float(os.environ.get('MOLE_DY', '0')); MM = float(os.environ.get('MOLE_MM', '0.5'))
M = json.load(open(os.path.join(D, 'hero_game.json'))); b = next(m for m in M['meshes'] if m['name'] == 'body')
P = np.array(b['pos']); UV = np.array(b['uv']); F = np.array(b['idx']).reshape(-1, 3)
face = (np.abs(P[:, 0]) < 0.6) & (P[:, 1] > 6.9) & (P[:, 1] < 7.7)
i = np.where(face & (np.abs(P[:, 0]) < 0.08))[0]; tip = P[i[np.argmax(P[i, 2])]]  # 코끝 = 얼굴 가운데에서 가장 앞
tx, ty = MX, tip[1] + DY
# 앞에서 본 (x, y)를 품은 삼각형 중 가장 앞(z가 큰) 것을 골라 그 안의 UV를 무게중심으로 구한다
best = None
for f in F[face[F].all(1)]:
    a, b2, c = P[f]; v0, v1, v2 = b2[:2] - a[:2], c[:2] - a[:2], np.array([tx, ty]) - a[:2]
    den = v0[0] * v1[1] - v1[0] * v0[1]
    if abs(den) < 1e-12: continue
    s = (v2[0] * v1[1] - v1[0] * v2[1]) / den; t = (v0[0] * v2[1] - v2[0] * v0[1]) / den
    if s < 0 or t < 0 or s + t > 1: continue
    z = a[2] + s * (b2[2] - a[2]) + t * (c[2] - a[2])
    if best is None or z > best[0]: best = (z, (1 - s - t) * UV[f[0]] + s * UV[f[1]] + t * UV[f[2]], f)
z, uv, f = best
# 그림에서 1mm가 몇 픽셀인지: 이 삼각형의 3D 길이와 UV 길이 비율
im = Image.open(os.path.join(D, 'body.jpg')).convert('RGB'); W, H = im.size
near = np.where(face & (np.linalg.norm(P - [tx, ty, z], axis=1) < 0.25))[0]  # 둘레 점들로 3D 길이 대비 그림 길이(픽셀/mm)를 잰다
q = near[:, None], near[None, :]; d3 = np.linalg.norm(P[q[0]] - P[q[1]], axis=2); duv = np.linalg.norm((UV[q[0]] - UV[q[1]]) * [W, H], axis=2)
k = np.median(duv[d3 > 0.03] / d3[d3 > 0.03]) / 100  # 0.1m 단위 = 100mm
r = float(MM / 2 * k); cx, cy = uv[0] * W, (1 - uv[1]) * H
big = Image.new('L', (W, H)); d = ImageDraw.Draw(big)
if r >= 1:
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=255); mask = big.filter(ImageFilter.GaussianBlur(0.5))
else:  # 한 픽셀보다 작은 점: 그 픽셀 하나를 점이 덮는 넓이만큼만 진하게(0.5mm면 약 0.45픽셀 → 64%)
    big.putpixel((int(cx), int(cy)), int(255 * min(1, np.pi * r * r))); mask = big
im.paste(Image.new('RGB', (W, H), (52, 30, 22)), (0, 0), mask)
im.save(os.path.join(D, 'body.jpg'), quality=90)
print('mole at', round(tx, 3), round(ty, 3), round(z, 3), 'uv', uv.round(4), 'r px', round(r, 1))
