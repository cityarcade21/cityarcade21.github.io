# EMBER 견장 (2026-12-11, 직접 만듦): python3 epaulet_em.py 모델.json 출력.json 그림폴더
# 어깨 위에 딱딱한 판(짙은 적갈색)을 얹는다. 목 쪽 끝은 뾰족하고 금색 단추, 어깨 끝은 네모나게 살짝 들려 어깨선이 각져 보인다.
# 판은 코트 어깨 윗면 위에 직선으로 놓고, 뼈 묶음은 점마다 가장 가까운 코트 점 것을 쓴다(하나로 묶으면 자세를 잡을 때 어깨에서 떠 버림).
import json, sys, os
import numpy as np
from PIL import Image
SRC, DST, TEXDIR = sys.argv[1:4]
E = lambda k, d: float(os.environ.get(k, d))
XI, XO, W, TH, LIFT = E('EPXI', 1.1), E('EPXO', 1.5), E('EPW', 0.62), E('EPTH', 0.09), E('EPLIFT', 0)
M = json.load(open(SRC)); c = next(m for m in M['meshes'] if m['name'] == 'coat')
P = np.array(c['pos']).reshape(-1, 3); SI = np.array(c['skinIndex']).reshape(len(P), -1); SW = np.array(c['skinWeight']).reshape(len(P), -1)
UVc = np.array(c['uv']).reshape(-1, 2); Q = P[(P[:, 1] > 4.8) & (P[:, 0] > 0.5) & (UVc[:, 1] < 0.98)]   # 몸판·소매(깃 빼고)
# 2026-12-11 스칼렛3: 직선 판이 패드 어깨 위로 떠서 수평 막대처럼 보이던 것을 고침 → 판을 코트 어깨 윗면(x·z 격자마다 잰 높이)에 붙여 굽히고,
# 어깨 끝은 코트가 소매로 꺾이는 곳(기울기 급해지는 x)에서 멈춘다
TRI = np.array(c['idx']).reshape(-1, 3); keep = ((UVc[TRI, 1] < 0.98).all(1) | (E('EPCOLLAR', 0) > 0)) & (P[TRI, 1] > 4.6).all(1) & (P[TRI, 0] > 0.4).all(1)
TA, TB, TC = (P[TRI[keep, i]] for i in range(3))   # 코트 몸판·소매 삼각형(점은 듬성듬성이라 위에서 수직으로 쏴서 면 높이를 잰다)
def surf(x, z):   # (x, z) 위 코트 윗면 높이
    v0 = TC - TA; v1 = TB - TA; v2 = np.array([x, 0, z]) - TA
    d00 = v0[:, 0] ** 2 + v0[:, 2] ** 2; d01 = v0[:, 0] * v1[:, 0] + v0[:, 2] * v1[:, 2]; d11 = v1[:, 0] ** 2 + v1[:, 2] ** 2
    d02 = v0[:, 0] * v2[:, 0] + v0[:, 2] * v2[:, 2]; d12 = v1[:, 0] * v2[:, 0] + v1[:, 2] * v2[:, 2]; den = d00 * d11 - d01 ** 2 + 1e-12
    u = (d11 * d02 - d01 * d12) / den; v = (d00 * d12 - d01 * d02) / den; ok = (u >= 0) & (v >= 0) & (u + v <= 1)
    if not ok.any(): return np.nan
    return float((TA[ok, 1] + u[ok] * v0[ok, 1] + v[ok] * v1[ok, 1]).max())
xr = np.linspace(XI, XO + 0.4, 30); zz = np.linspace(-0.5, 0.5, 21)
zc = float(np.median([zz[np.nanargmax([surf(x, z) for z in zz])] for x in xr[:12]]))   # 어깨 등선(가장 높은 곳)의 z
yr = np.array([surf(x, zc) for x in xr]); yr = np.where(np.isnan(yr), np.nanmin(yr), yr); sl = np.gradient(yr, xr)
drop = [x for x, g in zip(xr, sl) if x > XI + 0.3 and g < -float(os.environ.get('EPSL', 1.0))]
XO = min(XO, (drop[0] - 0.04) if drop else XO)
XOD = XO; XO = XO + E('EPOVER', 0)   # EPOVER: 어깨 끝을 넘어 평평하게 내미는 길이(2026-12-11 세리나4 견장 키우기, 기본 0)
NU, NV = 10, 5; us = np.linspace(XI, XO, NU); vs = np.linspace(-1, 1, NV); tip = XI + W * 0.45
hw = lambda x: W / 2 * min(1.0, 0.25 + 0.75 * (x - XI) / (tip - XI))
G = np.array([[[x, 0, zc + v * hw(x)] for v in vs] for x in us])
for i in range(NU):
    for j in range(NV): G[i, j, 1] = surf(min(G[i, j, 0], XOD), G[i, j, 2])
    G[i, :, 1] = np.where(np.isnan(G[i, :, 1]), np.nanmax(G[i, :, 1]), G[i, :, 1])
for i in range(NU): G[i, :, 1] = np.median(G[i, :, 1]) * 0.35 + G[i, :, 1] * 0.65   # 너무 휘지 않게 조금 펴기(딱딱한 판 느낌)
if E('EPFLAT', 0) > 0:   # 넓은 견장(2026-12-11 세리나4): 폭 방향은 줄마다 가장 높은 곳에 평평하게, 길이 방향은 부드럽게(깃 높이를 따라 접히지 않게)
    yrow = G[:, :, 1].max(1); yrow = np.convolve(np.r_[yrow[0], yrow, yrow[-1]], [0.25, 0.5, 0.25], 'valid')
    G[:, :, 1] = yrow[:, None] - 0.05 * (vs[None, :] ** 2)
