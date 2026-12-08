# 슬립 원피스 (2026-12-04): 가는 끈, 앞 가슴 위 살짝 늘어진 넥, 몸에 붙는 실크, 무릎 위 길이
# python3 slip.py 기본몸.json 출력.json
# 몸 단면(팔 뺀 볼록 껍질)을 높이마다 재서 원통형 천을 짜고, 엉덩이 아래는 천이 떨어지듯 좁아지지 않게 한다.
import json, os, sys
import numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from garment import Body, hull_radius, smooth_rows, grid_mesh, hide_faces, runs, mesh_json, near_weights

SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, d: float(os.environ.get(k, d))
HEM = E('HEM', -2.0)          # 밑단 높이(무릎 -3.1, 사타구니 약 0.3)
OFF = E('OFF', 0.05)          # 살에서 띄우는 거리(0.1m 단위 → 5mm)
FLARE = E('FLARE', 0.09)      # 엉덩이 아래로 내려갈수록 퍼지는 정도(0.1 단위 높이당)
COWL = E('COWL', 0.03)        # 앞 가운데 넥이 늘어지는 정도
NAME_ = os.environ.get('NAME', 'slip')
SXM = E('SXM', 2.2)   # 2026-12-06 새 몸: 손가락 살이 팔로 안 잡혀(벌린 기본 자세에서 손이 x 3~4) 몸통 단면·묶음에서 뺀다
C, R = 56, int(E('R', 44))                 # 둘레 칸, 세로 칸
M = json.load(open(SRC)); B = Body(M)

# 1) 높이마다 단면 볼록 껍질 반지름
ys = np.arange(HEM - 0.2, 5.0, 0.1)
th = np.pi + 2 * np.pi * np.arange(C) / C       # u=0 이 등 가운데, u=0.5 가 앞 가운데
cz = []; RR = []
for y in ys:
    pts = B.section(y, xmin=-SXM, xmax=SXM); c = np.array([0.0, np.median(pts[:, 1])]); cz.append(c[1]); RR.append(hull_radius(pts, c, th))
cz = np.array(cz); RR = np.array(RR)
cz = np.convolve(np.pad(cz, 3, mode='edge'), np.ones(7) / 7, 'valid')   # 중심이 들쭉날쭉하지 않게
if 'CZ' in os.environ: cz[:] = E('CZ', 0.45)   # 2026-12-06 수건: 중심을 고정(높이마다 중심이 흔들리면 '반지름으로 곧은 선'이 실제로는 볼록해짐)
RR = np.array([hull_radius(B.section(y, xmin=-SXM, xmax=SXM), np.array([0, z]), th) for y, z in zip(ys, cz)])
RAW = RR.copy()
RR = smooth_rows(RR, 3)
RR = np.maximum(RR, RAW)
# 세로로 매끈하게(허리 오목을 조금 메움) — 살보다 안으로 들어가지 않게
for _ in range(int(E('VSM', 10))):
    S = RR.copy(); S[1:-1] = 0.5 * RR[1:-1] + 0.25 * (RR[2:] + RR[:-2]); RR = np.maximum(S, RAW)
# 엉덩이 가장 넓은 곳 아래는 천이 떨어진다: 아래로 갈수록 줄지 않고, 조금씩 퍼진다
if HEM < 1.9:   # 엉덩이 아래로 내려오는 옷만(브래지어처럼 짧은 띠는 건너뜀)
    hipi = np.argmax(RR[(ys > 0.2) & (ys < 2.0)].mean(1)) + np.nonzero(ys > 0.2)[0][0]
    yhip = ys[hipi]
    for i in range(hipi - 1, -1, -1):
        RR[i] = np.maximum(RR[i], RR[i + 1]) + FLARE * 0.1
    if E('TIGHT', 0) > 0:   # 2026-12-08 K 의상 15 승무원 치마(사용자 "완전 타이트, 몸에 딱 붙게"): 엉덩이 아래를 떨어지는 천 대신 다리 묶음 껍질 쪽으로(1이면 껍질 그대로) + 세로로 조금 매끈하게
        tt = E('TIGHT', 0); D = RR.copy(); D[:hipi] = (1 - tt) * RR[:hipi] + tt * RAW[:hipi]
        for _ in range(int(E('TSM', 4))):
            S2 = D.copy(); S2[1:hipi] = 0.5 * D[1:hipi] + 0.25 * (D[2:hipi + 1] + D[0:hipi - 1]); D = np.maximum(S2, RAW)
        RR = D
