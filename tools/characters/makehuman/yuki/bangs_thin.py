# 앞머리를 가늘게(시스루뱅) 만들기 (2026-12-05 사용자: 참고 사진처럼 가는 앞머리)
# python3 bangs_thin.py 모델.json   → 머리 그림에서 앞머리가 쓰는 부분의 투명도를 결 사이사이 비게 줄여
#   새 그림(원래이름_t.png)을 모델 옆에 저장하고 hair가 그것을 쓰게 한다. 모양(점 위치)은 바꾸지 않는다
# 앞머리 = 눈보다 위, 얼굴 앞쪽(눈 앞면 - BZ보다 앞)에 있는 머리 면. Y1 아래는 전부, Y2 위로는 점점 원래대로
# 환경 변수: KEEP(결 사이 남기는 비율, 작을수록 비침), Y1·Y2(0.1m 단위 높이), BZ, W(결 굵기, 그림 픽셀)
import json, os, sys
import numpy as np
from PIL import Image, ImageFilter

SRC = sys.argv[1]
KEEP = float(os.environ.get('KEEP', '0.45'))
Y1, Y2 = float(os.environ.get('Y1', '7.15')), float(os.environ.get('Y2', '7.45'))
BZ = float(os.environ.get('BZ', '0.05'))
SW = float(os.environ.get('W', '9'))
M = json.load(open(SRC)); d = {m['name']: m for m in M['meshes']}
h = d['hair']; P = np.array(h['pos']); I = np.array(h['idx']).reshape(-1, 3); UV = np.array(h['uv'])
E = np.array(d['eyes']['pos']); eye_y, eye_z = E[:, 1].mean(), E[:, 2].max()
C = P[I].mean(1)
w = np.where((C[:, 2] > eye_z - BZ) & (C[:, 1] > eye_y), np.clip((Y2 - C[:, 1]) / (Y2 - Y1), 0, 1), 0)
tex = os.path.join(os.path.dirname(SRC), h['tex'])
im = np.array(Image.open(tex).convert('RGBA')).astype(float); H, Wd = im.shape[:2]

def raster(faces, vals):
    out = np.zeros((H, Wd))
    for f, v in zip(faces, vals):
        p = UV[f] * [Wd, H]; p[:, 1] = H - p[:, 1]
        x0, y0 = np.floor(p.min(0)).astype(int); x1, y1 = np.ceil(p.max(0)).astype(int)
        xs, ys = np.meshgrid(np.arange(max(x0, 0), min(x1 + 1, Wd)), np.arange(max(y0, 0), min(y1 + 1, H)))
        a, b, c = p; v0, v1 = b - a, c - a; den = v0[0] * v1[1] - v1[0] * v0[1]
        if abs(den) < 1e-9: continue
        px, py = xs - a[0], ys - a[1]; l1 = (px * v1[1] - v1[0] * py) / den; l2 = (v0[0] * py - px * v0[1]) / den
        m = (l1 >= -0.02) & (l2 >= -0.02) & (1 - l1 - l2 >= -0.02)
        out[ys[m], xs[m]] = np.maximum(out[ys[m], xs[m]], v)
    return out

sel = w > 0
mask = raster(I[sel], w[sel])
other = raster(I[~sel], np.ones((~sel).sum()))
shared = ((mask > 0) & (other > 0)).sum() / max((mask > 0).sum(), 1)
print('bang faces', int(sel.sum()), 'shared texture area', round(shared * 100, 1), '%')
mask[other > 0] = 0   # 다른 머리와 같이 쓰는 그림 자리는 건드리지 않는다
mask = np.asarray(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))).astype(float) / 255
# 결 사이 빈틈: 결은 v(세로)를 따라가므로 u(가로)로 굵기가 들쭉날쭉한 줄무늬
rng = np.random.default_rng(7); u = np.arange(Wd)
stripe = np.zeros(Wd); x = 0
while x < Wd:
    sw = int(SW * rng.uniform(0.6, 1.6)); on = rng.random() < 0.5
    stripe[x:x + sw] = 1.0 if on else KEEP * rng.uniform(0.0, 1.0); x += sw
stripe = np.convolve(stripe, np.ones(5) / 5, 'same')
im[..., 3] *= 1 - mask * (1 - stripe[None, :])
dst = h['tex'].replace('.png', '_t.png')
Image.fromarray(im.clip(0, 255).astype(np.uint8), 'RGBA').save(os.path.join(os.path.dirname(SRC), dst))
h['tex'] = dst; json.dump(M, open(SRC, 'w')); print('bangs ->', dst)
