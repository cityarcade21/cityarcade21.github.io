# EMBER 코트 허리끈 + 금색 버클 (2026-12-11): python3 belt_em.py 몸.json 코트.json 출력.json 그림폴더
# 코트 몸판 둘레를 허리 높이에서 재서 띠를 두르고(코트에서 0.035 띄움), 앞 가운데에 네모 버클을 단다.
# 가려진 몸 면(hide)은 몸에서 지우고 코트·허리끈 조각을 몸 모델에 붙인다. 뼈 묶음은 가장 가까운 코트 점 것을 쓴다.
import json, sys, os
import numpy as np
from PIL import Image
SRC, COAT, DST, TEXDIR = sys.argv[1:5]
E = lambda k, d: float(os.environ.get(k, d))
BY, BH, OFF, N = E('BELTY', 2.45), E('BELTH', 0.16), E('BELTOFF', 0.035), 64
M = json.load(open(SRC)); C = json.load(open(COAT)); c = C['meshes'][0]
b = next(m for m in M['meshes'] if m['name'] == 'body')
F = np.array(b['idx']).reshape(-1, 3); keep = np.ones(len(F), bool); h = C['hide']
for k in range(0, len(h), 2): keep[h[k]:h[k] + h[k + 1]] = False
sh = next((m for m in M['meshes'] if m['name'] == 'shoes'), None)
if sh is not None:   # 부츠 속 발: 부츠 윗단에서 0.35 아래로는 몸 면을 지운다(앞코로 발가락이 비치지 않게, 윗단 틈은 다리가 메움)
    BP = np.array(b['pos']).reshape(-1, 3); ytop = np.array(sh['pos']).reshape(-1, 3)[:, 1].max() - E('BOOTIN', 0.35)
    keep &= ~(BP[F][:, :, 1] < ytop).all(1)
# 코트 윗선(목둘레·V선) 가까이의 몸 면은 지우지 않는다: 깃 안쪽이 들여다보일 때 틈으로 배경이 비치던 것을 막음
ct = np.array(c['pos']).reshape(-1, 3)[np.array(c['uv']).reshape(-1, 2)[:, 1] < 0.03]
if len(ct):
    BPc = np.array(b['pos']).reshape(-1, 3)[F].mean(1); hid_i = np.nonzero(~keep)[0]
    dmin = np.sqrt(((BPc[hid_i][:, None, :] - ct[None, :, :]) ** 2).sum(2).min(1)); keep[hid_i[(dmin < E('EDGEKEEP', 0.45)) & (BPc[hid_i][:, 1] > 3.0)]] = True
# V 바닥 가슴 사이(복장뼈 앞)는 몸 면을 남긴다: 가슴을 모은 뒤 그 틈으로 배경이 비치던 것을 막음(2026-12-11 세리나4)
BPc = np.array(b['pos']).reshape(-1, 3)[F].mean(1)
keep |= (np.abs(BPc[:, 0]) < E('VKEEPX', 0.6)) & (BPc[:, 1] > E('VKEEPY0', 3.0)) & (BPc[:, 1] < 4.8) & (BPc[:, 2] > 0.6)
# 소매 끝 가까이의 팔뚝 살도 남긴다: 팔을 앞으로 뻗으면 소매 속이 들여다보여 배경이 비쳤음(2026-12-11 세리나4)
_cp = np.array(c['pos']).reshape(-1, 3); _cu = np.array(c['uv']).reshape(-1, 2)
ring = _cp[(_cu[:, 1] >= 0.975) & (_cp[:, 1] < 4.0)]
if len(ring):
    hid_i = np.nonzero(~keep)[0]; dmin = np.sqrt(((BPc[hid_i][:, None, :] - ring[None, ::4, :]) ** 2).sum(2).min(1))
    keep[hid_i[dmin < E('ARMKEEP', 1.8)]] = True
