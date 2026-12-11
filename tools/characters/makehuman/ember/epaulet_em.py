# EMBER 견장 (2026-12-11, 직접 만듦): python3 epaulet_em.py 모델.json 출력.json 그림폴더
# 어깨 위에 딱딱한 판(짙은 적갈색)을 얹는다. 목 쪽 끝은 뾰족하고 금색 단추, 어깨 끝은 네모나게 살짝 들려 어깨선이 각져 보인다.
# 판은 코트 어깨 윗면 위에 직선으로 놓고, 뼈 묶음은 점마다 가장 가까운 코트 점 것을 쓴다(하나로 묶으면 자세를 잡을 때 어깨에서 떠 버림).
import json, sys, os
import numpy as np
from PIL import Image
SRC, DST, TEXDIR = sys.argv[1:4]
E = lambda k, d: float(os.environ.get(k, d))
XI, XO, W, TH, LIFT = E('EPXI', 1.1), E('EPXO', 1.7), E('EPW', 0.62), E('EPTH', 0.09), E('EPLIFT', 0.04)
M = json.load(open(SRC)); c = next(m for m in M['meshes'] if m['name'] == 'coat')
P = np.array(c['pos']).reshape(-1, 3); SI = np.array(c['skinIndex']).reshape(len(P), -1); SW = np.array(c['skinWeight']).reshape(len(P), -1)
UVc = np.array(c['uv']).reshape(-1, 2); Q = P[(P[:, 1] > 4.8) & (P[:, 0] > 0.5) & (UVc[:, 1] < 0.98)]   # 몸판·소매(깃 빼고)
xs = np.linspace(XI, XO, 9); ridge = []
for x in xs:
    q = Q[np.abs(Q[:, 0] - x) < 0.06]; k = q[:, 1].argmax(); ridge.append([q[k, 1], q[k, 2]])
ridge = np.array(ridge); zc = float(np.median(ridge[:, 1]))
y0, y1 = ridge[0, 0], ridge[-1, 0] + LIFT; line = y0 + (y1 - y0) * (xs - XI) / (XO - XI)
up = max(0.0, float((ridge[:, 0] - line).max())) + 0.012
yat = lambda x: y0 + (y1 - y0) * (x - XI) / (XO - XI) + up
tip = XI + W * 0.45; outline = [(XI, 0), (tip, W / 2), (XO, W / 2), (XO, -W / 2), (tip, -W / 2)]   # 위에서 본 모양(x, z-zc)
top = np.array([[x, yat(x) + TH, zc + z] for x, z in outline]); bot = top - [0, TH, 0]
pos, nrm, uv, idx = [], [], [], []
def face(vs, u):
    global pos, nrm, uv, idx
    vs = np.array(vs); n = np.cross(vs[1] - vs[0], vs[2] - vs[0]); n /= np.linalg.norm(n) + 1e-9; k = len(pos)
    pos += vs.tolist(); nrm += [n.tolist()] * len(vs); uv += [[u, 0.5]] * len(vs)
    for i in range(1, len(vs) - 1): idx += [k, k + i, k + i + 1]
face(top, 0.25)
for i in range(5):
    j = (i + 1) % 5; face([top[i], bot[i], bot[j], top[j]], 0.25)
bx = XI + W * 0.42; br = W * 0.13; a = np.linspace(0, 2 * np.pi, 9)[:-1]   # 금색 단추(팔각 판)
face([[bx + np.cos(t) * br, yat(bx + np.cos(t) * br) + TH + 0.02, zc + np.sin(t) * br] for t in a], 0.75)
pos = np.array(pos); nrm = np.array(nrm); uv = np.array(uv); n0 = len(pos)
pos = np.concatenate([pos, pos * [-1, 1, 1]]); nrm = np.concatenate([nrm, nrm * [-1, 1, 1]]); uv = np.concatenate([uv, uv])
idx = idx + [n0 + i for i in idx]
Pq = P[UVc[:, 1] < 0.98]; kq = np.nonzero(UVc[:, 1] < 0.98)[0]   # 뼈 묶음: 점마다 가장 가까운 코트 점(코트를 따라 움직여 뜨지 않음)
d = kq[((pos[:, None, :] - Pq[None, :, :]) ** 2).sum(2).argmin(1)]; si, sw = SI[d], SW[d]
ep = {'name': 'epaulet', 'pos': np.round(pos, 4).tolist(), 'uv': uv.tolist(), 'idx': idx, 'n': np.round(nrm, 3).ravel().tolist(),
      'skinIndex': np.array(si).ravel().tolist(), 'skinWeight': np.array(sw).ravel().tolist(), 'tex': 'em_epa.jpg', 'col': [1.0] * len(pos), 'double': True, 'rough': 0.7, 'order': 0}
col = tuple(int(os.environ.get('EPCOL', '5c141c')[i:i + 2], 16) for i in (0, 2, 4))
im = Image.new('RGB', (64, 32), col); im.paste((214, 170, 70), (32, 0, 64, 32)); im.save(os.path.join(TEXDIR, 'em_epa.jpg'), quality=95)
M['meshes'] = [m for m in M['meshes'] if m['name'] != 'epaulet'] + [ep]; json.dump(M, open(DST, 'w'), separators=(',', ':'))
print('epaulet verts', len(pos), 'y', round(float(yat(XI)), 2), round(float(yat(XO)), 2), 'zc', round(zc, 2))
