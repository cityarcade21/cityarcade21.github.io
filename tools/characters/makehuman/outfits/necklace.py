# 가는 십자가 목걸이(2026-12-06 K 의상 12, 사용자 "목폴라에 긴팔 + 가는 십자가 목걸이")
# 옷 json 위에 목걸이 메시를 더한다: 목 뒤 → 양 어깨 → 가슴 가운데로 내려오는 가는 체인 + 끝에 작은 십자가.
# 길은 옷 겉면(그 옷의 점)에 붙이고 법선 쪽으로 조금 띄운다. 뼈 무게는 가장 가까운 옷 점에서 복사.
# python3 necklace.py 입력옷.json 출력옷.json   (그림: NTEX 기본 necklace.jpg — 금색 단색, 만들기: 아래 GOLD)
# 조절값: DROP 가슴 가운데 체인 끝 높이(기본 5.05) · BACKY 목 뒤 높이 · SIDEX 어깨 쪽 벌어짐 · CR 체인 굵기(반지름) · CH 십자가 높이 · CW2 십자가 가로
import json, os, sys
import numpy as np
from scipy.spatial import cKDTree

SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, d: float(os.environ.get(k, d))
D = json.load(open(SRC)); G = D['meshes'][0]
GP = np.array(G['pos'], float).reshape(-1, 3); GN = np.array(G['n'], float).reshape(-1, 3)
GI = np.array(G['skinIndex']).reshape(-1, 4); GW = np.array(G['skinWeight'], float).reshape(-1, 4)
tr = cKDTree(GP)
LIFT = E('LIFT', 0.03)


def snap(p):   # 가장 가까운 옷 점 몇 개의 평균 자리·법선으로 붙이고 띄움
    d, i = tr.query(p, k=6); w = 1 / (d + 1e-3); w /= w.sum()
    q = (GP[i] * w[:, None]).sum(0); n = (GN[i] * w[:, None]).sum(0); n /= np.linalg.norm(n) + 1e-9
    return q + n * LIFT, n, i[0]


# 체인 길: 앞 가운데(아래) → 오른쪽 어깨 → 목 뒤 → 왼쪽 어깨 → 앞 가운데. 각도 t(0 = 앞, π = 뒤)마다 높이·반지름을 정해 옷에 붙임
DROP = E('DROP', 5.05); BACKY = E('BACKY', 6.15); SIDEY = E('SIDEY', 5.95)
NS = 160; ts = np.linspace(-np.pi, np.pi, NS, endpoint=False)
ctrl = []
for t in ts:
    a = abs(t) / np.pi                                    # 0 앞 ~ 1 뒤
    y = DROP + (SIDEY - DROP) * np.sin(np.clip(a / 0.5, 0, 1) * np.pi / 2) ** 0.8 + (BACKY - SIDEY) * np.clip((a - 0.5) / 0.5, 0, 1)
    r = E('SIDEX', 0.95) * np.sin(min(a, 0.5) * np.pi) + 0.0
    x = np.sign(t) * r * (1 if a <= 0.5 else np.sin(np.pi * (1 - a)) / 1.0 + 0)
    ctrl.append([x, y, E('ZR', 2.0) * np.cos(t)])                  # z는 대충(앞 +, 뒤 −), snap이 겉면에 붙임
ctrl = np.array(ctrl)
path = []; nrm = []; near = []
for c in ctrl:
    q, n, i = snap(c); path.append(q); nrm.append(n); near.append(i)
