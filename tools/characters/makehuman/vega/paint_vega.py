# 베가 몸 그림: python3 paint_vega.py <r.json> <sys 재료> <출력 skin.jpg>
# 몸 UV 그림을 3D 위치로 칠한다(분홍 피부, 어두운 보라 슈트 + 호박색 띠, 왼팔(+x)은 은색 금속, 머리 오른쪽 은판, 오른눈 둘레 호박색 고리).
# 피부 결은 기본 재료 young_caucasian_female(CC0)의 밝기, 천 결은 special_suit(CC0)의 밝기를 빌린다.
import sys, json, os, numpy as np
from PIL import Image, ImageFilter
d = json.load(open(sys.argv[1])); SYS = sys.argv[2]; OUT = sys.argv[3]
N = 2048
m = [x for x in d['meshes'] if x['name'] == 'body'][0]
P = np.array(m['pos']); UV = np.array(m['uv']); I = np.array(m['idx']).reshape(-1, 3)
si = np.array(m['skinIndex']).reshape(-1, 4); sw = np.array(m['skinWeight']).reshape(-1, 4)
B = [b['name'] for b in d['bones']]; BH = {b['name']: np.array(b['head']) for b in d['bones']}
def wsum(pred):
    ok = np.array([pred(n) for n in B])
    return (sw * ok[si]).sum(1)
FING = ('hand', 'index', 'middle', 'ring', 'pinky', 'thumb')
W_hand = wsum(lambda n: n.startswith(FING))
W_head = wsum(lambda n: n in ('head',))
W_leg = wsum(lambda n: n.startswith(('thigh', 'calf', 'foot', 'ball')))
W_arm = wsum(lambda n: n.startswith(('upperarm', 'lowerarm')))
F = np.stack([W_hand, W_head, W_leg, W_arm], 1)
LOOK = dict(body='suit', armor=[176, 184, 198], armor2=[176, 184, 198], line=[62, 68, 82], jaw=0, lip=[118, 52, 128], skin=[200, 112, 196], suit=[38, 28, 64], trim=[255, 190, 70], crest=0.2, crestcol='w', plate=1, ring=1, seams=1)
if os.environ.get('VG_LOOK'): LOOK.update(json.load(open(os.environ['VG_LOOK'])))
def lum_of(path):
    a = np.asarray(Image.open(path).convert('RGB').resize((N, N))).astype(float); return a
sk = lum_of(SYS + '/skins/young_caucasian_female/young_lightskinned_female_diffuse.png')
sl = sk.mean(2); sdet = np.clip(sl / np.median(sl[sl > 40]), 0.55, 1.2)
lipq = np.clip(((sk[..., 0] - sk[..., 1]) - 62) / 30, 0, 1)        # 입술·젖꼭지처럼 붉은 곳
st = lum_of(SYS + '/skins/young_caucasian_female_special_suit/young_caucasian_female_special_suit.png')
tl = st.mean(2); dk = tl < 110; det = np.ones((N, N)); det[dk] = np.clip(1 + 0.9 * (tl[dk] / np.median(tl[dk]) - 1), 0.7, 1.35)
SKIN = np.array(LOOK['skin'], float); SUIT = np.array(LOOK['suit'], float); TRIM = np.array(LOOK['trim'], float)
PLUM = np.array(LOOK['lip'], float); SIL = np.array([176, 184, 198.]); STEEL = np.array([62, 68, 82.]); WHITE = np.array([244, 241, 250.])
EY = 8.12; EX = 0.3
SH = BH['upperarm_l']; EL = BH['lowerarm_l']; HA = BH['hand_l']