else: hipi = 0; yhip = float(ys[0])
print('hip y', round(float(yhip), 2), 'hem r front/side', np.round(RR[0, [C // 2, C // 4]], 2))

if E('STRAIGHT', 0) > 0:   # 2026-12-06 수건: 가슴(YB)과 엉덩이 가장 넓은 곳 사이를 곧게(허리를 따라가지 않음). 1이면 직선, 0.5면 반쯤
    YB = E('YB', 3.9); ib = int(np.argmin(np.abs(ys - YB))); st = E('STRAIGHT', 0)
    for i in range(hipi, ib + 1):
        t = (ys[i] - yhip) / (ys[ib] - yhip); line = RR[hipi] * (1 - t) + RR[ib] * t
        RR[i] = np.maximum(RR[i], RR[i] + st * (line - RR[i]))
if E('ENV', 0) > 0:   # 2026-12-06 수건(사용자: 위에서 아래로 완전히 일자, 엉덩이만 조금): 열마다 팽팽한 천(위로 볼록한 껍질)으로 — 가슴·엉덩이 사이 오목을 모두 직선으로 메움
    ev = E('ENV', 0); m = np.nonzero((ys >= HEM - 0.05) & (ys <= E('ENVTOP', 4.6)))[0]
    for c in range(C):
        h = []
        for i in m:
            while len(h) >= 2 and (RR[h[-1], c] - RR[h[-2], c]) * (ys[i] - ys[h[-2]]) <= (RR[i, c] - RR[h[-2], c]) * (ys[h[-1]] - ys[h[-2]]): h.pop()
            h.append(i)
        line = np.maximum(np.interp(ys[m], ys[h], RR[h, c]), RR[m, c])
        hang = np.maximum.accumulate(RR[m, c][::-1])[::-1]   # 위에서 걸려 곧게 늘어진 천: 위쪽에서 가장 나온 곳 아래로는 세로로 떨어짐
        kb = 1 - (1 - E('BK', 1)) * np.clip(-np.cos(th[c]), 0, 1) ** E('BKP', 1.0)   # 등 쪽은 BK만큼만 비스듬한 직선 쪽으로(0이면 등은 세로로 떨어지다 엉덩이만 나옴)
        if E('HANG', 0) > 0: line = hang + kb * (np.maximum(line, hang) - hang)
        RR[m, c] += ev * (1 - E('BACKFIT', 0) * np.clip(-np.cos(th[c]), 0, 1) ** E('BACKFITP', 0.6)) * (1 - E('SIDEFIT', 0) * np.abs(np.sin(th[c])) ** E('SIDEFITP', 1.5)) * (line - RR[m, c])   # SIDEFIT(2026-12-06 사용자: 앞은 안 붙고 양옆만): 옆구리 쪽은 곧게 펴지 않고 몸 선을 따름   # BACKFIT: 등 쪽은 곧게 펴지 않고 몸을 따라 붙임(엉덩이가 더 나와 보임)
    vt = E('VERT', 0)   # 옆선을 세로로(원통): 옆 열일수록 그 열의 가장 큰 반지름 쪽으로
    if vt > 0:
        wv = vt * np.abs(np.sin(th)) ** E('VERTP', 1.0) * (1 - E('BACKFIT', 0) * (np.cos(th) < 0) * np.clip(-np.cos(th), 0, 1) ** 0.5)
        RR[m] += wv[None, :] * (RR[m].max(0)[None, :] - RR[m])
# 2) 윗선: 앞 가운데 살짝 처짐(카울), 끈 자리 높게, 옆구리 낮게, 등 더 낮게
phi = np.abs((th - np.pi) % (2 * np.pi) - np.pi)    # 앞에서 잰 각: 0=앞 가운데, π=등 가운데
k = [0.0, 0.33, 0.62, 1.05, 1.57, 2.3, np.pi]
STRAPS = os.environ.get('STRAPS', '0') == '1'   # 2026-12-04 사용자: 어깨끈 없는 쪽으로
yv = [E('TOPC', 4.10), 4.47, E('TOPS', 4.56), 4.42, 4.22, 4.0, E('TOPB', 3.9)] if STRAPS else \
     [E('TOPC', 4.10), 4.47, E('TOPS', 4.56), 4.48, 4.36, 4.28, E('TOPB', 4.24)]   # 끈 없이 받쳐 입은 것처럼 옆·등 윗선을 올림
if os.environ.get('YVS'): yv = [float(t) for t in os.environ['YVS'].split(',')]   # 2026-12-06 브래지어: 윗선 높이 7곳을 직접(앞 가운데→컵→옆→등)
ytop = np.interp(phi, k, yv)
s = np.linspace(0, 1, R) ** 1.25          # 위쪽 줄을 촘촘하게
hemc = HEM + E('HEMB', 0) * np.clip(-np.cos(th), 0, 1) ** E('HEMBP', 1.5) + E('HEMS', 0) * np.abs(np.sin(th)) ** 2   # 2026-12-06 수건: 엉덩이에 걸려 뒤쪽 밑단이 조금 올라감
Y = ytop[None, :] + (hemc[None, :] - ytop[None, :]) * s[:, None]
X = np.zeros((R, C, 3))
for c in range(C):
    r = np.interp(Y[:, c], ys, RR[:, c]); z0 = np.interp(Y[:, c], ys, cz)
    r = r + E('HEMEASE', 0.2) * np.clip((Y[:, c] - (hemc[c] + 1.0)) / -1.0, 0, 1) ** 1.5   # 밑단 가까이 살짝 여유
    X[:, c, 0] = np.sin(th[c]) * (r + OFF); X[:, c, 1] = Y[:, c]; X[:, c, 2] = z0 + np.cos(th[c]) * (r + OFF)
# 카울: 앞 가운데 윗부분을 조금 앞·아래로 늘어뜨림
fw = np.exp(-(phi / 0.45) ** 2)
dv = np.exp(-((Y - ytop[None, :]) / 0.45) ** 2)
X[:, :, 2] += COWL * fw[None, :] * dv
X[:, :, 1] -= COWL * 0.4 * fw[None, :] * dv
U = np.tile(np.arange(C) / C, (R, 1)); V = 0.02 + 0.86 * s[:, None] * np.ones((1, C))
if os.environ.get('DUMP'): np.save(os.environ['DUMP'], X)   # 자세 맞추기용: 천 격자(줄×칸×3)
pos, uv, F = grid_mesh(X, U, V)

# 3) 어깨끈: 앞 끈 자리 → 어깨 위 → 등 끈 자리. 몸에서 OFF+ 띄운 띠
trunk = ~B.isarm & ~B.ishead & (np.abs(B.P[:, 0]) < SXM)
tk = cKDTree(B.P[trunk]); TP = B.P[trunk]; TN = B.N[trunk]
sp, su, sf = [], [], []
HALTER = E('HALTER', 0) > 0
skm = (~B.isarm & (np.abs(B.P[:, 0]) < SXM) & (B.P[:, 1] < 6.6)) if HALTER else trunk   # 홀터 끈은 목 살에도 붙인다
sk = cKDTree(B.P[skm]); SP_ = B.P[skm]; SN = B.N[skm]
nstrap0 = len(pos)
for side in ((1, -1) if STRAPS else ()):
    cf = int(np.argmin(np.abs(phi - 0.62) + (np.sin(th) * side < 0) * 9))      # 앞쪽 끈 자리 열
    cb = int(np.argmin(np.abs(phi - 2.35) + (np.sin(th) * side < 0) * 9))      # 등쪽
    a = X[0, cf]; b = X[0, cb]
    sh = B.P[trunk & (np.abs(B.P[:, 0] - side * 0.95) < 0.18) & (np.abs(B.P[:, 2] - 0.15) < 0.5)]
    top = sh[np.argmax(sh[:, 1])]
    ctrl = np.array([a, 0.5 * (a + top) + [0, 0.1, 0.25], top + [0, 0.05, 0], 0.5 * (b + top) + [0, 0.1, -0.25], b])
    if HALTER:   # 2026-12-06 홀터넥: 앞 끈 자리 → 목 옆 → 목 뒤 가운데(좌우 끈이 목 뒤에서 만남)
        NY = E('NECKY', 6.1); nk = B.P[~B.isarm & (np.abs(B.P[:, 1] - NY) < 0.08)]
        nzc = float(np.median(nk[:, 2])); nrx = float(np.percentile(np.abs(nk[:, 0]), 95)); nzb = float(nk[:, 2].min()); nzf = float(nk[:, 2].max())
        ctrl = np.array([a, 0.6 * a + 0.4 * np.array([side * 0.5, NY - 0.3, nzf]), [side * 0.5, NY - 0.3, nzf - 0.02], [side * nrx * 0.85, NY, nzc + 0.25], [side * nrx, NY + 0.05, nzc - 0.1], [side * nrx * 0.6, NY + 0.05, nzb + 0.08], [0, NY + 0.05, nzb]])
    t = np.linspace(0, 1, 28 if not HALTER else 48); seg = np.linspace(0, 1, len(ctrl))
    path = np.stack([np.interp(t, seg, ctrl[:, j]) for j in range(3)], 1)
    for _ in range(6):    # 몸에 붙이기: 가장 가까운 살에서 OFF 만큼 밖
        d, i = sk.query(path); n = SN[i]; q = SP_[i]; sd = ((path - q) * n).sum(1)
        path = path + n * np.clip(OFF + 0.02 - sd, 0, None)[:, None]
        path[1:-1] = 0.5 * path[1:-1] + 0.25 * (path[2:] + path[:-2])
    tg = np.gradient(path, axis=0); d, i = sk.query(path); n = SN[i]
    wdir = np.cross(tg, n); wdir /= np.linalg.norm(wdir, axis=1)[:, None]
    W2 = E('STRAP', 0.045)
    if HALTER: path[-1, 0] = 0.0
    base = len(pos) + sum(len(p) for p in sp)
    pts = np.concatenate([path - wdir * W2, path + wdir * W2]); n0 = len(path)
    sp.append(pts); su.append(np.stack([np.r_[t, t] * 0.4 + (0.05 if side > 0 else 0.55), np.r_[np.full(n0, 0.92), np.full(n0, 0.98)]], 1))
    for j in range(n0 - 1): sf += [[base + j, base + n0 + j, base + j + 1], [base + j + 1, base + n0 + j, base + n0 + j + 1]]
if NAME_ == 'towel' and E('FLAP', 1) > 0:   # 2026-12-06 수건 끝자락: 가슴 앞(u TU)에서 앞 가운데 쪽으로 겹쳐 끼운 삼각 자락(살짝 떠 있는 겹)
    TU = E('TU', 0.56); ce = TU * C; wc = E('FLW', 0.11) * C; kr = int(np.searchsorted(V[:, 0], E('FLV', 0.30))); nm = 8
    ring = lambda r, f: (lambda i0, t: X[r, i0 % C] * (1 - t) + X[r, (i0 + 1) % C] * t)(int(np.floor(f)), f - np.floor(f))
    base = len(pos) + sum(len(p) for p in sp); pts, uvs = [], []
    for r in range(kr + 1):
        wl = wc * (1 - r / max(kr, 1)) ** 0.8 + 0.3
        for j in range(nm + 1):
            fe = ce + E('FLD', 0.05) * C * r / max(kr, 1)   # 겹친 가장자리: 아래로 갈수록 옆으로 비스듬히
            f = fe - wl * (1 - j / nm); q = ring(r, f); thf = np.pi + 2 * np.pi * f / C
            q = q + np.array([np.sin(thf), 0, np.cos(thf)]) * E('FLO', 0.06) * (1 - 0.6 * r / max(kr, 1)) * (0.4 + 0.6 * j / nm) + np.array([0, E('FLY', 0.05) * (r == 0), 0])
            pts.append(q); uvs.append([f / C, V[r, 0]])
    sp.append(np.array(pts)); su.append(np.array(uvs))
    for r in range(kr):
        for j in range(nm):
            a0 = base + r * (nm + 1) + j; sf += [[a0, a0 + nm + 1, a0 + 1], [a0 + 1, a0 + nm + 1, a0 + nm + 2]]
if sp: pos = np.concatenate([pos] + sp); uv = np.concatenate([uv] + su); F = np.concatenate([F, np.array(sf)])

# 4) 뼈 묶음: 가까운 몸통 살을 따른다. 사타구니 아래 치마는 골반에 더 묶어 두 다리 사이에서 찢어지지 않게
W = np.zeros((len(pos), B.NB))
d, i = tk.query(pos, k=8); w = 1 / (d + 1e-3) ** 2; w /= w.sum(1)[:, None]
W = np.einsum('nk,nkb->nb', w, B.D[np.nonzero(trunk)[0][i]])
# 사타구니 아래 치마: 다리 묶음을 x 위치에 따라 왼쪽→오른쪽으로 부드럽게 넘긴다(가운데서 갈라지지 않고 늘어나기만)
sy = np.clip((0.9 - pos[:, 1]) / 0.9, 0, 1)
sx = np.clip(0.5 + pos[:, 0] / E('SPREAD', 1.8), 0, 1); sx = sx * sx * (3 - 2 * sx)
for a, b in (('thigh_l', 'thigh_r'), ('calf_l', 'calf_r')):
    ia, ib = B.bn.index(a), B.bn.index(b); tot = W[:, ia] + W[:, ib]
    W[:, ia] = (1 - sy) * W[:, ia] + sy * tot * sx; W[:, ib] = (1 - sy) * W[:, ib] + sy * tot * (1 - sx)
# 밑단 쪽은 허벅지를 더 따라가게(살이 천 밖으로 나오지 않게)
hh = np.clip((0.3 - pos[:, 1]) / 2.0, 0, E('HEMFOLLOW', 0.8))[:, None]
TW = np.zeros_like(W); TW[:, B.bn.index('thigh_l')] = sx; TW[:, B.bn.index('thigh_r')] = 1 - sx
W = (1 - hh) * W + hh * TW
pel = B.bn.index('pelvis'); m = np.clip((0.6 - pos[:, 1]) / 2.4, 0, 0.5)
W = W * (1 - m[:, None]); W[:, pel] += m
if HALTER and len(pos) > nstrap0:   # 홀터 끈: 목 위쪽은 목 뼈를 따르게
    sl = np.arange(len(pos)) >= nstrap0; ws = near_weights(B, pos[sl], skm, k=6)
    bl = np.clip((pos[sl, 1] - 5.3) / 0.5, 0, 1)[:, None]; W[sl] = (1 - bl) * W[sl] + bl * ws
# 5) 가려진 몸 면
# 치마 안에 들어간 점(다리 안쪽처럼 옷 쪽을 보지 않는 살도): 높이마다 옷 반지름보다 안쪽이면 덮인 것
ph = np.arctan2(B.P[:, 0], B.P[:, 2] - np.interp(B.P[:, 1], ys, cz)); thn = (ph - np.pi) % (2 * np.pi) / (2 * np.pi) * C
rb = np.hypot(B.P[:, 0], B.P[:, 2] - np.interp(B.P[:, 1], ys, cz))
c0 = np.floor(thn).astype(int) % C; c1 = (c0 + 1) % C; fr = thn - np.floor(thn)
rg = np.array([(1 - f) * np.interp(y, ys, RR[:, a]) + f * np.interp(y, ys, RR[:, b]) for y, a, b, f in zip(B.P[:, 1], c0, c1, fr)])
yt = (1 - fr) * ytop[c0] + fr * ytop[c1]
yh = (1 - fr) * hemc[c0] + fr * hemc[c1]
inside = (B.P[:, 1] > yh + 0.1) & (B.P[:, 1] < yt - 0.2) & (rb < rg + OFF * 0.5)
if os.environ.get("DBG"):
    s_ = (B.P[:, 1] > -1.8) & (B.P[:, 1] < -1) & ~B.isarm; print("dbg n", s_.sum(), "inside", inside[s_].sum(), "rb-rg", np.round(np.percentile((rb - rg)[s_], [10, 50, 90]), 2))
hid = hide_faces(B, pos[:nstrap0], F[(F < nstrap0).all(1)], inside=inside, margin_ring=False) if HALTER else hide_faces(B, pos, F, inside=inside, margin_ring=False)   # 몸 면이 커서(줄인 모델) 한 줄 남기면 허벅지가 통째로 남는다
if E('TOPGAP', 0) > 0:   # 2026-12-06 수건(일자): 윗선에서 천이 살과 떨어진 곳은 위에서 들여다보이므로 살을 지우지 않는다
    keep = (B.P[:, 1] > yt - E('TOPVIS', 1.0)) & (rg + OFF - rb > E('TOPGAP', 0))
    hid = np.array([f for f in hid if not keep[B.F[f]].any()], int)
if E('HEMVIS', 0) > 0:   # 2026-12-06 수건: 밑단 바로 위 살은 지우지 않는다(짧은 밑단 가장자리에서 구멍이 보이지 않게)
    keep = B.P[:, 1] < yh + E('HEMVIS', 0)
    hid = np.array([f for f in hid if not keep[B.F[f]].any()], int)
print('dress verts', len(pos), 'tris', len(F), 'hidden body faces', len(hid))
NAME = NAME_   # 2026-12-06 수건 옷(towel)도 이 모양으로: NAME=towel이면 천이 두툼하고 광택 없이, 신발(slippers)을 뺌(맨발)
mat = {'double': True, 'rough': 0.42, 'sheen': 1} if NAME == 'slip' else ({'double': True, 'rough': 0.6, 'alpha': True} if NAME == 'bra' else {'double': True, 'rough': 0.95})
# 2026-12-06 레이스 없는 브래지어: BRATEX=bra_01.jpg(그림 이름, jpg면 투명 처리 끔) · ROUGH=거칠기 · SHEEN=1(새틴 광택)
TEXN = os.environ.get('BRATEX', NAME + ('_01.png' if NAME == 'bra' else '_01.jpg'))
if NAME == 'bra' and not TEXN.endswith('.png'): mat.pop('alpha')
if 'ROUGH' in os.environ: mat['rough'] = E('ROUGH', 0.6)
if E('SHEEN', 0) > 0: mat['sheen'] = 1
mesh = mesh_json(NAME, pos, uv, F, W, B.NB, TEXN, mat, nsmooth=int(E('NSM', 6)))
out = {'shape': NAME, 'meshes': [mesh], 'hide': runs(hid)}
if NAME == 'towel': out['noBase'] = ['slippers']   # 이 옷을 입으면 기본 몸의 슬리퍼를 그리지 않는다(맨발)
json.dump(out, open(DST, 'w'), separators=(',', ':'))
print('size', os.path.getsize(DST))
