# 맨투맨 그림(2026-12-26 유진8, 사용자 사진의 초록 'CHICAGO USA'): python3 tex_sweat.py 출력.jpg 격자.npz '#바탕' [크기]
# 격자.npz = sweat.py의 GRID(몸판 점 자리). 글자 가로는 천을 따라 잰 길이, 세로는 높이로 놓아 늘어나지 않는다.
# LW=글자 너비(모델 단위) LY=글자 가운데 높이. 자리: 몸판 v 0.02~0.70 · 소매 0.86~0.96
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import map_coordinates
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
base = hx(sys.argv[3] if len(sys.argv) > 3 else '#14464a'); S = int(sys.argv[4]) if len(sys.argv) > 4 else 2048
LW, LY = float(os.environ.get('LW', 2.9)), float(os.environ.get('LY', 3.75))
rng = np.random.default_rng(6)
# ---- 글자(사진 크기 1320×800 자리에 맞춤, 2배로 그림). 글자마다 0~1 칸 다각형 → 아치로 휨
c = .16
def bar(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def ring(w, gap=None):      # 모서리 깎은 고리(C·O·G): 바깥, 안
    k = .30; kh = .10
    return [(k, 0), (1 - k, 0), (1, kh), (1, 1 - kh), (1 - k, 1), (k, 1), (0, 1 - kh), (0, kh)], [(k + .05, .11), (1 - k - .05, .11), (1 - w, .15), (1 - w, .85), (1 - k - .05, .89), (k + .05, .89), (w, .85), (w, .15)]
def H(): return [bar(.08, 0, .32, 1), bar(.68, 0, .92, 1), bar(0, 0, .42, .09), bar(.58, 0, 1, .09), bar(0, .91, .42, 1), bar(.58, .91, 1, 1), bar(.3, .47, .7, .57)], []
def I(): return [bar(.28, 0, .72, 1), bar(0, 0, 1, .09), bar(0, .91, 1, 1)], []
def A(): return [[(.36, 0), (.64, 0), (.93, 1), (.72, 1), (.5, .16), (.28, 1), (.07, 1)], bar(.27, .68, .73, .77), bar(0, .91, .4, 1), bar(.6, .91, 1, 1)], []
def C(): o, i = ring(.3); return [o], [i, bar(.65, .30, 1.1, .68)]
def O(): o, i = ring(.3); return [o], [i]
def G(): o, i = ring(.3); return [o], [i, bar(.65, .30, 1.1, .50)], [bar(.48, .50, 1, .60), bar(.7, .5, 1, .85)]
L = [(C, 82, 228), (H, 248, 428), (I, 448, 538), (C, 552, 706), (A, 720, 904), (G, 920, 1062), (O, 1084, 1222)]
K = 2; W_, H_ = 1320 * K, 800 * K
def warp(x0, x1, q):        # 변을 잘게 나눠 아치로 휨(위는 가운데가 높고 아래는 양 끝이 처짐, 양 끝은 아래가 조금 좁음)
    out = []
    for (ax, ay), (bx, by) in zip(q, q[1:] + q[:1]):
        for t in np.linspace(0, 1, 12, endpoint=False):
            x = x0 + (x1 - x0) * (ax + (bx - ax) * t); y = ay + (by - ay) * t; s = (x - 650) / 575
            yt, yb = 14 + 125 * s * s, 440 + 150 * s * s
            out.append(((x - 20 * s * (y - .3)) * K, (yt + (yb - yt) * y) * K))
    return out
m = Image.new('L', (W_, H_), 0); d = ImageDraw.Draw(m)
for fn, x0, x1 in L:
    r = fn()
    for q in r[0]: d.polygon(warp(x0, x1, q), fill=255)
    for q in r[1]: d.polygon(warp(x0, x1, q), fill=0)
    for q in (r[2] if len(r) > 2 else []): d.polygon(warp(x0, x1, q), fill=255)
grow = lambda im, r: Image.fromarray(((np.asarray(im.filter(ImageFilter.GaussianBlur(r))) > 40) * 255).astype('uint8'))
outer = grow(m, 6 * K)
im = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
im.paste((150, 160, 172, 255), mask=outer); im.paste((232, 240, 246, 255), mask=m)
# USA 알약
d = ImageDraw.Draw(im); d.rounded_rectangle([512 * K, 520 * K, 808 * K, 672 * K], 76 * K, fill=(232, 240, 246, 255))
ink = tuple(int(v) for v in base * .75) + (255,)
def flat(x0, x1, q): return [((x0 + (x1 - x0) * x) * K, (550 + 92 * y) * K) for x, y in q]
for q in ([bar(.1, 0, .32, .9), bar(.68, 0, .9, .9), bar(.2, .87, .8, 1), bar(0, 0, .42, .1), bar(.58, 0, 1, .1)]): d.polygon(flat(572, 630, q), fill=ink)
for q in ([bar(.12, 0, .88, .12), bar(0, .08, .26, .48), bar(.1, .42, .9, .56), bar(.74, .52, 1, .92), bar(.12, .88, .88, 1), bar(.76, .0, 1, .28), bar(0, .72, .24, 1)]): d.polygon(flat(640, 684, q), fill=ink)
for q in A()[0]: d.polygon(flat(690, 746, q), fill=ink)
if os.environ.get('LOGO'): bg = Image.new('RGB', im.size, tuple(int(v) for v in base)); bg.paste(im, mask=im); bg.save(os.environ['LOGO'])
logo = np.asarray(im.filter(ImageFilter.GaussianBlur(1)).resize((W_ // 2, H_ // 2), Image.LANCZOS)).astype(float)
# ---- 천: 기모 잔결, 시보리
u = np.linspace(0, 1, S, endpoint=False)[None, :] * np.ones((S, 1)); vv = np.linspace(0, 1, S); v = vv[:, None] * np.ones((1, S))
mel = rng.normal(0, 1, (S, S)); mel = sum(np.roll(np.roll(mel, a, 0), b, 1) for a in range(3) for b in range(3)) / 4
img = base * (1 + .035 * mel)[:, :, None]
def rib(q, k):
    global img; g = .92 + .08 * np.sin(2 * np.pi * k * u); img = np.where(q[:, :, None], img * g[:, :, None], img)
G_ = np.load(sys.argv[2]); X, V = G_['X'], G_['V']; Rn, Cn = X.shape[:2]
hem = X[..., 1].min(); vof = lambda y: np.interp(-y, -X[:, Cn // 2, 1], V[:, Cn // 2])
rib(v <= .02 + .022, 150); rib((v >= vof(hem + .28)) & (v <= .705), 180); rib((v >= .945) & (v <= .965), 60)
for e in (.043, vof(hem + .28)): img = np.where((np.abs(v - e) < .0014)[:, :, None], img * .72, img)      # 시보리 이음선
WB, WH = float(os.environ.get('WB', 0)), float(os.environ.get('WH', .16))
if WB:   # 허리 밴드 시보리
    a_, b_ = vof(WB + WH), vof(WB - WH); rib((v >= a_) & (v <= b_), 150)
    for e in (a_, b_): img = np.where((np.abs(v - e) < .0014)[:, :, None], img * .72, img)
# ---- 글자를 앞 몸판에 비춤
Xc = np.concatenate([X, X[:, :1]], 1); r = np.interp(vv, V[:, 0], np.arange(Rn)); cc = u[0] * Cn
RR, CC = np.meshgrid(r, cc, indexing='ij'); px, py, pz = (map_coordinates(Xc[..., k], [RR, CC], order=1) for k in range(3))
front = (np.abs(u - .5) < .24) & (v >= .02) & (v <= .7)
ds = np.linalg.norm(np.diff(Xc[..., [0, 2]], axis=1), axis=2); arc = np.concatenate([np.zeros((Rn, 1)), np.cumsum(ds, 1)], 1); arc -= arc[:, Cn // 2:Cn // 2 + 1]   # 가로는 천을 따라 잰 길이(옆으로 갈수록 늘어나지 않게)
px = map_coordinates(arc, [RR, CC], order=1)
sc = 1150 / LW; lx, ly = 650 + px * sc, 310 - (py - LY) * sc      # 화면 왼쪽 = -x
q = np.stack([map_coordinates(logo[..., k], [ly, lx], order=1, cval=0) for k in range(4)], -1); a = (q[..., 3:] / 255) * front[..., None]
img = img * (1 - a) + q[..., :3] * (1 + .02 * mel[..., None]) * a
Image.fromarray(np.clip(img, 0, 255).astype('uint8')).transpose(Image.FLIP_TOP_BOTTOM).save(sys.argv[1], quality=88); print(sys.argv[1])
