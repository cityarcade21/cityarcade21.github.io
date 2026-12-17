# 입술 맞닿는 선·입 안 그림 고치기(2026-12-12 픽시17, "입 주변이 하얀 거 묻은 느낌"의 남은 입꼬리 밝은 조각).
# 까닭: skinwhite.py가 피부 전체를 하얗게 할 때 입술 맞닿는 선과 입 안 그림(아래 오른쪽 섬)도 회백색이 됨.
#       makeup.py는 입술 가운데만 칠해서, 게임용 모델의 입꼬리 면(입 안 정점이 낀 삼각형)이 옅은 자리를 써서 하얗게 보임.
# 고침: 입 안 정점이 낀 삼각형이 쓰는 그림 자리만 다시 칠한다. 정점마다 목표색을 정하고 삼각형 안에서 고르게 섞음:
#       입 안 정점 → 그늘색 C, 그림이 붉은(입술) 겉 정점 → 입술색 L(입술 가운데 색 중앙값), 피부 정점 → 원래 색 그대로.
# 쓰기: python3 -I lipline.py <game.json(면 줄인 원본, mouthfix 전)> <그림 원본> <결과 그림> [세기 0.9] [그늘색 150,92,98]
#       그림 원본에 한 번만 쓸 것(두 번 쓰면 더 어두워짐). 평소 모델은 body.jpg, 마법 모델은 body_magic.jpg를 각자 json으로
import json, sys, numpy as np
from PIL import Image
js, src, dst = sys.argv[1:4]
K = float(sys.argv[4]) if len(sys.argv) > 4 else 0.9
C = np.array([float(v) for v in (sys.argv[5] if len(sys.argv) > 5 else '150,92,98').split(',')])
D = json.load(open(js)); m = next(x for x in D['meshes'] if x['name'] == 'body')
P = np.array(m['pos'], float); N = np.array(m['n'], float).reshape(-1, 3); UV = np.array(m['uv'], float); I = np.array(m['idx']).reshape(-1, 3)
sel = P[:, 1] > P[:, 1].max() - 2.5; nose = P[sel][P[sel][:, 2].argmax()]; ny, nz = nose[1], nose[2]
inner = (np.abs(P[:, 0]) < 0.21) & (P[:, 1] > ny - 0.36) & (P[:, 1] < ny - 0.14) & (P[:, 2] > nz - 0.40) & (N[:, 2] < 0.1)
im = np.asarray(Image.open(src).convert('RGB')).astype(float); H, W = im.shape[:2]
px = np.stack([UV[:, 0] * W, (1 - UV[:, 1]) * H], 1)
samp = im[np.clip(px[:, 1].astype(int), 0, H - 1), np.clip(px[:, 0].astype(int), 0, W - 1)]
red = samp[:, 0] - samp[:, 1]
# 입술색: 입 자리 정점 둘레(얼굴 섬) 그림에서 붉은 칸의 중앙값
fv = inner & (px[:, 1] < H * .7)
if fv.any():
    cx, cy = px[fv].mean(0).astype(int); R0 = 40
    reg = im[max(0, cy - R0):cy + R0, max(0, cx - R0):cx + R0].reshape(-1, 3); L = np.median(reg[(reg[:, 0] - reg[:, 1]) > 40], 0)
else: L = C
vw = np.where(inner, 1.0, np.where(red >= 25, 1.0, 0.0))          # 정점 무게
vc = np.where(inner[:, None], C[None], L[None])                     # 정점 목표색
acc = np.zeros((H, W, 3)); wsum = np.zeros((H, W)); n = 0
for t in np.where(inner[I].any(1))[0]:
    v = I[t]; uv = px[v]
    if np.ptp(uv[:, 0]) > 60 or np.ptp(uv[:, 1]) > 60: continue   # 그림을 가로지르는 삼각형은 건너뜀
    x0, y0 = np.floor(uv.min(0)).astype(int) - 1; x1, y1 = np.ceil(uv.max(0)).astype(int) + 1
    xs, ys = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5)
    a, b, c = uv; den = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
    if abs(den) < 1e-9: continue
    l1 = ((b[1] - c[1]) * (xs - c[0]) + (c[0] - b[0]) * (ys - c[1])) / den
    l2 = ((c[1] - a[1]) * (xs - c[0]) + (a[0] - c[0]) * (ys - c[1])) / den
    l3 = 1 - l1 - l2; e = -0.8 / max(np.ptp(uv[:, 0]), np.ptp(uv[:, 1]), 1)   # 가장자리 한 칸쯤 넉넉히(번짐 막기)
    ok = (l1 >= e) & (l2 >= e) & (l3 >= e)
    B = np.clip(np.stack([l1, l2, l3], -1), 0, 1); B /= B.sum(-1, keepdims=True) + 1e-9
    ww = B @ vw[v]; cc = (B * vw[v][None, None]) @ vc[v] / (ww[..., None] + 1e-9)
    yy, xx = (ys[ok] - .5).astype(int), (xs[ok] - .5).astype(int); g = (yy >= 0) & (yy < H) & (xx >= 0) & (xx < W)
    yy, xx = yy[g], xx[g]; wk = ww[ok][g]; ck = cc[ok][g]
    np.add.at(acc, (yy, xx), ck * wk[:, None]); np.add.at(wsum, (yy, xx), wk); n += 1
cnt = np.zeros((H, W))
wmap = np.zeros((H, W)); col = np.zeros((H, W, 3)); has = wsum > 0
col[has] = acc[has] / wsum[has][:, None]
# 한 칸에 여러 삼각형이 겹치면 무게는 가장 큰 쪽 근사(합을 1로 자름)
wmap[has] = np.clip(wsum[has], 0, 1)
out = im * (1 - K * wmap[..., None]) + col * (K * wmap[..., None])
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(dst, quality=88, optimize=True)   # textures_game.py와 같은 값
print('입 안 정점', int(inner.sum()), '칠한 삼각형', n, '칠한 칸', int((wmap > 0.02).sum()), '입술색', L.round(0).tolist(), '→', dst)
