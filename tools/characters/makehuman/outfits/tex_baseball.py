# 야구 유니폼 그림(2026-12-08 K 의상 18): 옷 json의 삼각형을 그림(uv)에 펼쳐 칸마다 3D 위치·uv를 구해 칠한다.
# 저지(bbjs, shirt.py NOCOL): 흰 바탕 + 세로 줄무늬(uv u 둘레) · V넥·소매 끝 테두리 · 앞 여밈·단추 · 가슴 'Kay' · 앞 9 · 등 KAY + 9
# 바지(bbpt): 흰 바탕 + 세로 줄무늬 · 허리 벨트·버클 · 종아리 아래 긴 양말(흰 줄 2개)
# 사용: python3 tex_baseball.py 옷.json bbjs|bbpt 출력.jpg [BASE=#f3f1ea NAVY=#24315c RED=#b8323a]
import json, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

src, mname, tout = sys.argv[1:4]
OPT = dict(a.split('=', 1) for a in sys.argv[4:])
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
BASE, NAVY, RED = hx(OPT.get('BASE', '#f3f1ea')), hx(OPT.get('NAVY', '#24315c')), hx(OPT.get('RED', '#b8323a'))
WHITE = hx('#f6f5f0'); SILVER = hx('#c9c6bd')
m = [x for x in json.load(open(src))['meshes'] if x['name'] == mname][0]
P = np.array(m['pos'], float).reshape(-1, 3); UV = np.array(m['uv'], float).reshape(-1, 2); F = np.array(m['idx']).reshape(-1, 3)
S = 1024; rng = np.random.default_rng(7)
n = np.array(Image.fromarray(rng.normal(128, 40, (S, S)).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0)), float)
grain = 1 + 0.025 * (n - 128) / 40
im = np.ones((S, S, 3)) * BASE


def textmask(txt, font, size, W=1200, H=400):
    f = ImageFont.truetype(font, size); img = Image.new('L', (W, H), 0); d = ImageDraw.Draw(img)
    bb = d.textbbox((0, 0), txt, font=f); d.text(((W - bb[2] - bb[0]) / 2, (H - bb[3] - bb[1]) / 2), txt, font=f, fill=255)
    a = np.array(img) > 128; ys, xs = np.nonzero(a); return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


GC = {}


def stamp(mask, x, y, x0, x1, y0, y1, grow=0):
    """(x,y)가 [x0,x1]×[y0,y1] 상자 안 글자 모양이면 True(grow 칸만큼 굵게)"""
    if grow:
        kk = (id(mask), grow)
        if kk not in GC: GC[kk] = np.array(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(grow))) > 128
        mask = GC[kk]
    h, w = mask.shape
    gx = ((x - x0) / (x1 - x0) * (w - 1)).round().astype(int); gy = ((y1 - y) / (y1 - y0) * (h - 1)).round().astype(int)
    ins = (gx >= 0) & (gx < w) & (gy >= 0) & (gy < h); r = np.zeros(len(x), bool)
    r[ins] = mask[gy[ins], gx[ins]]; return r


SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf'; BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
KAY = textmask('Kay', SERIF, 300); NUM = textmask('9', BOLD, 300); KAYB = textmask('KAY', BOLD, 300)
YV = float(OPT.get('YV', 5.3))


