# 실크 가운(로브) (2026-12-04): 무릎 길이, 깊지 않은 V넥 숄칼라, 팔꿈치까지 넓은 소매, 허리끈과 늘어진 끈
# python3 robe.py 기본몸.json 출력.json
# 몸통: 높이마다 몸 단면(팔 뺀 볼록 껍질)을 재서 목까지 올라가는 원통을 짜고, 앞 V자 부분만 비운다(슬립과 같은 방식).
# 소매: 윗팔 뼈를 축으로 팔 단면을 재서 팔꿈치 쪽으로 넓어지는 통. 깃·소매끝·허리끈은 점 색(col)으로 조금 어둡게.
import json, os, sys
import numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from garment import Body, hull_radius, smooth_rows, grid_mesh, hide_faces, runs, mesh_json

SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, d: float(os.environ.get(k, d))
HEM = E('HEM', -2.9); OFF = E('OFF', 0.07); FLARE = E('FLARE', 0.08)
YV = E('YV', 4.15); VK = E('VK', 0.42); NECK = E('NECK', 5.95); TRIM = E('TRIM', 0.6)
C, R = 60, 56
M = json.load(open(SRC)); B = Body(M)
trunk = ~B.isarm & ~B.ishead
cols = []

# ---- 몸통
ys = np.arange(HEM - 0.2, NECK + 0.15, 0.1)
th = np.pi + 2 * np.pi * np.arange(C) / C
phi = np.abs((th - np.pi) % (2 * np.pi) - np.pi)
XSH = E('XSH', 1.55)
def sec(y):   # 어깨 높이에서는 어깨 끝(팔 살 중 몸 가까운 쪽)까지 넣어 몸통이 어깨를 덮게
    p = B.section(y)
    if y > 4.6:
        q = B.section(y, exclude_arms=False); q = q[np.abs(q[:, 0]) < XSH]
        p = np.vstack([p, q])
    return p
cz = np.array([np.median(B.section(y)[:, 1]) for y in ys])
cz = np.convolve(np.pad(cz, 3, mode='edge'), np.ones(7) / 7, 'valid')
RAW = np.array([hull_radius(sec(y), np.array([0, z]), th) for y, z in zip(ys, cz)])
RR = np.maximum(smooth_rows(RAW.copy(), 3), RAW)
for _ in range(10):
    S = RR.copy(); S[1:-1] = 0.5 * RR[1:-1] + 0.25 * (RR[2:] + RR[:-2]); RR = np.maximum(S, RAW)
hipi = np.argmax(RR[(ys > 0.2) & (ys < 2.0)].mean(1)) + np.nonzero(ys > 0.2)[0][0]
for i in range(hipi - 1, -1, -1): RR[i] = np.maximum(RR[i], RR[i + 1]) + FLARE * 0.1
# 윗선: 앞은 V(가운데 YV에서 옆으로 갈수록 올라감), 나머지는 목둘레
xr = np.sin(np.minimum(phi, np.pi / 2)) * 1.05
ytop = np.where(phi < np.pi / 2, np.minimum(NECK, YV + xr / VK), NECK)   # V는 앞에만
s = np.linspace(0, 1, R) ** 1.15
Y = ytop[None, :] + (HEM - ytop[None, :]) * s[:, None]
X = np.zeros((R, C, 3))
for c in range(C):
    r = np.interp(Y[:, c], ys, RR[:, c]); z0 = np.interp(Y[:, c], ys, cz)
    r = r + 0.12 * np.clip((Y[:, c] - (HEM + 1.0)) / -1.0, 0, 1) ** 1.5      # 밑단 여유
    r = r + 0.10 * np.clip((Y[:, c] - 5.3) / 0.6, 0, 1)                       # 목 뒤 깃은 목에서 조금 떨어져 선다
    X[:, c, 0] = np.sin(th[c]) * (r + OFF); X[:, c, 1] = Y[:, c]; X[:, c, 2] = z0 + np.cos(th[c]) * (r + OFF)