path = np.array(path); nrm = np.array(nrm)
if E('ELL', 0) > 0:   # 2026-12-07 짧은 목걸이: 목 밑동 단면을 타원으로 잡아 둘레를 따라 감음(어깨 쪽 꺾임 없음)
    yb = E('SIDEY', 5.95); band = GP[np.abs(GP[:, 1] - yb) < 0.08]; band = band[np.abs(band[:, 0]) < 0.9]
    cx = 0.0; cz = (band[:, 2].max() + band[:, 2].min()) / 2
    rz = (band[:, 2].max() - band[:, 2].min()) / 2; rx = np.abs(band[:, 0]).max()
    c = np.cos(ts); w = (1 + c) / 2   # 앞 1, 뒤 0
    yy = BACKY + (DROP - BACKY) * w ** E('YP', 2.0)
    path = np.c_[rx * np.sin(ts), yy, cz + rz * c] * [E('ELS', 1.0), 1, 1]
    print('ell', round(rx, 3), round(rz, 3), round(cz, 3))
    if E('RAD', 0) > 0:   # 목 축에서 바깥 방향으로 옷 겉면 바로 밖에 놓기(법선으로 밀면 목·어깨 모서리에서 꺾임)
        gph = np.arctan2(GP[:, 0], GP[:, 2] - cz); grr = np.hypot(GP[:, 0], GP[:, 2] - cz)
        for j in range(len(path)):
            ph = np.arctan2(path[j, 0], path[j, 2] - cz)
            dph = np.abs((gph - ph + np.pi) % (2 * np.pi) - np.pi)
            m = (np.abs(GP[:, 1] - path[j, 1]) < 0.35) & (dph < 0.12)
            if not m.any(): continue
            yy_, rr_ = GP[m, 1], grr[m]; py = path[j, 1]
            lo = yy_ <= py; hi = ~lo
            if lo.any() and hi.any():
                yl = yy_[lo].max(); yh = yy_[hi].min(); rl = rr_[lo][yy_[lo] > yl - 0.03].max(); rh = rr_[hi][yy_[hi] < yh + 0.03].max()
                r0 = rl + (rh - rl) * (py - yl) / max(yh - yl, 1e-6)
            else: r0 = rr_.max()
            rr = r0 + E('RAD', 0.02); path[j, 0] = rr * np.sin(ph); path[j, 2] = cz + rr * np.cos(ph)
        for _ in range(6): path = 0.5 * path + 0.25 * (np.roll(path, 1, 0) + np.roll(path, -1, 0))
for _ in range(int(E('PSM', 6))):                          # 길을 부드럽게(닫힌 고리)
    path = 0.5 * path + 0.25 * (np.roll(path, 1, 0) + np.roll(path, -1, 0))
if E('OUT', 0) > 0:   # 2026-12-07 롱드레스: 어깨·목 오목한 곳에서 체인이 천 속으로 묻힘 → 가까운 옷 점들 겉면 밖 OUT 이상으로 밀어냄
    for _ in range(4):
        d, ii = tr.query(path, k=8)
        h = np.einsum('ikj,ikj->ik', path[:, None, :] - GP[ii], GN[ii]).min(1)
        path = path + np.clip(E('OUT', 0) - h, 0, None)[:, None] * GN[ii[:, 0]]
        for _ in range(3): path = 0.5 * path + 0.25 * (np.roll(path, 1, 0) + np.roll(path, -1, 0))

pos = []; uv = []; idx = []; nn = []; src = []
CR = E('CR', 0.014); K = 5


def tube(P, closed):
    base = len(pos); M = len(P)
    for j in range(M):
        tg = P[(j + 1) % M] - P[j - 1] if closed else P[min(j + 1, M - 1)] - P[max(j - 1, 0)]
        tg /= np.linalg.norm(tg) + 1e-9
        a = np.cross(tg, [0, 0, 1.0]); a /= np.linalg.norm(a) + 1e-9; b = np.cross(tg, a)
        for k in range(K):
            th = 2 * np.pi * k / K; d = np.cos(th) * a + np.sin(th) * b
            pos.append(P[j] + d * CR); nn.append(d); uv.append([k / K, j / M]); src.append(P[j])
    for j in range(M if closed else M - 1):
        j2 = (j + 1) % M
        for k in range(K):
            k2 = (k + 1) % K
            a0, a1, b0, b1 = base + j * K + k, base + j * K + k2, base + j2 * K + k, base + j2 * K + k2
            idx.extend([a0, b0, a1, a1, b0, b1])


