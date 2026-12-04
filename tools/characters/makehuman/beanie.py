# 챙 없는 흰 비니로 야구모자를 바꾼다. 기본은 얇은 면 천 비니(눈썹 위까지 깊게, 머리에 붙게), TEX=knit이면 니트 (2026-12-04 사용자 요청)
# python3 beanie.py 입력.json 출력.json   (그림 beanie.jpg를 입력과 같은 폴더에 쓴다)
# 머리(몸 머리 부분 + 머리카락) 바깥 껍데기를 방향마다 재고 OFF만큼 띄워 씌운다. 아래쪽 CUFF_H 높이는 접은 단이라 더 두껍다.
# 이름은 'cap' 그대로 둔다(줄이기·가림 계산·보기 스크립트가 이 이름을 쓴다).
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SRC, DST = sys.argv[1], sys.argv[2]
OFF = float(os.environ.get('OFF', '0.025'))       # 머리 껍데기에서 띄우는 거리(0.1m 단위)
CUFF = float(os.environ.get('CUFF', '0.0'))     # 접은 단이 더 두꺼운 만큼
CUFF_H = float(os.environ.get('CUFF_H', '0.25')) # 접은 단(니트) 또는 밑단(천) 높이
FRONT, BACK = float(os.environ.get('FRONT', '7.79')), float(os.environ.get('BACK', '7.30'))  # 모자 아래 끝 높이(이마, 뒤통수)
CROWN = float(os.environ.get('CROWN', '0.05'))   # 정수리 쪽을 살짝 더 띄우는 만큼
COLOR = os.environ.get('COLOR', '222226')        # 천 색(16진수). 검정(2026-12-04 사용자 선택), 흰색은 f4f2ee
TEX = os.environ.get('TEX', 'jersey')              # jersey: 얇은 면 천(기본, 2026-12-04 사용자: 두꺼운 털모자 말고 얇은 천 비니) / knit: 니트

M = json.load(open(SRC)); g = lambda n: next(p for p in M['meshes'] if p['name'] == n)
H = g('hair'); hp = np.array(H['pos']); B = np.array(g('body')['pos'])
E = np.concatenate([B[B[:, 1] > 7.3], hp[hp[:, 1] > 7.3]]); c = np.array([0, 7.55, 0.30])
V = E - c; dist = np.linalg.norm(V, axis=1); U = V / dist[:, None]


def env(d):
    s = (U @ d) > np.cos(np.radians(11))
    return dist[s].max() if s.any() else 0.9


def yedge(t): return (FRONT + BACK) / 2 + (FRONT - BACK) / 2 * np.cos(t)


NT, NP = 72, 24; th = np.linspace(-np.pi, np.pi, NT + 1)   # theta 0 = 앞(+z)
P = np.zeros((NT + 1, NP, 3))
for i, t in enumerate(th):
    ph_e = 2.2
    for ph in np.linspace(0.05, 2.2, 220):
        d = np.array([np.sin(ph) * np.sin(t), np.cos(ph), np.sin(ph) * np.cos(t)])
        if c[1] + (env(d) + OFF) * d[1] <= yedge(t): ph_e = ph; break
    for j in range(NP):
        ph = ph_e * j / (NP - 1); d = np.array([np.sin(ph) * np.sin(t), np.cos(ph), np.sin(ph) * np.cos(t)])
        P[i, j] = c + (env(d) + OFF + CROWN * np.cos(ph) ** 2) * d
for _ in range(4):  # 울퉁불퉁한 반지름을 고르게(바깥으로만)
    R = np.linalg.norm(P - c, axis=2); Rs = R.copy()
    Rs[:, 1:-1] = np.maximum(R[:, 1:-1], (R[:, :-2] + R[:, 2:] + np.roll(R, 1, 0)[:, 1:-1] + np.roll(R, -1, 0)[:, 1:-1]) / 4)
    P = c + (P - c) / R[..., None] * Rs[..., None]