b['idx'] = F[keep].ravel().tolist()
# 소매 끝 안감(2026-12-11 세리나4): 코트는 게임에서 한쪽 면만 그려 팔을 앞으로 뻗으면 소매 안으로 배경이 비쳤다.
# 소매 끝(uv v >= CUFFV) 면을 뒤집어 살짝 안으로 넣은 어두운 안감을 더한다. 겉모양은 그대로
P0 = np.array(c['pos']).reshape(-1, 3); U0 = np.array(c['uv']).reshape(-1, 2); N0 = np.array(c['n']).reshape(-1, 3)
CF = np.array(c['idx']).reshape(-1, 3); cuff = (U0[CF][:, :, 1] >= E('CUFFV', 0.85)).all(1) & (P0[CF][:, :, 1] < 4.0).all(1)
if cuff.any():
    vi = np.unique(CF[cuff]); mp = -np.ones(len(P0), int); mp[vi] = len(P0) + np.arange(len(vi))
    c['pos'] = np.round(np.concatenate([P0, P0[vi] - N0[vi] * 0.012]), 4).tolist()
    c['uv'] = np.concatenate([U0, U0[vi]]).tolist(); c['n'] = np.round(np.concatenate([N0, -N0[vi]]), 3).ravel().tolist()
    nw = len(c['skinIndex']) // len(P0)
    for k in ('skinIndex', 'skinWeight'):
        a = np.array(c[k]).reshape(len(P0), nw); c[k] = np.concatenate([a, a[vi]]).ravel().tolist()
    if 'col' in c:
        c['col'] = list(c['col']) + [0.55] * len(vi)
    c['idx'] = np.concatenate([CF, mp[CF[cuff]][:, ::-1]]).ravel().tolist()
    print('cuff lining tris', int(cuff.sum()))
P = np.array(c['pos']).reshape(-1, 3); UV = np.array(c['uv']).reshape(-1, 2)
SI = np.array(c['skinIndex']).reshape(len(P), -1); SW = np.array(c['skinWeight']).reshape(len(P), -1)
panel = (UV[:, 1] < 0.79) & (np.abs(P[:, 0]) < 1.6)
th = 2 * np.pi * np.arange(N) / N
rows = []
for y in (BY + BH, BY, BY - BH):
    q = P[panel & (np.abs(P[:, 1] - y) < 0.14)]; cz = np.median(q[:, 2])
    a = np.arctan2(q[:, 0], q[:, 2] - cz); r = np.hypot(q[:, 0], q[:, 2] - cz)
    k = np.round(a / (2 * np.pi) * N).astype(int) % N; rr = np.full(N, np.nan)
    for i in range(N):
        if (k == i).any(): rr[i] = r[k == i].max()
    ok = ~np.isnan(rr); rr = np.interp(np.arange(N), np.nonzero(ok)[0], rr[ok], period=N)
    rr = np.convolve(np.r_[rr[-2:], rr, rr[:2]], np.ones(5) / 5, 'valid') + OFF + (0.012 if y == BY else 0)
    rows.append(np.stack([np.sin(th) * rr, np.full(N, y), cz + np.cos(th) * rr], 1))
pos = np.concatenate(rows); uv = np.tile([[0.25, 0.5]], (len(pos), 1)); idx = []
for r_ in range(2):
    for i in range(N):
        a0, a1 = r_ * N + i, r_ * N + (i + 1) % N; b0, b1 = a0 + N, a1 + N; idx += [a0, b0, a1, a1, b0, b1]
f = rows[1][0]; w, hh = 0.2, BH + 0.07; base = len(pos)   # 버클: 앞 가운데(th=0)
bk = np.array([[-w, hh, 0], [w, hh, 0], [w, -hh, 0], [-w, -hh, 0]]) + f + [0, 0, 0.03]
pos = np.concatenate([pos, bk]); uv = np.concatenate([uv, np.tile([[0.75, 0.5]], (4, 1))]); idx += [base, base + 3, base + 1, base + 1, base + 3, base + 2]
nrm = pos - [0, 0, 0]; nrm[:, 1] = 0; nrm /= np.linalg.norm(nrm, axis=1)[:, None] + 1e-9; nrm[base:] = [0, 0, 1]
d = ((pos[:, None, :] - P[None, panel, :]) ** 2).sum(2).argmin(1); pi = np.nonzero(panel)[0][d]
belt = {'name': 'belt', 'pos': np.round(pos, 4).tolist(), 'uv': uv.tolist(), 'idx': idx, 'n': np.round(nrm, 3).ravel().tolist(),
        'skinIndex': SI[pi].ravel().tolist(), 'skinWeight': SW[pi].ravel().tolist(), 'tex': 'em_belt.jpg', 'col': [1.0] * len(pos), 'double': True, 'rough': 0.6, 'order': c.get('order', 0)}
im = Image.new('RGB', (64, 32), (128, 16, 34)); im.paste((214, 170, 70), (32, 0, 64, 32)); im.save(os.path.join(TEXDIR, 'em_belt.jpg'), quality=95)
M['meshes'] += [c, belt]; json.dump(M, open(DST, 'w'), separators=(',', ':'))
print('belt verts', len(pos), 'coat top y', round(float(P[:, 1].max()), 2))
