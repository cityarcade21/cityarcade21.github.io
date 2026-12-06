# 치마 뒤(엉덩이) 옆모습을 둥글게 (2026-12-06, 어려운 일 3 세션. 사용자: "옆모습 엉덩이가 뾰족하게 튀어나온 부분 자연스럽게")
# python3 skirtround.py 입력.json 출력.json   (치마는 이름 shorts인 메시)
# 왜 뾰족했나: skirttight.py가 높이마다 따로 몸에 붙여서, 엉덩이 꼭대기 바로 위에 턱(허리에서 갑자기 튀어나옴)이 생기고 엉덩이 밑으로는 천이 파고들었다
# 방법: 몸 가운데 세로축 둘레의 거리 r(각, 높이)로 보고 ① 뒤쪽 점의 r를 위아래로 고르게(SY) ② 꼭대기 아래는 꼭대기~밑단을 잇는 팽팽한 선 쪽으로(TAUT) ③ 살이 남아 있는 곳은 살 밖으로(GAP)
import json, os, sys
import numpy as np
E = lambda k, v: float(os.environ.get(k, v))
SY, ST, TAUT, GAP, ZC, BACK, INMAX = E('SY', 0.16), E('ST', 0.12), E('TAUT', 0.35), E('GAP', 0.06), E('ZC', 0.1), E('BACK', 1.9), E('INMAX', 0.05)
M = json.load(open(sys.argv[1])); d = {m['name']: m for m in M['meshes']}
m = d['shorts']; P = np.array(m['pos'], float).reshape(-1, 3)
r = np.hypot(P[:, 0], P[:, 2] - ZC); th = np.arctan2(P[:, 0], -(P[:, 2] - ZC))   # th 0 = 바로 뒤
y = P[:, 1]; y0, y1 = y.min(), y.max()
wb = np.clip((BACK - np.abs(th)) / 0.6, 0, 1); wb = wb * wb * (3 - 2 * wb)                       # 뒤쪽만(옆구리에서 서서히)
wy = np.clip((y1 - 0.1 - y) / E('TOPW', 0.9), 0, 1); wy = wy * wy * (3 - 2 * wy); wh = np.clip((y - y0) / 0.25, 0, 1); wy = wy * wh * wh * (3 - 2 * wh)   # 허리띠와 밑단은 그대로, 그 사이에서 서서히                           # 허리띠 맨 위는 그대로
def dth(a, b): return np.abs((a[:, None] - b[None, :] + np.pi) % (2 * np.pi) - np.pi)
K = np.exp(-0.5 * ((y[:, None] - y[None, :]) / SY) ** 2 - 0.5 * (dth(th, th) / ST) ** 2)
rs = (K * r[None, :]).sum(1) / K.sum(1)
# ② 꼭대기 아래: 같은 각의 꼭대기(가장 먼 곳)와 밑단을 잇는 선
K2 = (dth(th, th) < ST * 1.5)
ia = np.array([np.nonzero(K2[i])[0][np.argmax(rs[K2[i]])] for i in range(len(P))]); ya, ra = y[ia], rs[ia]
hem = np.array([rs[K2[i] & (y < y0 + 0.12)].mean() if (K2[i] & (y < y0 + 0.12)).any() else rs[i] for i in range(len(P))])
line = np.where(y < ya, hem + (ra - hem) * (y - y0) / np.maximum(ya - y0, 1e-6), rs)
rn = np.maximum(rs, rs + TAUT * (line - rs)); rn = np.maximum(rn, r - INMAX)   # 안쪽으로는 INMAX까지만(살이 비치지 않게)
# ③ 살 밖으로
b = d['body']; B = np.array(b['pos'], float).reshape(-1, 3); used = np.zeros(len(B), bool); used[np.unique(np.array(b['idx']))] = True
B = B[used & (B[:, 1] > y0 - 0.2) & (B[:, 1] < y1 + 0.2) & (np.abs(B[:, 0]) < 2.0)]
if len(B):
    rb = np.hypot(B[:, 0], B[:, 2] - ZC); tb = np.arctan2(B[:, 0], -(B[:, 2] - ZC))
    near = (dth(th, tb) < 0.15) & (np.abs(y[:, None] - B[None, :, 1]) < 0.12)
    need = np.where(near, rb[None, :], 0).max(1) + GAP; rn = np.maximum(rn, np.where(near.any(1), need, 0))
w = wb * wy; rf = r + w * (rn - r); k = rf / np.maximum(r, 1e-6)
P[:, 0] *= k; P[:, 2] = ZC + (P[:, 2] - ZC) * k
m['pos'] = P.tolist() if isinstance(m['pos'][0], list) else np.round(P, 4).ravel().tolist(); m.pop('n', None)
print('skirtround: moved', int((np.abs(rf - r) > 0.005).sum()), 'max out %.2f in %.2f' % ((rf - r).max(), (r - rf).max()))
json.dump(M, open(sys.argv[2], 'w'), separators=(',', ':'))