# 깃(숄칼라): 윗선에서 아래로 0.35 안쪽은 조금 더 바깥으로 접혀 나온 것처럼 + 어둡게
dtop = np.abs(Y - ytop[None, :])
fold = np.clip(1 - dtop / E('COLLAR', 0.38), 0, 1)
nrm = np.stack([np.sin(th), np.zeros(C), np.cos(th)], 1)
X += (0.05 * fold)[:, :, None] * nrm[None, :, :]
U = np.tile(np.arange(C) / C, (R, 1)); V = 0.02 + 0.9 * s[:, None] * np.ones((1, C))
pos, uv, F = grid_mesh(X, U, V)
colg = 1 - (1 - TRIM) * (fold > 0.15)
colg = np.where(np.arange(R)[:, None] >= R - 2, TRIM, colg)         # 밑단 단
# 여밈선: 앞 오른쪽(K 기준 왼쪽 x+) 세로 선 — 허리 아래는 x=0.25, 위는 V 가장자리를 따라감
fx = np.where(Y < YV, 0.28, (Y - YV) * VK)
xl = np.sin(th)[None, :] * np.interp(Y, ys, RR.mean(1))
colg = np.where((np.abs(xl - fx) < 0.07) & (np.cos(th)[None, :] > 0.3) & (Y < YV), TRIM, colg)
cols.append(np.concatenate([colg, colg[:, :1]], 1).ravel())

# 몸통 안에 들어간 몸 점
ph = np.arctan2(B.P[:, 0], B.P[:, 2] - np.interp(B.P[:, 1], ys, cz)); thn = (ph - np.pi) % (2 * np.pi) / (2 * np.pi) * C
rb = np.hypot(B.P[:, 0], B.P[:, 2] - np.interp(B.P[:, 1], ys, cz))
c0 = np.floor(thn).astype(int) % C; c1 = (c0 + 1) % C; fr = thn - np.floor(thn)
rg = np.array([(1 - f) * np.interp(y, ys, RR[:, a]) + f * np.interp(y, ys, RR[:, b]) for y, a, b, f in zip(B.P[:, 1], c0, c1, fr)])
yt = (1 - fr) * ytop[c0] + fr * ytop[c1]
inside = (np.abs(B.P[:, 0]) < XSH - 0.05) & (B.P[:, 1] > HEM + 0.1) & (B.P[:, 1] < yt - 0.25) & (rb < rg + OFF * 0.5)


# ---- 소매
def plane_pts(Fs, p0, n):
    pts = []
    sd = (B.P - p0) @ n
    for a, b in ((0, 1), (1, 2), (2, 0)):
        da, db = sd[Fs[:, a]], sd[Fs[:, b]]; ok = da * db <= 0
        t = da[ok] / np.where(np.abs(da[ok] - db[ok]) < 1e-9, 1, da[ok] - db[ok])
        pa, pb = B.P[Fs[ok, a]], B.P[Fs[ok, b]]; pts.append(pa + (pb - pa) * t[:, None])
    return np.concatenate(pts)


