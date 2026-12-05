# ⑧ 블라우스 + 스커트 (2026-12-05): 목에 리본을 매는 하늘하늘한 블라우스(퍼프 반팔) +
# 허리 높은 무릎길이 A라인 스커트. 블라우스는 스커트 허리에 넣어 입어 허리 위로 살짝 부푼다.
# python3 blouse.py 기본몸.json 출력.json
# 그림 자리: 몸판 v = 0.02 + 0.76*(YMAX-y)/(YMAX-HEM) (높이로 정함: v < WV 블라우스, v > WV 스커트, u 0.5 = 앞 가운데)
#            소매 v 0.80~0.94(끝 0.95 손목 단) · 리본 v 0.96~0.99
import json, os, sys
import numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from garment import Body, hull_radius, smooth_rows, grid_mesh, hide_faces, runs, mesh_json, shoulder_section, sleeve, near_weights

SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, d: float(os.environ.get(k, d))
HEM = E('HEM', -2.85)         # 밑단: 무릎 바로 위(무릎 뼈 y -3.09)
OFF = E('OFF', 0.05)
YW = E('YW', 3.05)            # 스커트 허리(높은 허리)
WB = E('WB', 0.3)             # 허리 밴드 폭
FL = E('FL', 0.11)            # 엉덩이 아래 높이 1당 퍼지는 반지름(옆)
FLF = E('FLF', 1.3)           # 앞뒤 퍼짐 비율
FOLD = E('FOLD', 0.07); NF = int(E('NF', 11))
BEASE = E('BEASE', 0.1)       # 블라우스 여유
PUFF = E('PUFF', 0.1)         # 허리 위 블라우스 부풂
NECK = E('NECK', 6.2)
YMAX = 6.9
C, R = 64, int(E('R', 64))   # 2026-12-05: 88→64(파일 크기)
M = json.load(open(SRC)); B = Body(M)
SEC = shoulder_section(B, E('XSH', 1.65))

ys = np.arange(HEM - 0.2, 7.0, 0.1)
th = np.pi + 2 * np.pi * np.arange(C) / C        # u=0 등 가운데, u=0.5 앞 가운데
phi = np.abs((th - np.pi) % (2 * np.pi) - np.pi)  # 0 앞 ~ π 등
side = np.sin(phi) ** 2
cz = np.array([np.median(B.section(y)[:, 1]) for y in ys])
cz = np.convolve(np.pad(cz, 3, mode='edge'), np.ones(7) / 7, 'valid')
zsk = float(np.median(cz[(ys < YW) & (ys > 0)]))
czf = np.where(ys < YW, zsk, cz); czf = np.convolve(np.pad(czf, 3, mode='edge'), np.ones(7) / 7, 'valid')
RAW = np.array([hull_radius(SEC(y) if y > YW else B.section(y), np.array([0, z]), th) for y, z in zip(ys, czf)])
RR = np.maximum(smooth_rows(RAW.copy(), 3), RAW)
for _ in range(10):
    S = RR.copy(); S[1:-1] = 0.5 * RR[1:-1] + 0.25 * (RR[2:] + RR[:-2]); RR = np.maximum(S, RAW)
kk = ys > 4.9
for _ in range(40):   # 어깨 둥글게
    S = RR.copy(); S[1:-1] = 0.5 * RR[1:-1] + 0.25 * (RR[2:] + RR[:-2]); RR = np.where(kk[:, None], np.maximum(S, RAW), RR)
# 목 둘레: 리본 매는 목선은 목에 붙게
nb = np.clip((ys - 5.95) / 0.3, 0, 1)[:, None]; nb = nb * nb * (3 - 2 * nb)
RR = (1 - nb) * RR + nb * (smooth_rows(RAW.copy(), 4) + 0.04)

# 블라우스: 가슴에서 아래로 천이 늘어지고(살을 따라 좁아지지 않게), 허리 밴드 위에서 살짝 부풀어 밴드 속으로 모인다
iw = int(np.argmin(np.abs(ys - YW)))
ich = int(np.argmin(np.abs(ys - 4.3)))
bl = RR.copy()
for i in range(ich - 1, iw - 1, -1): bl[i] = np.maximum(bl[i], bl[i + 1] * 0.975)
yb = ys[:, None]
bump = PUFF * np.exp(-((yb - (YW + 0.35)) / 0.35) ** 2) * (0.6 + 0.4 * np.cos(phi) ** 2)   # 앞이 조금 더 부풂
ease = BEASE * np.clip((yb - YW) / 0.4, 0, 1) * np.clip((5.6 - yb) / 0.5, 0, 1)
RR = np.where(yb > YW, bl + ease + bump, RR)

