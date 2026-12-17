# 피부 그림 이음선 맞추기(2026-12-11 딥다크8): python3 skinfix.py <모델.json> <피부.png> <저장.png>
# 같은 3D 자리인데 UV가 다른 점(이음선) 양쪽의 색을 재서, 그 차이의 반씩을 양쪽 그림에 부드럽게 더한다(멀어질수록 0).
# SEAML(px, 기본 28) = 고침이 번지는 거리. SPOTS = "u,v,r;..." 0~1 UV 좌표와 반지름(px)의 얼룩을 둘레 색으로 메움.
import json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage

m = json.load(open(sys.argv[1])); b = [x for x in m['meshes'] if x['name'] == 'body'][0]
P = np.array(b['pos']); U = np.array(b['uv'])
im = np.asarray(Image.open(sys.argv[2]).convert('RGB')).astype(np.float32); H, W = im.shape[:2]
px = np.stack([U[:, 0] * (W - 1), (1 - U[:, 1]) * (H - 1)], 1)
blur = np.stack([ndimage.gaussian_filter(im[..., c], 3) for c in range(3)], -1)
def samp(q):
    x = np.clip(q[:, 0].round().astype(int), 0, W - 1); y = np.clip(q[:, 1].round().astype(int), 0, H - 1); return blur[y, x]
key = {}
for i, p in enumerate(np.round(P, 4)):
    key.setdefault(tuple(p), []).append(i)
A, B = [], []
for v in key.values():
    for a in v:
        for c in v:
            if a < c and np.hypot(*(px[a] - px[c])) > 4: A.append(a); B.append(c)
A = np.array(A); B = np.array(B); print('이음선 점', len(A))
# 이음선 점 사이(이웃 이음선 점과의 중간)도 채우려고 삼각형 변을 따라 촘촘히 놓는다
seam = set(A.tolist()) | set(B.tolist()); mate = {}
for a, c in zip(A, B): mate.setdefault(a, c); mate.setdefault(c, a)
idx = np.array(b['idx']).reshape(-1, 3); pts, cor = [], []
for t in idx:
    for e0, e1 in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
        if e0 in seam and e1 in seam:
            m0, m1 = mate[e0], mate[e1]
            for k in np.linspace(0, 1, 6):
                q = px[e0] * (1 - k) + px[e1] * k; r = px[m0] * (1 - k) + px[m1] * k
                ca, cb = samp(q[None])[0], samp(r[None])[0]; pts.append(q); cor.append((cb - ca) / 2)
pts = np.array(pts); cor = np.array(cor)
L = float(os.environ.get('SEAML', 28))
num = np.zeros((H, W, 3), np.float32); wt = np.zeros((H, W), np.float32); hit = np.zeros((H, W), bool)
xi = np.clip(pts[:, 0].round().astype(int), 0, W - 1); yi = np.clip(pts[:, 1].round().astype(int), 0, H - 1)
np.add.at(num, (yi, xi), cor); np.add.at(wt, (yi, xi), 1); hit[yi, xi] = True
s = L / 2
nb = np.stack([ndimage.gaussian_filter(num[..., c], s) for c in range(3)], -1); wb = ndimage.gaussian_filter(wt, s)
field = nb / np.maximum(wb, 1e-6)[..., None]
d = ndimage.distance_transform_edt(~hit); fade = np.exp(-(d / L) ** 2)
out = im + field * fade[..., None]
for sp in filter(None, os.environ.get('SPOTS', '').split(';')):
    u, v, r = map(float, sp.split(',')); cx, cy = u * (W - 1), (1 - v) * (H - 1)
    yy, xx = np.ogrid[:H, :W]; dd = np.hypot(xx - cx, yy - cy); msk = dd < r
    ring = (dd >= r) & (dd < r * 1.6); mean = out[ring].mean(0)
    hi = out - np.stack([ndimage.gaussian_filter(out[..., c], 4) for c in range(3)], -1)   # 결은 남기고 색만 바꿈
    w = np.clip((r - dd) / (r * 0.4), 0, 1)[..., None]
    out = out * (1 - w) + (mean + hi) * w
for sp in filter(None, os.environ.get('LIGHTEN', '').split(';')):   # "u,v,r,안쪽r,세기": 둘레보다 어두운 회색 그늘을 걷어 냄(안쪽 r은 그대로, 멍처럼 보이는 꼭지 위 그늘용)
    u, v, r, r0, k = map(float, sp.split(',')); cx, cy = u * (W - 1), (1 - v) * (H - 1)
    yy, xx = np.ogrid[:H, :W]; dd = np.hypot(xx - cx, yy - cy)
    ring = (dd >= r) & (dd < r * 1.3); ref = out[ring].mean(0)
    w = (np.clip((r - dd) / (r * 0.35), 0, 1) * np.clip((dd - r0) / (r0 * 0.6), 0, 1))[..., None]
    dark = np.clip(ref - out, 0, None)
    out = out + dark * w * k
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(sys.argv[3])
print('저장', sys.argv[3])
