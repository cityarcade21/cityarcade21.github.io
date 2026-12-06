# 치마 엉덩이를 "많이 완만하게" (2026-12-06, 어려운 일 3 세션. 67차 2번 뒤 사용자: "더 많이 완만하게")
# python3 skirtflat.py 입력.json 출력.json   (치마 = 이름 shorts인 메시. skirtround.py를 거친 모델에 쓴다)
# 왜 따로: skirtround.py의 세기만 올리면(고르기) 볼록함은 그대로 남고 허리띠 밑에 모서리가 생긴다. 치마는 살 밖에만 있을 수 있어서 더 줄일 수도 없었다
# 방법: 뒤쪽 점마다 허리띠~밑단을 곧게 잇는 선(기준)을 잡고, 그 선에서 볼록 나온 만큼을 K배로 줄인다(K 1 = 그대로, 0 = 곧은 선).
#       줄인 치마보다 밖에 남는 몸 면은 지운다(치마 속이라 원래 안 보이는 면. 지우지 않으면 살이 치마를 뚫는다)
import json, os, sys
import numpy as np
E = lambda k, v: float(os.environ.get(k, v))
K, SY, ST, ZC, BACK, GAP = E('K', 0.5), E('SY', 0.2), E('ST', 0.12), E('ZC', 0.1), E('BACK', 1.9), E('GAP', 0.03)
M = json.load(open(sys.argv[1])); d = {m['name']: m for m in M['meshes']}
m = d['shorts']; P = np.array(m['pos'], float).reshape(-1, 3)
r = np.hypot(P[:, 0], P[:, 2] - ZC); th = np.arctan2(P[:, 0], -(P[:, 2] - ZC)); y = P[:, 1]; y0, y1 = y.min(), y.max()
def dth(a, b): return np.abs((a[:, None] - b[None, :] + np.pi) % (2 * np.pi) - np.pi)
D = dth(th, th); Kt = np.exp(-0.5 * (D / ST) ** 2)
top = y > y1 - 0.25; hem = y < y0 + 0.15
rt = (Kt[:, top] * r[top]).sum(1) / Kt[:, top].sum(1); rh = (Kt[:, hem] * r[hem]).sum(1) / Kt[:, hem].sum(1)
t = np.clip((y - y0) / (y1 - 0.12 - y0), 0, 1); base = rh + (rt - rh) * t
Ks = Kt * np.exp(-0.5 * ((y[:, None] - y[None, :]) / SY) ** 2); rs = (Ks * r[None, :]).sum(1) / Ks.sum(1)
rn = base + K * np.maximum(rs - base, 0); rn = np.where(rs < base, rs, rn)
wb = np.clip((BACK - np.abs(th)) / 0.6, 0, 1); wb = wb * wb * (3 - 2 * wb)
wy = np.clip((y1 - 0.1 - y) / 0.5, 0, 1) * np.clip((y - y0) / 0.25, 0, 1); wy = wy * wy * (3 - 2 * wy)
w = wb * wy; rf = r + w * (rn - r)
if E('NOMOVE', 0) > 0: rf = r.copy()   # NOMOVE=1: 치마는 그대로 두고(이미 줄인 모양) 밖에 남는 몸 면만 지운다(final.sh에서 skirtswap 뒤에 씀)
k = rf / np.maximum(r, 1e-6)
P[:, 0] *= k; P[:, 2] = ZC + (P[:, 2] - ZC) * k
m['pos'] = P.tolist() if isinstance(m['pos'][0], list) else np.round(P, 4).ravel().tolist(); m.pop('n', None)
# 줄인 치마 밖에 남는 몸 면 지우기
b = d['body']; flat = not isinstance(b['pos'][0], list); B = np.array(b['pos'], float).reshape(-1, 3); F = np.array(b['idx']).reshape(-1, 3)
sel = np.nonzero((B[:, 1] > y0 + E('HEMKEEP', 0.4)) & (B[:, 1] < y1 - 0.05) & (np.abs(B[:, 0]) < 2.2))[0]
rb = np.hypot(B[sel, 0], B[sel, 2] - ZC); tb = np.arctan2(B[sel, 0], -(B[sel, 2] - ZC))
Kb = np.exp(-0.5 * (dth(tb, th) / ST) ** 2 - 0.5 * ((B[sel, 1][:, None] - y[None, :]) / 0.1) ** 2); rsk = (Kb * rf[None, :]).sum(1) / np.maximum(Kb.sum(1), 1e-9)
out = np.zeros(len(B), bool); out[sel] = (rb > rsk - GAP) & (Kb.sum(1) > 0.05) & (np.abs(tb) < BACK)
kill = out[F].any(1); b['idx'] = F[~kill].ravel().tolist()
print('skirtflat: K', K, 'moved', int((np.abs(rf - r) > 0.005).sum()), 'max in %.2f' % (r - rf).max(), 'body faces removed', int(kill.sum()))
json.dump(M, open(sys.argv[2], 'w'), separators=(',', ':'))