P[:, 0] = P[:, 0].mean(0); P[-1] = P[0]
# 접은 단: 아래 끝에서 CUFF_H 안쪽은 더 두껍게(위 끝은 둥글게 접힌 모양)
ye = np.array([yedge(t) for t in th])[:, None]; h = P[..., 1] - ye
k = 1 - np.clip((h - CUFF_H) / 0.07, 0, 1); k = k * k * (3 - 2 * k)
dirxz = P - c; dirxz[..., 1] = 0; dirxz /= np.maximum(np.linalg.norm(dirxz, axis=-1, keepdims=True), 1e-9)
P = P + dirxz * (CUFF * k)[..., None]
# 아래 끝 안으로 말린 두께 한 줄
lip = P[:, -1] - dirxz[:, -1] * (OFF + CUFF) * 0.9 + np.array([0, 0.02, 0])
P = np.concatenate([P, lip[:, None]], axis=1); NPL = NP + 1
hmax = (P[..., 1] - ye).max(1, keepdims=True); hh = np.clip(P[..., 1] - ye, 0, None)
V_ = np.where(hh < CUFF_H, 0.3 * hh / CUFF_H, 0.3 + 0.7 * (hh - CUFF_H) / np.maximum(hmax - CUFF_H, 1e-6)); V_[:, -1] = 0
UV = np.stack([np.repeat(((th + np.pi) / (2 * np.pi))[:, None], NPL, 1), V_], -1)
pos = P.reshape(-1, 3); uv = UV.reshape(-1, 2); idx = []
q = lambda i, j: i * NPL + j
for i in range(NT):
    for j in range(NPL - 1): idx += [q(i, j), q(i, j + 1), q(i + 1, j + 1), q(i, j), q(i + 1, j + 1), q(i + 1, j)]
# 모자 속으로 들어가는 머리카락은 모자 안쪽으로 눌러 둔다(뚫고 나오지 않게)
CR = pos - c; cd = np.linalg.norm(CR, axis=1); cu = CR / cd[:, None]
for n in range(len(hp)):
    v = hp[n] - c; r = np.linalg.norm(v); u = v / r; j = np.argmax(cu @ u)
    if cu[j] @ u > 0.995 and hp[n, 1] > yedge(np.arctan2(u[0], u[2])) - 0.02 and r > cd[j] - 0.02: hp[n] = c + u * (cd[j] - 0.025)
H['pos'] = hp.tolist()
si = np.array(H['skinIndex']).reshape(-1, 4); sw = np.array(H['skinWeight']).reshape(-1, 4)
nn = np.argmin(((pos[:, None, :] - hp[None]) ** 2).sum(2), axis=1)
# 그림. TEX=knit: 흰 니트 골(세로 줄)과 접은 단. TEX=jersey: 얇은 면 천(매끈), 여섯 조각 박음선, 밑단 박음질
W = 1024; x = np.arange(W) / W; y = np.arange(W) / W; v = 1 - y[:, None]
if TEX == 'knit':
    rib = 0.5 + 0.5 * np.cos(2 * np.pi * x * 90)
    base = 236 - 16 * rib[None, :] ** 2
    fold = np.exp(-((v - 0.3) / 0.012) ** 2) * 28 + np.exp(-((v - 0.0) / 0.02) ** 2) * 18
    img = np.clip(base - fold, 0, 255)
else:
    du = np.abs(((x * 6) % 1) - 0.5)[None, :]                       # 박음선 자리에서 0.5
    seam = np.exp(-((0.5 - du) / 0.004) ** 2) * 22 * (v > 0.3)       # 여섯 조각이 정수리에서 모인다
    seam += np.exp(-((0.5 - du) / 0.012) ** 2) * 6 * (v > 0.3)      # 박음선 옆 옅은 그늘
    hem = np.exp(-((v - 0.3) / 0.006) ** 2) * 16 + np.exp(-((v - 0.0) / 0.03) ** 2) * 10
    stitch = (np.exp(-((v - 0.27) / 0.003) ** 2) * ((x * 160) % 1 < 0.55)[None, :]) * 14
    img = np.clip(244 - seam - hem - stitch + 0 * x[None, :], 0, 255)
col = np.array([int(COLOR[i:i+2], 16) for i in (0, 2, 4)], float)  # 천 색. 흰 그림의 밝기를 색에 곱한다
rgb = np.clip((img / 244)[..., None] * col, 0, 255).astype(np.uint8)
im = Image.fromarray(rgb).filter(ImageFilter.GaussianBlur(0.6))
noise = (np.random.default_rng(7).normal(0, 3 if TEX == 'knit' else 1.5, (W, W))).astype(np.int16)
im = Image.fromarray(np.clip(np.asarray(im).astype(np.int16) + noise[..., None], 0, 255).astype(np.uint8))
im.save(os.path.join(os.path.dirname(os.path.abspath(DST)), 'beanie.jpg'), quality=90)
M['meshes'] = [m for m in M['meshes'] if m['name'] != 'cap'] + [{
    'name': 'cap', 'pos': pos.tolist(), 'uv': uv.tolist(), 'idx': idx, 'tex': 'beanie.jpg', 'alpha': False, 'order': 0,
    'skinIndex': si[nn].reshape(-1).tolist(), 'skinWeight': sw[nn].reshape(-1).tolist()}]
json.dump(M, open(DST, 'w'), separators=(',', ':'))
print('beanie verts', len(pos), 'tris', len(idx) // 3)
