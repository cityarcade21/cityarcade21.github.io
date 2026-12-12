# 마녀 몸 그림: python3 paint_witch.py <모델.json> <바탕 피부 png> <출력 skin.jpg>
# 창백한 피부 위에 3D 위치로 칠한다: 검은 바지, 진홍 코르셋(앞 끈), 벨트, 검은 소매(코트 속), 목 초커, 짙은 입술·눈화장.
import os, sys, json, numpy as np
from PIL import Image, ImageFilter
d = json.load(open(sys.argv[1])); BASE = sys.argv[2]; OUT = sys.argv[3]
N = 2048
m = [x for x in d['meshes'] if x['name'] == 'body'][0]
P = np.array(m['pos']); UV = np.array(m['uv']); I = np.array(m['idx']).reshape(-1, 3)
si = np.array(m['skinIndex']).reshape(-1, 4); sw = np.array(m['skinWeight']).reshape(-1, 4)
B = [b['name'] for b in d['bones']]
def wsum(pred):
    ok = np.array([pred(n) for n in B]); return (sw * ok[si]).sum(1)
F = np.stack([wsum(lambda n: n.startswith(('hand', 'index', 'middle', 'ring', 'pinky', 'thumb'))), wsum(lambda n: n == 'head'),
              wsum(lambda n: n.startswith(('thigh', 'calf', 'foot', 'ball'))), wsum(lambda n: n.startswith(('upperarm', 'lowerarm')))], 1)
base = np.asarray(Image.open(BASE).convert('RGB').resize((N, N))).astype(float)
BLACK = np.array([30, 28, 34.]); RED = np.array([150, 18, 40.]); DRED = np.array([84, 8, 22.]); GOLD = np.array([235, 190, 90.])
WAIST, CTOP = 3.05, float(os.environ.get("CTOP", 5.2))   # CTOP: 코르셋 윗선 높이
_u = np.stack([UV[:, 0] * (N - 1), (1 - UV[:, 1]) * (N - 1)], 1).astype(int).clip(0, N - 1); _b = base[_u[:, 1], _u[:, 0]]
_e = np.array([x for x in d['meshes'] if x['name'] == 'eyes'][0]['pos']).reshape(-1, 3); _e = _e[_e[:, 0] > 0]
EY, EX = float(_e[:, 1].mean()), float(_e[:, 0].mean())   # 눈 중심(얼굴 모양이 바뀌어도 화장이 따라가게, 2026-12-11)
_k = (P[:, 1] > EY - 1.0) & (P[:, 1] < EY - 0.3) & (np.abs(P[:, 0]) < 0.3) & (P[:, 2] > 1.0); _r = np.clip(_b[_k, 0] - _b[_k, 1] - 38, 0, None) ** 2
LIPY = float((P[_k, 1] * _r).sum() / _r.sum()); print('lip y', round(LIPY, 3))
def color(p, f, px):
    x, y, z = p[:, 0], p[:, 1], p[:, 2]; hand, head, leg, arm = f.T
    b = base[px[:, 1], px[:, 0]]; c = b.copy()
    body = (hand < .5) & (head < .5)
    tor = body & (arm < .5) & (leg < .5)
    front = z > 0.25
    opn = 0.5 + 0.4 * np.clip((y - 3.0) / 3.0, 0, 1)                      # 코트 앞트임 반폭(paint·gear 같은 식)
    if not os.environ.get('MAKEUP'):   # MAKEUP=1이면 옷은 칠하지 않고 입술·눈화장만(드레스용, 2026-12-11 딥다크9)
        # 코트 속: 팔·등·옆구리·어깨는 검정
        c[body & (arm >= .5)] = BLACK
        c[tor & (y < 6.95) & ~(front & (np.abs(x) < opn - 0.03))] = BLACK
        # 바지
        c[body & (y < WAIST) & (arm < .5)] = BLACK * (0.9 + 0.2 * (b.mean(1, keepdims=True) / 200.))[0:1].mean()
        # 코르셋: 허리 ~ 가슴 위(가운데가 살짝 파인 하트 모양)
        top = CTOP + 0.22 * np.clip(np.abs(x) / 0.75, 0, 1) ** 1.5
        cor = tor & (y >= WAIST) & (y < top)
        ang = np.degrees(np.arctan2(x, z - 0.2))
        bone = (np.abs((ang + 180) % 30 - 15) > 13.6)                           # 세로 뼈대 선
        c[cor] = RED; c[cor & bone] = DRED
        CBW = float(os.environ.get('CBW', 0.07)); CBC = {'black': BLACK, 'dred': DRED}.get(os.environ.get('CBC', 'black'))   # 위 테두리 굵기·색(CBC=none이면 없음, 2026-12-11 마녀7)
        if CBC is not None: c[cor & (y > top - CBW)] = CBC
        lace = cor & front & (np.abs(x) < 0.2)
        c[lace] = DRED
        ph = ((y - WAIST) / 0.32) % 1.0                                          # 앞 끈(X 모양)
        xs = (np.abs(np.abs(x) - 0.2 * np.abs(2 * ph - 1)) < 0.028) | (np.abs(np.abs(x) - 0.2 * (1 - np.abs(2 * ph - 1))) < 0.028)
        c[lace & xs] = np.array([236, 220, 224.])
        # 벨트 + 버클
        belt = body & (arm < .5) & (y > WAIST - 0.3) & (y < WAIST)
        c[belt] = np.array([18, 17, 20.]); c[belt & front & (np.abs(x) < 0.26)] = GOLD
        c[belt & front & (np.abs(x) < 0.15) & (np.abs(y - WAIST + 0.15) < 0.07)] = np.array([18, 17, 20.])
        # 초커 + 붉은 보석
        ch = (head < .9) & (y > 7.18) & (y < 7.36) & (np.abs(x) < 1.0) & (hand < .5) & (arm < .3)
        c[ch] = np.array([14, 13, 16.])
        c[ch & (z > 0.3) & (np.abs(x) < 0.07) & (np.abs(y - 7.27) < 0.06)] = np.array([230, 30, 60.])
    # 입술: 바탕 그림의 붉은 정도만큼 짙은 와인색
    lip = (np.abs(y - LIPY) < 0.19) & (np.abs(x) < 0.42) & (z > 0.95)
    a = np.clip((b[:, 0] - b[:, 1] - 30) / 12., 0, 1) * lip * 0.92 * np.clip(2.2 - 2 * np.sqrt((x / 0.4) ** 2 + ((y - LIPY) / 0.17) ** 2), 0, 1)
    c = c * (1 - a[:, None]) + np.array([104, 10, 36.]) * a[:, None]
    # 눈화장: 눈 둘레를 어둡게
    dd = np.sqrt(((np.abs(x) - EX - 0.05) / 0.30) ** 2 + ((y - EY - 0.05) / 0.15) ** 2)
    a = 0.62 * np.clip(1.35 - dd, 0, 1) * (z > 0.9) * (head > .5)
    c = c * (1 - a[:, None]) + np.array([52, 26, 52.]) * a[:, None]
    return c
img = base.copy(); have = np.ones((N, N), bool)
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
    e = -0.02
    ins = (l0 > e) & (l1 > e) & (l2 > e)
    if not ins.any(): continue
    L = np.stack([l0, l1, l2], 1)[ins]; L = np.clip(L, 0, None); L /= L.sum(1, keepdims=True)
    px = q[ins].astype(int)
    img[px[:, 1], px[:, 0]] = color(L @ P[t], L @ F[t], px)
Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((1024, 1024), Image.LANCZOS).save(OUT, quality=92); print('ok', OUT)