def color(p, f, px):
    x, y, z = p[:, 0], p[:, 1], p[:, 2]
    hand, head, leg, arm = f.T
    sd = sdet[px[:, 1], px[:, 0]][:, None]; lq = lipq[px[:, 1], px[:, 0]]
    c = SKIN * sd
    c = c * (1 - lq[:, None]) + PLUM * 0.9 * lq[:, None] * (y > 7.0)[:, None] + c * (lq * (y <= 7.0))[:, None]
    dt = det[px[:, 1], px[:, 0]][:, None]
    # 슈트: 목선 아래 몸통·다리·오른팔(-x)
    vneck = 6.35 - 1.0 * np.clip(1 - np.abs(x) / 0.85, 0, 1) * (z > 0.2)
    body = (head < .5) & (hand < .5) & (y < np.where(z > 0.2, vneck, 6.55))
    c[body] = (SUIT * dt)[body]
    col = (head < .5) & (hand < .5) & (arm < .5) & (z > 0.2) & (y < vneck + 0.02) & (y > vneck - 0.16) & (np.abs(x) < 1.25)
    c[col] = TRIM
    tor = (leg < .5) & (arm < .5) & (hand < .5) & (y > 1.7) & (y < 5.6)
    ang = np.degrees(np.arctan2(np.abs(x), z - 0.1))
    c[tor & (ang > 72) & (ang < 96)] = TRIM
    lx = np.where(y < -2.3, 1.5, 1.0 + 0.25 * (2.5 - y) / 4.8)
    la = np.degrees(np.arctan2(np.abs(x) - lx, z - 0.25))
    c[(leg > .5) & (y < 1.7) & (la > 70) & (la < 100)] = TRIM
    belt = (y > 2.15) & (y < 2.5) & (hand < .5) & (arm < .5)
    c[belt] = np.array([20, 18, 28.])
    c[belt & (np.abs(x) < 0.26) & (z > 0.5)] = TRIM
    # 오른손(-x) 손목 띠
    # 왼팔(+x) 금속: 어깨부터 손끝까지
    q = p - SH; s = np.linalg.norm(q, axis=1); metal = (x > 0) & ((arm > .5) | (hand > .5)) & (x > SH[0] - 0.1)
    c[metal] = (SIL * (0.82 + 0.18 * dt))[metal]
    le = np.linalg.norm(EL - SH); lh = le + np.linalg.norm(HA - EL)
    for a_, w_ in ((0.55, .07), (le - 0.25, .06), (le + 0.2, .09), (le + 0.9, .05), (lh - 0.25, .09)):
        c[metal & (np.abs(s - a_) < w_)] = STEEL
    c[metal & (s < 0.42)] = STEEL
    c[metal & (hand > .5) & (np.abs(s - lh - 0.75) < .04)] = STEEL
    if LOOK['body'] != 'suit':   # 온몸 기계(2026-12-11 사용자: 피부는 보라색에 온몸 사이보그): 목 아래 전부 금속판 + 마디
        A = np.array(LOOK['armor'], float); A2 = np.array(LOOK['armor2'], float); LN = np.array(LOOK['line'], float)
        sh = (0.9 + 0.1 * sd)
        below = (head < .5) & (y < 7.42)
        c[below] = (A * sh)[below]
        tor = (leg < .5) & (arm < .5) & (hand < .5) & (y < 6.6) & (y > 0.95)
        c[tor] = (A2 * sh)[tor]
        ang = np.degrees(np.arctan2(np.abs(x), z - 0.1))
        side = tor & (ang > 68) & (ang < 100) & (y < 5.6); c[side] = (A * sh)[side]
        c[tor & (y < 5.6) & ((np.abs(ang - 68) < 1.6) | (np.abs(ang - 100) < 1.6))] = LN
        fr = tor & (z > 0.1) & (ang < 68)
        for yy in (5.0, 4.25, 3.5): c[fr & (np.abs(y - yy - 0.12 * np.abs(x)) < 0.028)] = LN
        c[fr & (np.abs(x) < 0.022) & (y < 5.0)] = LN
        vn = 6.3 - 0.9 * np.clip(1 - np.abs(x) / 0.85, 0, 1)
        c[tor & (z > 0.2) & (np.abs(y - vn) < 0.07) & (np.abs(x) < 1.2)] = TRIM
        if LOOK.get('plates'):   # 배: 속 뼈대 갈비 줄
            ab = tor & (y > 2.5) & (y < 4.75); c[ab] = (A2 * (0.75 + 0.6 * ((y[ab] * 4.5) % 1 < 0.3))[:, None]); c[ab & (np.abs(x) < 0.16) & (z > 0.3)] = STEEL
        bk = tor & (z < 0.0) & (np.abs(x) < 0.14); c[bk] = STEEL; c[bk & ((y * 2.6) % 1 < 0.16)] = LN
        belt = (y > 2.15) & (y < 2.5) & (hand < .5) & (arm < .5); c[belt] = STEEL; c[belt & (np.abs(x) < 0.26) & (z > 0.5)] = TRIM
        nk = (head < .5) & (y > 6.5) & (y <= 7.42) & (np.abs(x) < 1.0); c[nk] = STEEL * (1.25 - 0.45 * ((y[nk] * 6) % 1 < 0.3))[:, None]
        for sg in (1, -1):
            S_ = SH * np.array([sg, 1, 1]); s = np.linalg.norm(p - S_, axis=1)
            ar = (sg * x > 0) & ((arm > .5) | (hand > .5)) & (sg * x > SH[0] - 0.1)
            le = np.linalg.norm(EL - SH); lh = le + np.linalg.norm(HA - EL)
            for a_, w_ in ((0.55, .07), (le - 0.25, .06), (le + 0.2, .09), (le + 0.9, .05), (lh - 0.25, .09)): c[ar & (np.abs(s - a_) < w_)] = STEEL
            c[ar & (s < 0.42)] = STEEL
            c[ar & (hand > .5) & (np.abs(s - lh - 0.75) < .04)] = STEEL
            c[ar & (np.abs(s - (0.55 + le - 0.25) / 2) < .022)] = LN
        lg = leg > .5
        c[lg & (np.abs(y + 2.95) < 0.3)] = STEEL
        c[lg & (y > 0.75) & (y < 1.05)] = STEEL
        for yy in (-0.4, -1.6, -4.1, -5.0): c[lg & (np.abs(y - yy) < 0.028)] = LN
        lx = np.where(y < -2.3, 1.5, 1.0 + 0.25 * (2.5 - y) / 4.8); la = np.degrees(np.arctan2(np.abs(x) - lx, z - 0.25))
        c[lg & (y < 0.6) & (np.abs(y + 2.95) > 0.3) & (la > 80) & (la < 92)] = TRIM
    hd = head > .5
    if LOOK['jaw']:
        jl = 7.5 + 0.75 * np.clip((0.75 - z) / 1.0, 0, 1)
        c[hd & (y < jl)] = SIL; c[hd & (np.abs(y - jl) < 0.022)] = STEEL
    cr = hd & (np.abs(x) < LOOK['crest'] - 0.03) & (((z > 0.2) & (y > 8.72)) | ((z <= 0.2) & (y > 7.75)))
    c[cr] = WHITE if LOOK['crestcol'] == 'w' else TRIM
    if LOOK['plate']:
        px_ = np.abs(x) if LOOK['plate'] == 2 else -x
        pl = hd & (px_ > LOOK['crest'] + 0.03) & (y > 8.34 + 0.75 * np.clip(z - 0.35, 0, 2) - 0.3 * np.clip(-z, 0, 1)) & (y > 7.95)
        c[pl] = (SIL * 0.97)[None]
        edge = hd & (px_ > LOOK['crest'] + 0.03) & ~pl & (y > 8.27 + 0.75 * np.clip(z - 0.35, 0, 2) - 0.3 * np.clip(-z, 0, 1)) & (y > 7.9)
        c[edge] = STEEL
    if LOOK['ring']:
        r = np.sqrt((x + EX) ** 2 + ((y - EY) * 1.15) ** 2)
        c[hd & (z > 0.6) & (r > 0.255) & (r < 0.295)] = TRIM
    if LOOK['seams']:
        for sg in (1, -1):
            ln = np.abs((y - 7.78) - 0.28 * (sg * x - 0.3)) < 0.016
            c[hd & (z > 0.5) & ln & (sg * x > 0.34) & (sg * x < 0.78)] = PLUM * 0.75
    return c