G[:, :, 1] += 0.015 + LIFT * np.clip((us - XI) / (XO - XI), 0, 1)[:, None] * 0.5
top = G + [0, TH, 0]; bot = G
pos, nrm, uv, idx = [], [], [], []
def face(vs_, u):
    global pos, nrm, uv, idx
    vs_ = np.array(vs_); n = np.cross(vs_[1] - vs_[0], vs_[2] - vs_[0]); n /= np.linalg.norm(n) + 1e-9; k = len(pos)
    pos += vs_.tolist(); nrm += [n.tolist()] * len(vs_); uv += [[u, 0.5]] * len(vs_)
    for i in range(1, len(vs_) - 1): idx += [k, k + i, k + i + 1]
for i in range(NU - 1):
    for j in range(NV - 1): face([top[i, j], top[i, j + 1], top[i + 1, j + 1], top[i + 1, j]], 0.25)
for i in range(NU - 1):   # 밑면(어깨 끝을 넘어 내민 판의 아래가 비어 보이지 않게, 2026-12-11 세리나4)
    for j in range(NV - 1): face([bot[i, j], bot[i + 1, j], bot[i + 1, j + 1], bot[i, j + 1]], 0.25)
for i in range(NU - 1):
    face([top[i, 0], top[i + 1, 0], bot[i + 1, 0], bot[i, 0]], 0.25); face([top[i, -1], bot[i, -1], bot[i + 1, -1], top[i + 1, -1]], 0.25)
face([top[0, j] for j in range(NV)] + [bot[0, j] for j in range(NV)][::-1], 0.25); face([top[-1, j] for j in range(NV)][::-1] + [bot[-1, j] for j in range(NV)], 0.25)
bx = XI + W * 0.42; br = W * 0.13; a = np.linspace(0, 2 * np.pi, 9)[:-1]   # 금색 단추(팔각 판)
iy = lambda x, z: float(np.interp(x, us, top[:, NV // 2, 1]))
face([[bx + np.cos(t) * br, iy(bx + np.cos(t) * br, 0) + 0.02, zc + np.sin(t) * br] for t in a], 0.75)
yat = lambda x: iy(x, 0) - TH
pos = np.array(pos); nrm = np.array(nrm); uv = np.array(uv); n0 = len(pos)
pos = np.concatenate([pos, pos * [-1, 1, 1]]); nrm = np.concatenate([nrm, nrm * [-1, 1, 1]]); uv = np.concatenate([uv, uv])
idx = idx + [n0 + i for i in idx]
Pq = P[UVc[:, 1] < 0.98]; kq = np.nonzero(UVc[:, 1] < 0.98)[0]   # 뼈 묶음: 가까운 코트 몸판 점 6개의 무게를 거리로 섞음(한 점만 쓰면 깃·소매 점에 걸려 자세를 잡을 때 판 끝이 들림)
NB = SI.shape[1]; si = np.zeros((len(pos), NB), int); sw = np.zeros((len(pos), NB))
for i, p_ in enumerate(pos):
    p_ = np.array([np.sign(p_[0]) * min(abs(p_[0]), XOD - 0.05), p_[1], p_[2]])   # 어깨 끝을 넘어 내민 부분은 어깨 끝 무게를 씀(팔을 따라 접히지 않게)
    d2 = ((Pq - p_) ** 2).sum(1); nn = np.argsort(d2)[:6]; wv = 1 / (np.sqrt(d2[nn]) + 0.02); wv /= wv.sum(); acc = {}
    for k, w_ in zip(kq[nn], wv):
        for b, bw in zip(SI[k], SW[k]): acc[int(b)] = acc.get(int(b), 0) + w_ * bw
    top4 = sorted(acc.items(), key=lambda t: -t[1])[:NB]; tot = sum(t[1] for t in top4) or 1
    for j, (b, bw) in enumerate(top4): si[i, j] = b; sw[i, j] = bw / tot
ep = {'name': 'epaulet', 'pos': np.round(pos, 4).tolist(), 'uv': uv.tolist(), 'idx': idx, 'n': np.round(nrm, 3).ravel().tolist(),
      'skinIndex': np.array(si).ravel().tolist(), 'skinWeight': np.array(sw).ravel().tolist(), 'tex': 'em_epa.jpg', 'col': [1.0] * len(pos), 'double': True, 'rough': 0.7, 'order': 0}
col = tuple(int(os.environ.get('EPCOL', '5c141c')[i:i + 2], 16) for i in (0, 2, 4))
im = Image.new('RGB', (64, 32), col); im.paste((214, 170, 70), (32, 0, 64, 32)); im.save(os.path.join(TEXDIR, 'em_epa.jpg'), quality=95)
M['meshes'] = [m for m in M['meshes'] if m['name'] != 'epaulet'] + [ep]; json.dump(M, open(DST, 'w'), separators=(',', ':'))
print('epaulet verts', len(pos), 'y', round(float(yat(XI)), 2), round(float(yat(XO)), 2), 'zc', round(zc, 2))