tube(path, True)
# 십자가: 체인 맨 아래(앞 가운데)에 매달림. 겉면 법선 n, 위 방향 up(겉면을 따라), 가로 s
j0 = int(np.argmin(path[:, 1])); top = path[j0]
n = nrm[j0]; up = np.array([0, 1.0, 0]); up -= n * (up @ n); up /= np.linalg.norm(up); s = np.cross(up, n)
CH = E('CH', 0.36); CW2 = E('CW2', 0.22); BW = E('BW', 0.045); TH = E('TH', 0.025); BAIL = E('BAIL', 0.03)
ctop = top - up * BAIL                                     # 고리만큼 아래


def box(c, hu, hs, ht):   # 가운데 c, 반길이(up, s, n 방향)
    base = len(pos)
    for dz in (-1, 1):
        for du in (-1, 1):
            for ds in (-1, 1):
                p = c + up * du * hu + s * ds * hs + n * dz * ht
                pos.append(p); nn.append(n * dz * 0.6 + up * du * 0.3 + s * ds * 0.3); uv.append([0.5, 0.5]); src.append(c)
    q = lambda dz, du, ds: base + (dz > 0) * 4 + (du > 0) * 2 + (ds > 0)
    for a in ((1, 1, 1), (-1, 1, -1)):   # 앞뒤
        dz = a[0]
        f = [q(dz, -1, -1), q(dz, -1, 1), q(dz, 1, 1), q(dz, 1, -1)]
        idx.extend([f[0], f[1], f[2], f[0], f[2], f[3]] if dz > 0 else [f[0], f[2], f[1], f[0], f[3], f[2]])
    for du in (-1, 1):
        f = [q(-1, du, -1), q(1, du, -1), q(1, du, 1), q(-1, du, 1)]
        idx.extend([f[0], f[1], f[2], f[0], f[2], f[3]] if du > 0 else [f[0], f[2], f[1], f[0], f[3], f[2]])
    for ds in (-1, 1):
        f = [q(-1, -1, ds), q(1, -1, ds), q(1, 1, ds), q(-1, 1, ds)]
        idx.extend([f[0], f[2], f[1], f[0], f[3], f[2]] if ds > 0 else [f[0], f[1], f[2], f[0], f[2], f[3]])


cc = ctop - up * CH / 2 + n * TH
box(cc, CH / 2, BW / 2, TH)                                 # 세로
box(ctop - up * CH * 0.3 + n * TH, BW / 2, CW2 / 2, TH)     # 가로(위쪽 1/3)
pos = np.array(pos); nn = np.array(nn); nn /= np.linalg.norm(nn, axis=1)[:, None]
_, ni = tr.query(np.array(src))
m = {'name': 'necklace', 'pos': np.round(pos, 4).tolist(), 'uv': np.round(np.array(uv), 3).tolist(), 'idx': idx,
     'tex': os.environ.get('NTEX', 'necklace.jpg'), 'order': 0, 'skinIndex': GI[ni].ravel().tolist(),
     'skinWeight': np.round(GW[ni], 3).ravel().tolist(), 'n': np.round(nn, 2).ravel().tolist(), 'double': False, 'rough': E('ROUGH', 0.3)}
D['meshes'] = [mm for mm in D['meshes'] if mm['name'] != 'necklace'] + [m]
json.dump(D, open(DST, 'w'), separators=(',', ':'))
if os.environ.get('GOLD'):   # 금색 그림 만들기: GOLD='#c9a24a' → NTEX 파일
    from PIL import Image
    h = os.environ['GOLD']; c = [int(h[i:i + 2], 16) for i in (1, 3, 5)]
    Image.new('RGB', (16, 16), tuple(c)).save(os.path.join(os.path.dirname(DST) or '.', os.environ.get('NTEX', 'necklace.jpg')), quality=90)
print('necklace verts', len(pos), 'tris', len(idx) // 3, 'drop', round(float(top[1]), 2))