sleeve_parts = []; arm_inside = np.zeros(len(B.P), bool)
CS, RS = 28, 16
for sd_ in ('l', 'r'):
    bn = B.bone('upperarm_' + sd_); a = np.array(bn['head']); b = np.array(bn['tail']); L = np.linalg.norm(b - a); ax = (b - a) / L
    up = np.array([0, 0, 1.0]); e1 = np.cross(ax, up); e1 /= np.linalg.norm(e1); e2 = np.cross(ax, e1)
    armw = B.bonew(('upperarm_' + sd_, 'lowerarm_' + sd_)) > 0.3
    Fa = B.F[armw[B.F].all(1)]
    ts = np.linspace(E('SL0', -0.06), E('SL1', 1.02), RS)
    ang = 2 * np.pi * np.arange(CS) / CS
    Xs = np.zeros((RS, CS, 3)); Xs_r = []
    for i, t in enumerate(ts):
        p0 = a + ax * L * t; q = plane_pts(Fa, p0, ax) - p0
        q2 = np.stack([q @ e1, q @ e2], 1); q2 = q2[np.linalg.norm(q2, axis=1) < 1.2]
        good = len(q2) > 5 and t > 0.08
        r = hull_radius(q2, np.zeros(2), ang) if good else None
        if r is not None: r = np.where(r < 0.2, np.median(r), r)
        Xs_r.append(r)
    first = next(r for r in Xs_r if r is not None)
    for i, t in enumerate(ts):
        p0 = a + ax * L * t; r = Xs_r[i] if Xs_r[i] is not None else first
        off = 0.08 + E('SHOULDER', 0.06) * max(0, 0.2 - t) / 0.34 + E('WIDE', 0.42) * max(t, 0) ** 1.6
        rr = smooth_rows(r[None, :].copy(), 2)[0] + off
        Xs[i] = p0 + np.outer(np.sin(ang) * rr, e1) + np.outer(np.cos(ang) * rr, e2)
    # 소매 안 팔 점
    d = B.P - a; tt = d @ ax / L; rad = np.linalg.norm(d - np.outer(d @ ax, ax), axis=1)
    arm_inside |= armw & (tt > -0.25) & (tt < 0.95) & (rad < 0.9)
    Us = np.tile(np.arange(CS) / CS, (RS, 1)); Vs = np.tile(np.linspace(0.93, 0.99, RS)[:, None], (1, CS))
    p, u, f = grid_mesh(Xs, Us, Vs)
    cs = np.ones((RS, CS + 1)); cs[-2:] = TRIM
    sleeve_parts.append((p, u, f, cs.ravel()))

# ---- 허리끈: 허리 둘레 띠 + 앞에서 늘어진 두 가닥
yb = E('BELTY', 2.45); bi = np.argmin(np.abs(ys - yb))
belt_rows = []
for dy in (0.13, 0.0, -0.13):
    y = yb + dy; r = np.array([np.interp(y, ys, RR[:, c]) for c in range(C)]) + OFF + 0.05; z0 = np.interp(y, ys, cz)
    belt_rows.append(np.stack([np.sin(th) * r, np.full(C, y), z0 + np.cos(th) * r], 1))
Xb = np.array(belt_rows); pb, ub, fb = grid_mesh(Xb, np.tile(np.arange(C) / C, (3, 1)), np.full((3, C), 0.95))
cb = np.full(len(pb), E('BELTC', 0.72))
tails = []
cf = int(np.argmin(np.abs(phi - 0.45) + (np.sin(th) < 0) * 9))      # K 기준 왼쪽 앞(x+)에 매듭
kn = Xb[1, cf] + np.array([0, 0, 0.04])
for j, (dx, ln) in enumerate(((0.10, 1.5), (-0.06, 1.15))):
    n = 9; tline = np.linspace(0, 1, n)
    ctr = np.stack([kn[0] + dx * tline * 2, kn[1] - ln * tline, kn[2] + 0.06 + 0.04 * tline], 1)
    w = 0.09
    pts = np.concatenate([ctr - [w, 0, 0], ctr + [w, 0, 0]])
    ff = [[k, n + k, k + 1] for k in range(n - 1)] + [[k + 1, n + k, n + k + 1] for k in range(n - 1)]
    tails.append((pts, np.tile([[0.5, 0.95]], (2 * n, 1)), np.array(ff), np.full(2 * n, E('BELTC', 0.72))))

# ---- 합치기
parts = [(pos, uv, F, cols[0])] + sleeve_parts + [(pb, ub, fb, cb)] + tails
P_, U_, F_, C_ = [], [], [], []; base = 0
for p, u, f, c in parts:
    P_.append(p); U_.append(u); F_.append(f + base); C_.append(c); base += len(p)
pos = np.concatenate(P_); uv = np.concatenate(U_); F = np.concatenate(F_); col = np.concatenate(C_)
nt = len(cols[0])   # 몸통 점 수

