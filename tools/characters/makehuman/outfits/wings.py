# 천사 날개(2026-12-07 K 의상 15, 런웨이 모델 시안): 등 뒤에 큰 깃털 날개 한 쌍을 옷 json에 조각으로 더한다.
# python3 wings.py 기본몸.json 옷.json 출력.json   (그림: WTEX, 투명 png — 같이 만드는 그림은 WTEX 이름 그대로 저장)
# 모양: 앞쪽 날개뼈 선 L(u)(u 0 뿌리 ~ 1 끝, 위로 둥글게 솟았다 끝은 조금 내려옴) + 아래로 내려오는 깃 길이 h(u). 깃 끝 모양·층은 그림(알파)으로.
# 조절값: WX 펼친 폭 · WUP 솟는 높이 · WY 뿌리 높이 · WH0·WH1 뿌리·끝 깃 길이 · WBACK 끝이 뒤로 젖힌 정도 · NF 깃 수
import json, os, sys
import numpy as np
from PIL import Image
from garment import Body, mesh_json

SRC, OUTF, DST = sys.argv[1:4]
E = lambda k, d: float(os.environ.get(k, d))
M = json.load(open(SRC)); B = Body(M); O = json.load(open(OUTF))
bi = {b['name']: i for i, b in enumerate(M['bones'])}
WTEX = os.environ.get('WTEX', 'wings.png')

# 등 뒤 자리: 날개뼈 높이에서 등 겉면 z
WY = E('WY', 4.9)
bk = B.P[(np.abs(B.P[:, 1] - WY) < 0.1) & (np.abs(B.P[:, 0]) < 0.5) & ~B.isarm]
z0 = bk[:, 2].min() - E('WGAP', 0.15)

NU, NV = 40, 24
u = np.linspace(0, 1, NU); v = np.linspace(0, 1, NV)
P, UV, F = [], [], []
for sx in (1, -1):
    o = len(P)
    for j, vv in enumerate(v):
        for i, uu in enumerate(u):
            lx = sx * (E('WX0', 0.3) + E('WX', 3.0) * uu)
            ly = WY + E('WUP', 2.6) * np.sin(uu * np.pi * 0.75)
            lz = z0 - E('WBACK', 1.0) * uu ** 1.5
            h = E('WH0', 2.4) + (E('WH1', 4.4) - E('WH0', 2.4)) * uu - 1.2 * uu * (1 - uu)
            d = np.array([sx * 0.35 * uu, -1.0, -0.12 - 0.1 * uu]); d /= np.linalg.norm(d)
            p = np.array([lx, ly, lz]) + d * h * vv
            p[2] -= 0.25 * np.sin(np.pi * vv) * (0.3 + uu)   # 깃 면이 살짝 오목
            P.append(p); UV.append([uu if sx > 0 else 1 - uu, 1 - vv])
    for j in range(NV - 1):
        for i in range(NU - 1):
            a = o + j * NU + i; b = a + 1; c = a + NU; d_ = c + 1
            F += [[a, c, b], [b, c, d_]] if sx > 0 else [[a, b, c], [b, d_, c]]
P = np.array(P); UV = np.array(UV); F = np.array(F)
W = np.zeros((len(P), B.NB)); W[:, bi['spine_03']] = 1
O['meshes'].append(mesh_json('wings', P, UV, F, W, B.NB, WTEX, {'rough': 0.8, 'double': True, 'alpha': True}))
json.dump(O, open(DST, 'w'), separators=(',', ':'))

# 깃털 그림: u(가로) 뿌리→끝, v(세로) 위 날개뼈(1) → 아래 깃 끝(0). 층 3줄(작은 깃 → 큰 깃), 깃마다 뾰족한 끝 + 가운데 깃대 + 결
if os.environ.get('WMAKE', '1') == '1':
    S = int(E('WS', 1024)); yy, xx = np.mgrid[0:S, 0:S].astype(float) / S
    vv = yy; uu = xx   # 그림 위(yy 0) = 날개뼈 쪽(uv v 1)
    a = np.zeros((S, S)); sh = np.ones((S, S))
    rows = [(0.0, 0.36, 26), (0.30, 0.68, 18), (0.62, 1.0, int(E('NF', 13)))]   # (윗끝 v, 아래끝 v, 깃 수) — v는 위에서 0
    for r0, r1, n in rows[::-1]:   # 아래 줄부터 그려 윗줄 깃 끝이 위에 덮이게
        L = r1 - r0; k = uu * n; fi = np.floor(k); fr = k - fi
        tip = r1 - (0.5 - np.abs(fr - 0.5)) * 0 - L * 0.28 * (np.abs(fr - 0.5) * 2) ** 1.6   # 깃 끝 뾰족
        tip = tip + 0.03 * np.sin(fi * 2.3)   # 깃마다 길이 조금씩
        inside = (vv >= r0) & (vv <= tip)
        a = np.where(inside, 1, a)
        # 깃 테두리 그늘 + 깃대 + 결
        edge = np.clip(1 - np.abs(fr - 0.5) * 2, 0, 1)
        shaft = np.exp(-((fr - 0.5) / 0.035) ** 2)
        barb = 0.04 * np.sin((vv * 260 + np.abs(fr - 0.5) * 120))
        s_ = 0.78 + 0.22 * edge ** 0.4 + barb - 0.1 * shaft
        s_ = s_ * (0.92 + 0.08 * np.clip((tip - vv) / 0.05, 0, 1))
        sh = np.where(inside, s_, sh)
    col = np.array([E('WR', 246), E('WG', 244), E('WB', 240)])
    rgb = np.clip(sh[..., None] * col, 0, 255)
    Image.fromarray(np.dstack([rgb, a * 255]).astype(np.uint8), 'RGBA').save(os.path.join(os.path.dirname(os.path.abspath(DST)), WTEX))
print('wings verts', len(P), 'size', os.path.getsize(DST))