img = np.zeros((N, N, 3)); have = np.zeros((N, N), bool)
U = np.stack([UV[:, 0] * (N - 1), (1 - UV[:, 1]) * (N - 1)], 1)
for t in I:
    a, b, cc = U[t]
    x0, y0 = np.floor(np.minimum(np.minimum(a, b), cc) - 1).astype(int).clip(0, N - 1)
    x1, y1 = np.ceil(np.maximum(np.maximum(a, b), cc) + 1).astype(int).clip(0, N - 1)
    gx, gy = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1))
    q = np.stack([gx.ravel() + .5, gy.ravel() + .5], 1)
    v0, v1 = b - a, cc - a; den = v0[0] * v1[1] - v1[0] * v0[1]
    if abs(den) < 1e-9: continue
    w = q - a; l1 = (w[:, 0] * v1[1] - v1[0] * w[:, 1]) / den; l2 = (v0[0] * w[:, 1] - w[:, 0] * v0[1]) / den; l0 = 1 - l1 - l2
    e = -1e-4   # 삼각형 안만 칠함(넓히면 이웃을 잘못 덮어 테두리가 들쭉날쭉해짐). 이음매 틈은 아래에서 메움
    ins = (l0 > e) & (l1 > e) & (l2 > e)
    if not ins.any(): continue
    L = np.stack([l0, l1, l2], 1)[ins]; L = np.clip(L, 0, None); L /= L.sum(1, keepdims=True)
    p = L @ P[t]; f = L @ F[t]; px = q[ins].astype(int)
    img[px[:, 1], px[:, 0]] = color(p, f, px); have[px[:, 1], px[:, 0]] = True
# 빈 곳 메우기(UV 이음매 번짐 방지)
im = Image.fromarray(img.astype(np.uint8)); mk = Image.fromarray((have * 255).astype(np.uint8))
for _ in range(10):
    blur = np.asarray(im.filter(ImageFilter.MaxFilter(3))).astype(float)
    mh = np.asarray(mk.filter(ImageFilter.MaxFilter(3))) > 0
    a = np.asarray(im).astype(float); a[~have & mh] = blur[~have & mh]; have = have | mh
    im = Image.fromarray(a.astype(np.uint8)); mk = Image.fromarray((have * 255).astype(np.uint8))
im = im.resize((1024, 1024), Image.LANCZOS); im.save(OUT, quality=92); print('ok', OUT)