# 스커트: 허리 밴드는 몸에 붙고, 엉덩이 가장 넓은 곳 아래부터 곧게 퍼지는 A라인
lo = (ys > 0.0) & (ys < YW)
hipi = int(np.argmax(RR[lo].mean(1))) + int(np.nonzero(lo)[0][0]); yhip = ys[hipi]
for c in range(C):
    e_ = E('EASE', 0.06) * np.clip((YW - WB - ys) / (YW - WB - yhip), 0, 1) ** 1.5
    RR[:iw, c] += e_[:iw]
    rh = RR[hipi, c]; k = FL * (FLF + (1 - FLF) * side[c])
    yy = ys[:hipi]; RR[:hipi, c] = np.maximum(rh + k * (yhip - yy), RR[:hipi, c] * (yy > E('KY', 0.0)))
for _ in range(6):
    S_ = RR.copy(); S_[1:-1] = 0.5 * RR[1:-1] + 0.25 * (RR[2:] + RR[:-2]); RR = np.where((ys < YW - WB)[:, None], np.maximum(S_, RAW * (ys > 0.0)[:, None]), RR)
print('hip y', round(float(yhip), 2), 'hem r side/front', np.round(RR[np.searchsorted(ys, HEM), [C // 4, C // 2]], 2))

ytop = NECK + 0.05 - 0.12 * np.exp(-(phi / 0.8) ** 2)
s = np.linspace(0, 1, R) ** 1.05
Y = ytop[None, :] + (HEM - ytop[None, :]) * s[:, None]
X = np.zeros((R, C, 3))
ph0 = np.random.default_rng(5).uniform(0, 2 * np.pi)
for c in range(C):
    r = np.interp(Y[:, c], ys, RR[:, c]); z0 = np.interp(Y[:, c], ys, czf)
    dep = np.clip((YW - WB - 0.2 - Y[:, c]) / (YW - WB - 0.2 - HEM), 0, 1) ** 1.2      # 치마 큰 주름
    r = r + FOLD * dep * (np.sin(NF * th[c] + ph0) * (0.55 + 0.45 * side[c]) + 0.4)
    bg = np.exp(-((Y[:, c] - (YW + 0.3)) / 0.4) ** 2) * (Y[:, c] > YW)                 # 블라우스 허리 위 잔주름
    r = r + 0.035 * bg * np.sin(17 * th[c] + 1.3)
    X[:, c, 0] = np.sin(th[c]) * (r + OFF); X[:, c, 1] = Y[:, c]; X[:, c, 2] = z0 + np.cos(th[c]) * (r + OFF)
U = np.tile(np.arange(C) / C, (R, 1)); V = 0.02 + 0.76 * np.clip((YMAX - Y) / (YMAX - HEM), 0, 1)
pos, uv, F = grid_mesh(X, U, V)
COL = np.ones(len(pos)); COL[:C + 1] = 0.85
WV = 0.02 + 0.76 * (YMAX - YW) / (YMAX - HEM); WV2 = 0.02 + 0.76 * (YMAX - YW + WB) / (YMAX - HEM)
print('waist v', round(WV, 4), 'band bottom v', round(WV2, 4))
nbody = len(pos); nbf = len(F)

def surf_at(c, y, out):   # 몸판 c 줄의 높이 y 점(겉으로 out)
    i = np.clip(np.interp(-y, -Y[:, c], np.arange(R)), 0, R - 1); a = int(np.floor(i)); b = min(a + 1, R - 1); f = i - a
    p = (1 - f) * X[a, c] + f * X[b, c]; return p + np.array([np.sin(th[c]), 0, np.cos(th[c])]) * out

parts_p, parts_u, parts_f, parts_c = [], [], [], []
def add(p, u, f, c):
    global pos, uv, F, COL
    F = np.concatenate([F, f + len(pos)]); pos = np.concatenate([pos, p]); uv = np.concatenate([uv, u]); COL = np.r_[COL, c]

# 소매(2026-12-05 사용자: 반팔): 어깨가 둥글게 부푼 퍼프 반팔, 위팔 가운데쯤 끝단이 고무줄처럼 모인다.
# LONG=1이면 처음 시안(손목 단에서 모이는 긴 비숍 소매)
LONG = E('LONG', 0) > 0
TS1 = E('TS1', 1.97 if LONG else 0.5); CT = E('CT', 1.78 if LONG else 0.41)   # 소매 끝, 단 시작
if LONG:
    off = lambda t: (0.05 + E('SHB', 0.08) * np.clip(1 - t / 0.4, 0, 1) + E('SP1', 0.07) * np.exp(-((t - 0.25) / 0.25) ** 2)
                     + E('SP2', 0.13) * np.clip((t - 0.6) / 1.1, 0, 1) ** 1.3 - E('CUF', 0.2) * np.clip((t - CT) / 0.05, 0, 1))
else:
    off = lambda t: (0.05 + E('SHB', 0.08) * np.clip(1 - t / 0.4, 0, 1) + E('SP1', 0.16) * np.sin(np.pi * np.clip((t + 0.1) / (CT + 0.1), 0, 1)) ** 0.8
                     - E('CUF', 0.02) * np.clip((t - CT) / 0.03, 0, 1))
arm_in = np.zeros(len(B.P), bool)
sl0 = len(pos)
for sd in ('l', 'r'):
    Xs, ts, ins = sleeve(B, sd, E('CAP0', -0.1), TS1, off, CS=32, RS=40 if LONG else 18); arm_in |= ins
    RS_, CS_ = Xs.shape[:2]
    # 주름: 어깨 위(부푼 머리)와 끝단 위에서 둘레 방향 물결
    ang = 2 * np.pi * np.arange(CS_) / CS_
    for i, t in enumerate(ts):
        a = 0.02 * np.exp(-((t - 0.05) / 0.15) ** 2) * LONG + E('GA', 0.03) * np.exp(-((t - (CT - 0.1)) / (0.12 if LONG else 0.1)) ** 2) * (t < CT + 0.01)
        if a > 1e-4:
            cen = Xs[i].mean(0); Xs[i] = cen + (Xs[i] - cen) * (1 + a / 0.3 * np.sin(12 * ang + 0.7))[:, None]
    vv = np.where(ts < CT, 0.80 + 0.138 * (ts - ts[0]) / (CT - ts[0]), 0.938 + 0.012 * (ts - CT) / max(TS1 - CT, 1e-3))   # 단은 v 0.938~0.95
    p, u, f = grid_mesh(Xs, np.tile(np.arange(CS_) / CS_, (RS_, 1)), np.tile(vv[:, None], (1, CS_)))
    cc = np.ones((RS_, CS_ + 1)); cc[ts > CT + 0.01] = 0.9
    add(p, u, f, cc.ravel())
sl1 = len(pos)

# 리본: 목 앞에서 매듭 + 양옆 고리 두 개 + 가슴 위로 늘어진 끈 두 개
cf = C // 2
k0 = surf_at(cf, ytop[cf] - 0.12, 0.07)                       # 매듭 자리
rb0 = len(pos)
def ribbon(path, wid, nrm, v0, v1, colv=1.0):
    """중심선 path, 폭 wid(점마다), 폭 방향 nrm(점마다) → 띠"""
    Xr = np.stack([path - nrm * wid[:, None] / 2, path + nrm * wid[:, None] / 2], 1)
    n_ = len(path)
    p, u, f = grid_mesh(Xr, np.tile([0.3, 0.7], (n_, 1)), np.tile(np.linspace(v0, v1, n_)[:, None], (1, 2)), closed_u=False)
    add(p, u, f, np.full(len(p), colv))
LW = E('LW', 0.85); LH = E('LH', 0.2)
for sg in (1, -1):
    # 고리: 매듭에서 옆으로 나갔다가(앞면) 뒤쪽으로 돌아오는 납작한 고리. 폭은 세로, 끝이 넓다
    t = np.linspace(0, 2 * np.pi, 33)
    px = sg * LW * (0.5 - 0.5 * np.cos(t)) ** 0.85
    pz = 0.07 * np.sin(t) * 0.5 + 0.035 * (np.cos(t) - 1) * -0.3
    py = 0.06 * np.sin(t) * (0.5 - 0.5 * np.cos(t)) - E('DROOP', 0.1) * (0.5 - 0.5 * np.cos(t)) ** 1.5   # 고리 끝이 살짝 처짐
    path = k0 + np.stack([px, py, pz], 1)
    wid = 0.06 + 2 * LH * np.sqrt(np.clip(np.sin(np.pi * (0.5 - 0.5 * np.cos(t)) * 0.9), 0, 1)) * (0.5 - 0.5 * np.cos(t)) ** 0.6   # 매듭 쪽 좁고 끝은 둥글게
    nrm = np.tile([0, 1.0, 0], (len(t), 1))
    ribbon(path, wid, nrm, 0.96, 0.975)
    # 끈: 매듭 아래에서 가슴 위로 늘어짐(블라우스 겉을 따라감)
    cc_ = int(np.argmin(np.abs(phi - 0.12) + 9 * (np.sign(np.sin(th)) != sg)))
    L = E('TL', 1.3) + (0.12 if sg < 0 else 0)
    yy = np.linspace(k0[1] - 0.05, k0[1] - L, 14)
    path = np.array([surf_at(cf if j == 0 else cc_, y_, 0.06) for j, y_ in enumerate(yy)])
    path[:, 0] = k0[0] + sg * E('TSPR', 0.3) * np.linspace(0, 1, 14) ** 1.3 + sg * 0.03   # 아래로 갈수록 벌어짐
    for j in range(14): path[j, 2] = surf_at(cf, path[j, 1], 0.06)[2] if abs(path[j, 0]) < 0.3 else path[j, 2]
    wid = np.linspace(0.1, 0.18, 14)
    nrm = np.tile([1.0, 0, 0], (14, 1))
    ribbon(path, wid, nrm, 0.976, 0.99)
# 매듭: 작은 띠 고리
t = np.linspace(0, 2 * np.pi, 17)
ring = k0 + np.stack([0.055 * np.sin(t), np.zeros_like(t), 0.04 * np.cos(t) - 0.0], 1)
Xk = np.stack([ring + [0, 0.065, 0], ring - [0, 0.065, 0]], 0)
p, u, f = grid_mesh(Xk, np.tile(np.linspace(0, 1, 17), (2, 1)), np.tile([[0.96], [0.97]], (1, 17)), closed_u=False)
add(p, u, f, np.full(len(p), 0.9))
rb1 = len(pos)

# 뼈 묶음
trunk = ~B.isarm & ~B.ishead
tk = cKDTree(B.P[trunk])
d, i = tk.query(pos, k=8); w = 1 / (d + 1e-3) ** 2; w /= w.sum(1)[:, None]
W = np.einsum('nk,nkb->nb', w, B.D[np.nonzero(trunk)[0][i]])
sy = np.clip((0.9 - pos[:, 1]) / 0.9, 0, 1)
sx = np.clip(0.5 + pos[:, 0] / 2.4, 0, 1); sx = sx * sx * (3 - 2 * sx)
for a, b in (('thigh_l', 'thigh_r'), ('calf_l', 'calf_r')):
    ia, ib = B.bn.index(a), B.bn.index(b); tot = W[:, ia] + W[:, ib]
    W[:, ia] = (1 - sy) * W[:, ia] + sy * tot * sx; W[:, ib] = (1 - sy) * W[:, ib] + sy * tot * (1 - sx)
hh = np.clip((E('HFY', 0.5) - pos[:, 1]) / E('HFD', 2.5), 0, E('HEMFOLLOW', 0.6))[:, None]
TW = np.zeros_like(W); TW[:, B.bn.index('thigh_l')] = sx; TW[:, B.bn.index('thigh_r')] = 1 - sx
W = (1 - hh) * W + hh * TW
pel = B.bn.index('pelvis'); m = np.clip((1.2 - pos[:, 1]) / 2.0, 0, E('PELM', 0.25))
W = W * (1 - m[:, None]); W[:, pel] += m
sl = np.zeros(len(pos), bool); sl[sl0:sl1] = True
W[sl] = near_weights(B, pos[sl], B.isarm | (B.bonew(('clavicle',)) > 0.3), k=6)
shm = (np.abs(pos[:, 0]) > 1.0) & (pos[:, 1] > 4.5) & ~sl
shm[rb0:rb1] = False
W[shm] = near_weights(B, pos[shm], np.ones(len(B.P), bool))

# 가려진 몸 면
zc = np.interp(B.P[:, 1], ys, czf)
ph = np.arctan2(B.P[:, 0], B.P[:, 2] - zc); thn = (ph - np.pi) % (2 * np.pi) / (2 * np.pi) * C
rb = np.hypot(B.P[:, 0], B.P[:, 2] - zc)
c0 = np.floor(thn).astype(int) % C; c1 = (c0 + 1) % C; fr = thn - np.floor(thn)
rg = np.array([(1 - f) * np.interp(y, ys, RR[:, a]) + f * np.interp(y, ys, RR[:, b]) for y, a, b, f in zip(B.P[:, 1], c0, c1, fr)])
yt = (1 - fr) * ytop[c0] + fr * ytop[c1]
inside = (B.P[:, 1] > HEM + 0.1) & (B.P[:, 1] < yt - 0.2) & (rb < rg + OFF * 0.5) & ~B.isarm
hid = set(hide_faces(B, pos[:nbody], F[:nbf], inside=inside, margin_ring=False).tolist())
pit = (np.abs(B.P[:, 0]) > 0.95) & (np.abs(B.P[:, 0]) < 2.15) & (B.P[:, 1] > 4.4) & (B.P[:, 1] < 5.4)
hid |= set(np.nonzero((pit | arm_in)[B.F].all(1))[0].tolist())
hid = sorted(hid)
print('blouse verts', len(pos), 'tris', len(F), 'hidden body faces', len(hid))
mesh = mesh_json('blouse', pos, uv, F, W, B.NB, 'blouse_01.jpg', {'double': True, 'rough': E('ROUGH', 0.7),
                 'col': [round(float(x), 2) for x in COL]}, nsmooth=int(E('NSM', 4)))
json.dump({'shape': 'blouse', 'meshes': [mesh], 'hide': runs(hid)}, open(DST, 'w'), separators=(',', ':'))
print('size', os.path.getsize(DST))
