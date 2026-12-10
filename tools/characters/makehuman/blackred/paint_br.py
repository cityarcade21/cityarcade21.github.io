# 블랙레드 전신 슈트 그림: python3 paint_br.py <br.json> <sys 재료> <출력 skin.jpg>
# 몸 UV 그림을 3D 위치로 칠한다(검은 슈트, 옆구리·다리 바깥 빨간 띠, 벨트, 검은 장갑, 검은 가면, 빨간 두건, 흰 눈).
# 천 결은 기본 재료 young_caucasian_male_special_suit(CC0)의 밝기·테두리를 빌린다.
import sys, json, numpy as np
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
W_hand = wsum(lambda n: n.startswith(('hand', 'index', 'middle', 'ring', 'pinky', 'thumb')))
W_head = wsum(lambda n: n in ('head',))
W_leg = wsum(lambda n: n.startswith(('thigh', 'calf', 'foot', 'ball')))
W_arm = wsum(lambda n: n.startswith(('upperarm', 'lowerarm', 'clavicle')))
F = np.stack([W_hand, W_head, W_leg, W_arm], 1)

# 천 결
st = np.asarray(Image.open(SYS + '/skins/young_caucasian_male_special_suit/young_caucasian_male_special_suit.png').convert('RGB').resize((N, N))).astype(float)
lum = st.mean(2); orange = (st[..., 0] - st[..., 2] > 70) & (st[..., 0] > 120)
dark = lum < 110
det = np.ones((N, N)); med = np.median(lum[dark & ~orange]) if (dark & ~orange).any() else 60
det[dark] = np.clip(1 + 0.9 * (lum[dark] / med - 1), 0.7, 1.35)

BLACK = np.array([30, 30, 36.]); RED = np.array([178, 26, 36.]); DRED = np.array([110, 16, 24.])
WHITE = np.array([246, 246, 240.]); GOLD = np.array([255, 190, 70.]); GLOVE = np.array([22, 22, 26.])
EY = 9.585; EX = 0.31   # 눈 가운데(높이·좌우)

import os
LOOK = dict(rx=0.78, ry=0.92, cy=9.45, yb=8.0, peak=0.0, drape=0.0, puff=0.22, down=0, band=9.25, bandon=1, lens=[0.27, 0.13, -0.10, 0.08], mask='band')
if os.environ.get('BR_LOOK'): LOOK.update(json.load(open(os.environ['BR_LOOK'])))
def hoodS(x, y, z):
    # 후드가 덮는 비율(0~1). 얼굴 앞 타원은 뚫고, 아래 끝은 yb(drape면 어깨·등까지)
    L = LOOK
    if L['down']:   # 후드를 벗어 목·어깨에 걸친 모양: 목 둘레만
        return np.clip((y - 7.55) / 0.2, 0, 1) * np.clip((8.65 - y) / 0.2, 0, 1) * (np.abs(x) < 1.9)
    r = np.sqrt((x / L['rx']) ** 2 + ((y - L['cy']) / L['ry']) ** 2)
    front = np.clip((z - 0.15) / 0.5, 0, 1)
    s = np.where(front > 0, np.clip((r - 1) / 0.25, 0, 1), 1.0)
    yb = L['yb'] - L['drape'] * np.clip((0.55 - z) / 0.6, 0, 1) * np.clip(1 - (np.abs(x) / 2.0) ** 2, 0, 1)
    return np.minimum(s, np.clip((y - yb) / 0.45, 0, 1)) * (np.abs(x) < 2.1)

def color(p, f, px):
    x, y, z = p[:, 0], p[:, 1], p[:, 2]
    hand, head, leg, arm = f.T
    c = np.tile(BLACK, (len(p), 1)) * det[px[:, 1], px[:, 0]][:, None]
    pip = orange[px[:, 1], px[:, 0]] & (hand < .5) & (y < 8.4)
    c[pip] = DRED
    # 옆구리 빨간 띠(몸통): 몸통 둘레 각도로
    tor = (leg < .5) & (arm < .5) & (hand < .5) & (y > 2.6) & (y < 7.7)
    ang = np.degrees(np.arctan2(np.abs(x), z - 0.25))
    c[tor & (ang > 64) & (ang < 104)] = RED
    # 다리 바깥 띠
    lx = np.where(y < -2.3, 1.75, 1.2 + 0.25 * (2.5 - y) / 4.8)  # 다리 가운데 x 어림
    la = np.degrees(np.arctan2(np.abs(x) - lx, z - 0.2))
    c[(leg > .5) & (y < 2.4) & (y > -5.6) & (la > 62) & (la < 108)] = RED
    # 팔 바깥 띠(어깨에서 손목까지 윗면)
    c[(arm > .55) & (hand < .3) & (y > 3.9) & (z < 0.55) & (np.abs(x) > 1.9) & (y - (7.4 - 0.62 * (np.abs(x) - 1.9)) > -0.35)] = RED
    # 배 빨강(2026-12-10 사용자: 5번에 배 부분도 레드): 벨트 위 ~ 가슴 아래, 앞쪽, 가장자리는 둥글게
    bl = LOOK.get('belly', 0)
    if bl == 1:   # 네모: 벨트 위 ~ 가슴 아래
        bw = 0.95 - 0.25 * np.clip((y - 4.9) / 0.9, 0, 1) ** 2
        c[tor & (z > 0.2) & (y > 3.2) & (y < 5.85) & (np.abs(x) < bw)] = RED
    elif bl == 2: # 역삼각(V): 갈비 쪽 넓고 벨트로 좁아짐
        t_ = np.clip((y - 3.2) / 2.8, 0, 1); bw = 0.35 + 0.75 * t_ ** 0.8
        c[tor & (z > 0.2) & (y > 3.2) & (y < 6.0) & (np.abs(x) < bw)] = RED
    elif bl == 3: # 앞판 전체(가슴까지), 옆 띠와 이어짐
        c[tor & (z > 0.0) & (y > 3.2) & (y < 7.3)] = RED
    # 벨트·버클
    belt = (y > 2.85) & (y < 3.25) & (hand < .5) & (arm < .5)
    c[belt] = np.array([44, 40, 40.])
    c[belt & (np.abs(x) < 0.3) & (z > 0.6)] = GOLD
    # 장갑 + 빨간 손목 띠
    c[hand > .5] = GLOVE
    ln = np.linalg.norm(np.stack([np.abs(x) - 4.6, y - 4.55, z - 1.6], 1), axis=1)
    # 머리: 검은 가면
    hd = (y > 8.25) & (hand < .5) & (arm < .5)
    c[hd] = BLACK * 1.05
    # 두건(코 아래 ~ 목): 앞쪽과 옆
    c[(hand < .5) & (y > 7.0) & (hoodS(x, y, z) > 0)] = RED      # 후드 안쪽 살갗도 빨강(후드 가장자리가 들쭉날쭉해도 안 보이게)
    band = hd & (y < LOOK['band']) & (z > -0.35) & (hoodS(x, y, z) <= 0) & (LOOK['bandon'] > 0)
    c[band] = RED
    c[band & (np.abs(y - LOOK['band'] + 0.03) < 0.035)] = DRED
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
