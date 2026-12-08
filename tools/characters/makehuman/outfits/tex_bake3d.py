# 3D 위치로 그림 칠하기(2026-12-06 K 의상 10, 남자 장교 군복): 옷 json의 삼각형을 그림(uv) 위에 펼쳐 놓고,
# 각 그림 칸이 몸의 어디(x 좌우, y 높이, z 앞뒤)인지 계산해서 주머니·단추·벨트·견장·넥타이를 그 자리에 칠한다.
# (v로 자리를 정하면 V넥처럼 윗선이 기울어진 몸판에서 주머니가 비스듬해짐 — K 의상 9 야상의 흠)
# python3 tex_bake3d.py 옷.json 메시이름 바탕그림.jpg 출력.jpg 디자인(officer_jacket|officer_shirt) [색 바꾸기 KEY=#rrggbb ...]
import json, sys
import numpy as np
from PIL import Image

src, mname, tin, tout, design = sys.argv[1:6]
OPT = dict(a.split('=', 1) for a in sys.argv[6:])
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
m = [x for x in json.load(open(src))['meshes'] if x['name'] == mname][0]
P = np.array(m['pos'], float).reshape(-1, 3); UV = np.array(m['uv'], float).reshape(-1, 2); F = np.array(m['idx']).reshape(-1, 3)
Nn = np.array(m['n'] if 'n' in m else np.zeros(len(P) * 3), float).reshape(-1, 3)
im = np.array(Image.open(tin).convert('RGB'), float); H, W = im.shape[:2]

GOLD, GOLDD = hx(OPT.get('GOLD', '#c9a243')), hx(OPT.get('GOLDD', '#7a5c1c'))


def box(x, y, x0, x1, y0, y1, e=0.025):   # 사각형 안(1), 테두리 선(2)
    ins = (x >= x0) & (x <= x1) & (y >= y0) & (y <= y1)
    edge = ins & ((x - x0 < e) | (x1 - x < e) | (y - y0 < e) | (y1 - y < e))
    return ins, edge


def officer_jacket(Q, N):
    x, y, z = Q[:, 0], Q[:, 1], Q[:, 2]; ax = np.abs(x); front = z > 0.0
    col = np.zeros((len(Q), 3)); a = np.zeros(len(Q))
    dark = hx(OPT.get('DARK', '#2c321c')); flap = hx(OPT.get('FLAP', '#4b5534')); belt = hx(OPT.get('BELT', '#4a2e1a'))
    def put(mask, c, al=1.0):
        col[mask] = c; a[mask] = al
    # 주머니(가슴 2, 아래 2): 테두리 선 + 뚜껑(조금 밝게) + 뚜껑 단추
    for (x0, x1, y0, y1) in ((0.55, 1.05, 4.3, 4.95), (0.38, 1.0, 1.25, 1.9)):
        ins, edge = box(ax, y, x0, x1, y0, y1); ins &= front; edge &= front
        fl = ins & (y > y1 - 0.2); put(fl, flap); put(edge, dark)
        put(front & (ax > x0) & (ax < x1) & (np.abs(y - (y1 - 0.2)) < 0.018), dark)    # 뚜껑 아래 선
        bx = 0.5 * (x0 + x1); put(front & ((ax - bx) ** 2 + (y - (y1 - 0.11)) ** 2 < 0.045 ** 2), GOLD)
    # 벨트(허리 둘레) + 앞 버클
    B0, B1 = float(OPT.get('BY0', 3.0)), float(OPT.get('BY1', 3.26))
    bl = (y > B0) & (y < B1)
    put(bl, belt); put(bl & ((np.abs(y - B0 - 0.015) < 0.015) | (np.abs(y - B1 + 0.015) < 0.015)), belt * 0.6)
    bk, bke = box(ax, y, 0, 0.14, B0 - 0.04, B1 + 0.04, 0.035); put(front & bk & bke, GOLD); put(front & bk & ~bke, belt * 0.8)
    # 앞 여밈 선 + 금단추 4개(벨트 자리는 건너뜀)
    put(front & (ax < 0.012) & (y < 4.3), dark)
    for by in (4.05, 3.6, 2.6, 2.05):
        d2 = x ** 2 + (y - by) ** 2
        put(front & (d2 < 0.075 ** 2), GOLD); put(front & (d2 < 0.075 ** 2) & (d2 > 0.055 ** 2), GOLDD)
    # 견장(어깨 위): 위를 보는 면에서 어깨 끝~목 옆, 짙은 바탕 + 금 테두리 + 금 줄 2개 + 목 쪽 단추
    top = (N[:, 1] > 0.45) & (ax > 0.75) & (ax < 1.75) & (y > 5.3)
    if top.any():
        zc = np.median(z[top]); ep = top & (np.abs(z - zc) < 0.2)
        put(ep, dark); put(ep & ((np.abs(np.abs(z - zc) - 0.18) < 0.025) | (ax > 1.68)), GOLD)
        for sx in (1.35, 1.48):
            put(ep & (np.abs(ax - sx) < 0.03), GOLD)
        put(ep & ((ax - 0.92) ** 2 + (z - zc) ** 2 < 0.06 ** 2), GOLD)
    # 소매 끝 금줄 두 개(장교 소매 띠): 손목 쪽 높이·팔 위치는 몸 x로 대신 — 팔 아래쪽(y<1.2)이고 바깥(|x|>1.5)
    return col, a