# ---- 뼈 묶음: 몸통은 몸통 살, 소매는 팔 살, 치마 아래는 다리 사이에서 갈라지지 않게
tk = cKDTree(B.P[trunk]); ti = np.nonzero(trunk)[0]
d, i = tk.query(pos, k=8); w = 1 / (d + 1e-3) ** 2; w /= w.sum(1)[:, None]
W = np.einsum('nk,nkb->nb', w, B.D[ti[i]])
s0 = nt; s1 = nt + sum(len(sp[0]) for sp in sleeve_parts)
armi = np.nonzero(B.isarm | (B.bonew(('clavicle',)) > 0.3))[0]; ak = cKDTree(B.P[armi])
d, i = ak.query(pos[s0:s1], k=6); w = 1 / (d + 1e-3) ** 2; w /= w.sum(1)[:, None]
W[s0:s1] = np.einsum('nk,nkb->nb', w, B.D[armi[i]])
# 몸통의 어깨 부분은 팔 살까지 포함한 가장 가까운 살을 따른다(팔을 내려도 어깨 살이 뚫고 나오지 않게)
sh = (np.abs(pos[:nt, 0]) > 1.0) & (pos[:nt, 1] > 4.5)
d, i = B.tree.query(pos[:nt][sh], k=8); w = 1 / (d + 1e-3) ** 2; w /= w.sum(1)[:, None]
W[np.nonzero(sh)[0]] = np.einsum('nk,nkb->nb', w, B.D[i])
sy = np.clip((0.9 - pos[:, 1]) / 0.9, 0, 1); sy[s0:s1] = 0
sx = np.clip(0.5 + pos[:, 0] / 1.8, 0, 1); sx = sx * sx * (3 - 2 * sx)
for a_, b_ in (('thigh_l', 'thigh_r'), ('calf_l', 'calf_r')):
    ia, ib = B.bn.index(a_), B.bn.index(b_); tot = W[:, ia] + W[:, ib]
    W[:, ia] = (1 - sy) * W[:, ia] + sy * tot * sx; W[:, ib] = (1 - sy) * W[:, ib] + sy * tot * (1 - sx)
hh = np.clip((0.3 - pos[:, 1]) / 2.5, 0, 0.7)[:, None]; hh[s0:s1] = 0
TW = np.zeros_like(W); TW[:, B.bn.index('thigh_l')] = sx; TW[:, B.bn.index('thigh_r')] = 1 - sx
W = (1 - hh) * W + hh * TW
pel = B.bn.index('pelvis'); m = np.clip((0.6 - pos[:, 1]) / 2.4, 0, 0.5); m[s0:s1] = 0
W = W * (1 - m[:, None]); W[:, pel] += m

# ---- 가려진 몸 면: 몸통(빛 선 + 안쪽) + 소매 속 윗팔
pit = (np.abs(B.P[:, 0]) > 0.95) & (np.abs(B.P[:, 0]) < 2.15) & (B.P[:, 1] > 4.4) & (B.P[:, 1] < 5.4)   # 겨드랑이·어깨 뒤: 몸통과 소매가 만나는 곳은 통째로 덮인다
hid = set(hide_faces(B, pos[:nt], F[:len(F_[0])], inside=inside, margin_ring=False).tolist())
hid |= set(np.nonzero((pit | arm_inside)[B.F].all(1))[0].tolist())
fa = arm_inside[B.F].all(1); hid |= set(np.nonzero(fa)[0].tolist())
hid = sorted(hid)
print('robe verts', len(pos), 'tris', len(F), 'hidden body faces', len(hid))
mesh = mesh_json('robe', pos, uv, F, W, B.NB, 'robe_01.jpg', {'double': True, 'rough': 0.4, 'col': np.round(col, 2).tolist()}, nsmooth=4)
json.dump({'shape': 'robe', 'meshes': [mesh], 'hide': runs(hid)}, open(DST, 'w'), separators=(',', ':'))
print('size', os.path.getsize(DST))