def jersey(Q, uv):
    x, y, z = Q[:, 0], Q[:, 1], Q[:, 2]; u, v = uv[:, 0], uv[:, 1]; ax = np.abs(x)
    col = np.tile(BASE, (len(Q), 1)); sleeve = v > 0.79; torso = ~sleeve
    K = np.where(sleeve, 20, 48); fr = (u * K) % 1
    col[np.abs(fr - 0.5) < 0.045] = BASE * 0.45 + NAVY * 0.55
    front = z > 0.25; back = z < -0.2
    pip = torso & (v < 0.034); col[pip] = NAVY                                      # V넥 테두리
    col[sleeve & (v > 0.962)] = NAVY                                                # 소매 끝
    col[front & torso & (ax < 0.028) & (y < YV)] = NAVY * 0.9                        # 앞 여밈선
    for by in np.arange(YV - 0.4, float(OPT.get('BTN', 2.2)), -0.5):
        col[front & torso & (x ** 2 + (y - by) ** 2 < 0.045 ** 2) & (ax > 0.0)] = NAVY
    k = front & torso & stamp(KAY, x, y, -0.95, 0.95, 3.75, 4.45, 9); col[k] = RED  # 글자 테두리 빨강
    k = front & torso & stamp(KAY, x, y, -0.95, 0.95, 3.75, 4.45); col[k] = NAVY
    k = front & torso & stamp(NUM, x, y, -0.95, -0.62, 3.05, 3.55, 7); col[k] = NAVY
    k = front & torso & stamp(NUM, x, y, -0.95, -0.62, 3.05, 3.55); col[k] = RED
    k = back & torso & stamp(KAYB, -x, y, -0.6, 0.6, 5.05, 5.35); col[k] = NAVY
    k = back & torso & stamp(NUM, -x, y, -0.45, 0.45, 3.2, 4.75, 11); col[k] = RED
    k = back & torso & stamp(NUM, -x, y, -0.45, 0.45, 3.2, 4.75); col[k] = NAVY
    return col


def pants(Q, uv):
    x, y, z = Q[:, 0], Q[:, 1], Q[:, 2]; u = uv[:, 0]; ax = np.abs(x)
    col = np.tile(BASE, (len(Q), 1)); fr = (u * 26) % 1
    col[np.abs(fr - 0.5) < 0.05] = BASE * 0.45 + NAVY * 0.55
    B0 = float(OPT.get('BY0', 2.12)); belt = y > B0; col[belt] = NAVY * 0.8
    col[belt & (z > 0.3) & (ax < 0.13)] = SILVER; col[belt & (z > 0.3) & (ax < 0.07) & (y > B0 + 0.07) & (y < 2.38)] = NAVY * 0.8
    for lx in (0.45, 1.05):                                                         # 벨트 고리
        col[(y > B0 - 0.05) & (np.abs(ax - lx) < 0.035) & (z > 0.2)] = BASE * 0.9
    SY = float(OPT.get('SOCK', -4.3)); sock = y < SY; col[sock] = NAVY
    col[sock & (((y < SY - 0.12) & (y > SY - 0.2)) | ((y < SY - 0.3) & (y > SY - 0.38)))] = WHITE
    return col


fn = {'bbjs': jersey, 'bbdr': jersey, 'bbpt': pants}[mname]
for f in F:
    px = UV[f, 0] * S; py = (1 - UV[f, 1]) * S
    x0, x1 = int(np.floor(px.min())), int(np.ceil(px.max())); y0, y1 = int(np.floor(py.min())), int(np.ceil(py.max()))
    if x1 - x0 > S / 2: continue
    gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5); gx, gy = gx.ravel(), gy.ravel()
    d = (py[1] - py[2]) * (px[0] - px[2]) + (px[2] - px[1]) * (py[0] - py[2])
    if abs(d) < 1e-9: continue
    l0 = ((py[1] - py[2]) * (gx - px[2]) + (px[2] - px[1]) * (gy - py[2])) / d
    l1 = ((py[2] - py[0]) * (gx - px[2]) + (px[0] - px[2]) * (gy - py[2])) / d
    l2 = 1 - l0 - l1; ok = (l0 >= -0.05) & (l1 >= -0.05) & (l2 >= -0.05)
    if not ok.any(): continue
    L = np.stack([l0[ok], l1[ok], l2[ok]], 1)
    c = fn(L @ P[f], L @ UV[f])
    ix, iy = np.clip(gx[ok].astype(int), 0, S - 1), np.clip(gy[ok].astype(int), 0, S - 1)
    im[iy, ix] = c
im *= grain[:, :, None]
Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(tout, quality=90)
print('baked', tout)