def officer_shirt(Q, N):
    x, y, z = Q[:, 0], Q[:, 1], Q[:, 2]; ax = np.abs(x); front = z > 0
    col = np.zeros((len(Q), 3)); a = np.zeros(len(Q)); tie = hx(OPT.get('TIE', '#3a3f27'))
    ky0, ky1 = float(OPT.get('KY0', 5.6)), float(OPT.get('KY1', 5.88))          # 매듭
    knot = front & (y > ky0) & (y < ky1 - float(OPT.get('KR', 0)) * (ax / 0.11) ** 2) & (ax < 0.07 + 0.04 * (y - ky0) / (ky1 - ky0))   # KR: 매듭 윗선을 둥글게(2026-12-06, 위가 보풀처럼 잘려 보여서)
    t = np.clip((ky0 - y) / 2.6, 0, 1); w = float(OPT.get('TW0', 0.08)) + float(OPT.get('TW1', 0.09)) * t                            # 날: 아래로 갈수록 넓어짐
    tip = ky0 - 2.6
    blade = front & (y <= ky0) & (y > tip - 0.12) & (ax < np.minimum(w, w * (y - (tip - 0.12)) / 0.12 + 0.0))
    col[knot | blade] = tie; a[knot | blade] = 1
    col[knot] = tie * 0.85
    edge = blade & (ax > w - 0.012); col[edge] = tie * 0.7
    return col, a


def belt(Q, N):
    # 얇은 허리띠(2026-12-07 K 의상 14, 롱드레스): BY 가운데 높이, BW 폭, BELT 색, BK 버클(0 없음, 1 금 네모 고리, 2 금 동그라미), CHAIN=1 금 사슬 무늬, TIE=1 앞에서 묶은 끈 매듭
    x, y, z = Q[:, 0], Q[:, 1], Q[:, 2]; ax = np.abs(x); front = z > 0.0
    col = np.zeros((len(Q), 3)); a = np.zeros(len(Q))
    by, bw = float(OPT.get('BY', 3.0)), float(OPT.get('BW', 0.15)); c = hx(OPT.get('BELT', '#1c1a1a'))
    B0, B1 = by - bw / 2, by + bw / 2; bl = (y > B0) & (y < B1) & (ax < float(OPT.get('AXM', 1.6)))
    def put(mask, cc):
        col[mask] = cc; a[mask] = 1
    if OPT.get('CHAIN') == '1':
        ang = np.arctan2(x, z); ph = (ang * float(OPT.get('LINKS', 34)) / (2 * np.pi)) % 1.0
        put(bl, GOLD); put(bl & ((ph < 0.12) | (np.abs(y - by) < bw * 0.12)), GOLDD)
    else:
        put(bl, c); e = float(OPT.get('EDGE', 0.012))
        put(bl & ((y - B0 < e) | (B1 - y < e)), c * 0.6 + 6)
    bk = OPT.get('BK', '0')
    if bk == '1':
        hw, hh, t = float(OPT.get('BKW', 0.11)), bw / 2 + 0.03, 0.022
        ins = front & (ax < hw) & (np.abs(y - by) < hh); inner = ins & (ax < hw - t) & (np.abs(y - by) < hh - t)
        put(ins & ~inner, GOLD); put(ins & ~inner & ((np.abs(ax - hw) < 0.006) | (np.abs(np.abs(y - by) - hh) < 0.006)), GOLDD)
        put(front & (np.abs(x - 0.0) < 0.008) & (np.abs(y - by) < hh - t), GOLD)   # 핀
    elif bk == '2':
        r = bw / 2 + 0.035; d = np.sqrt(x ** 2 + (y - by) ** 2); ring = front & (d < r) & (d > r - 0.03)
        put(ring, GOLD); put(front & (np.abs(d - r) < 0.006), GOLDD)
    if OPT.get('TIE') == '1':    # 앞 가운데 매듭 + 늘어진 끈 두 가닥
        put(front & (ax < 0.07) & (np.abs(y - by) < bw / 2 + 0.02), c * 0.8)
        L = float(OPT.get('TL', 0.9))
        for sx, sk in ((-0.05, -0.06), (0.06, 0.05)):
            xs = sx + sk * (by - y)
            put(front & (y < by) & (y > by - L - sx * 0.6) & (np.abs(x - xs) < bw * 0.28), c * 0.9)
    return col, a


fn = {'belt': belt, 'officer_jacket': officer_jacket, 'officer_shirt': officer_shirt}[design]
for f in F:
    if UV[f, 1].max() > float(OPT.get('VMAX', 0.985)): continue    # 깃·라펠 띠는 칠하지 않음(VMAX=0.79면 소매도 뺌)
    px = UV[f, 0] * W; py = (1 - UV[f, 1]) * H                     # 그림은 위아래 뒤집혀 저장됨
    x0, x1 = int(np.floor(px.min())), int(np.ceil(px.max())); y0, y1 = int(np.floor(py.min())), int(np.ceil(py.max()))
    if x1 - x0 > W / 2: continue                                   # 이음매를 가로지르는 삼각형
    gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
    gx, gy = gx.ravel(), gy.ravel()
    d = (py[1] - py[2]) * (px[0] - px[2]) + (px[2] - px[1]) * (py[0] - py[2])
    if abs(d) < 1e-9: continue
    l0 = ((py[1] - py[2]) * (gx - px[2]) + (px[2] - px[1]) * (gy - py[2])) / d
    l1 = ((py[2] - py[0]) * (gx - px[2]) + (px[0] - px[2]) * (gy - py[2])) / d
    l2 = 1 - l0 - l1; ok = (l0 >= -0.02) & (l1 >= -0.02) & (l2 >= -0.02)
    if not ok.any(): continue
    L = np.stack([l0[ok], l1[ok], l2[ok]], 1)
    Q = L @ P[f]; N = L @ Nn[f]; c, al = fn(Q, N)
    ix, iy = np.clip(gx[ok].astype(int), 0, W - 1), np.clip(gy[ok].astype(int), 0, H - 1); s = al > 0
    shade = im[iy[s], ix[s]].mean(1, keepdims=True) / max(im.mean(), 1)   # 바탕 천의 결·주름 명암은 그대로 살림
    im[iy[s], ix[s]] = c[s] * np.clip(shade, 0.85, 1.15)
Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(tout, quality=90)
print('baked', tout)
