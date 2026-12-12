# ⑦ 칵테일 드레스 (2026-12-05): 가는 어깨끈 + 몸에 붙는 윗판 + 허리선에서 퍼지는 A라인 치마, 무릎 위 길이.
# 슬립과 다른 점: 앞이 V로 파인 윗선, 허리 이음선, 허리부터 종처럼 퍼지는 치마(부드러운 큰 주름), 등이 조금 파임.
# python3 cocktail.py 기본몸.json 출력.json
# 그림 자리: 몸판 v = 0.02 + 0.86*(YMAX-y)/(YMAX-HEM) (높이로 정함: 허리 이음선이 한 줄), 어깨끈 v 0.92~0.98
import json, os, sys
import numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0, '/home/user/cityarcade21.github.io/tools/characters/makehuman/outfits/')
from garment import Body, hull_radius, smooth_rows, grid_mesh, hide_faces, runs, mesh_json, shoulder_section, sleeve, near_weights

SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, d: float(os.environ.get(k, d))
HEM = E('HEM', 0.02)          # 밑단: 후드티만큼 엉덩이 겨우 덮는 길이(2026-12-05 사용자)
OFF = E('OFF', 0.045)
YW = E('YW', 2.8)            # 허리 이음선 높이
FL = E('FL', 0.15)           # 엉덩이 아래 높이 1당 퍼지는 반지름(옆 기준)
FLF = E('FLF', 1.9)           # 앞뒤 퍼짐 비율(옆=1): 앞으로 나온 허벅지가 안 뚫리게
FOLD = E('FOLD', 0.08)        # 치마 큰 주름 깊이(밑단에서)
NF = int(E('NF', 9))          # 주름 개수(둘레)
NK = int(E('NK', 0)); NAME = os.environ.get('NAME', 'cocktail'); SLITAS = [float(x) for x in os.environ.get('SLITAS', os.environ.get('SLITA', '0.9')).split(',')]; TOPONLY = E('HEM', 0.02) > 3.3          # 덮는 단계: 0 끈 없음 일자, 2 넓은 끈 스퀘어넥, 3 보트넥, 4 라운드넥, 5 목까지(하이넥). 3~5는 짧은 캡 소매
YMAX = {0: 5.15, 2: 5.3}.get(NK, 6.9)   # 그림 v 위쪽 끝은 윗선보다 높게(아니면 윗부분이 한 줄로 늘어남)
C, R = 64, (52 if NK < 3 else 64)
M = json.load(open(SRC)); B = Body(M)
SLEEVE = E('SLEEVE', 0) > 0   # 2026-12-05 사용자: 3~5단계 팔(소매) 없이
SEC = shoulder_section(B, E('XSH', 1.65)) if (NK >= 3 and SLEEVE) else B.section

ys = np.arange(HEM - 0.2, {0: 5.0, 2: 5.6}.get(NK, 7.0), 0.1)
th = np.pi + 2 * np.pi * np.arange(C) / C        # u=0 등 가운데, u=0.5 앞 가운데
phi = np.abs((th - np.pi) % (2 * np.pi) - np.pi)  # 0 앞 가운데 ~ π 등 가운데
cz = np.array([np.median(B.section(y)[:, 1]) for y in ys])
cz = np.convolve(np.pad(cz, 3, mode='edge'), np.ones(7) / 7, 'valid')
# 치마는 고정 축(허리 아래 중심의 중간값)으로: 높이마다 흔들리는 중심 때문에 앞뒤 물결이 생기지 않게
if TOPONLY: czf = cz
else:
    zsk = float(np.median(cz[(ys < YW) & (ys > 0)]))
    czf = np.where(ys < YW, zsk, cz); czf = np.convolve(np.pad(czf, 3, mode='edge'), np.ones(7) / 7, 'valid')
RAW = np.array([hull_radius(SEC(y) if y > YW else B.section(y), np.array([0, z]), th) for y, z in zip(ys, czf)])
RR = np.maximum(smooth_rows(RAW.copy(), 3), RAW)
for _ in range(10):
    S = RR.copy(); S[1:-1] = 0.5 * RR[1:-1] + 0.25 * (RR[2:] + RR[:-2]); RR = np.maximum(S, RAW)
if NK >= 3:   # 어깨처럼 단면이 갑자기 좁아지는 곳을 둥글게(후드티와 같은 방식)
    kk = ys > 4.9
    for _ in range(40):
        S = RR.copy(); S[1:-1] = 0.5 * RR[1:-1] + 0.25 * (RR[2:] + RR[:-2]); RR = np.where(kk[:, None], np.maximum(S, RAW), RR)
    if NK == 5:   # 하이넥 깃: 목 둘레에 붙게(어깨 둥글리기로 넓어진 반지름을 목에서는 목 굵기로)
        nb = np.clip((ys - E('NB0', 6.05)) / E('NBW', 0.3), 0, 1)[:, None]; nb = nb * nb * (3 - 2 * nb)
        RR = (1 - nb) * RR + nb * (smooth_rows(RAW.copy(), 4) + E('NOFF', 0.03))

# A라인: 허리~엉덩이는 몸에 붙고(살짝 여유), 엉덩이 가장 넓은 곳 아래부터 곧게 퍼진다
side = np.sin(phi) ** 2
iw = 0
if TOPONLY: FOLD = 0
if not TOPONLY:
    iw =int(np.argmin(np.abs(ys - YW)))
    side = np.sin(phi) ** 2                           # 옆 1, 앞뒤 0
    lo = (ys > 0.0) & (ys < YW)
    hipi = int(np.argmax(RR[lo].mean(1))) + int(np.nonzero(lo)[0][0])
    if 'AFROM' in os.environ: hipi = int(np.argmin(np.abs(ys - E('AFROM', 0))))
    yhip = ys[hipi]
    for c in range(C):
        ease = E('EASE', 0.06) * np.clip((YW - ys) / max(YW - yhip, 0.3), 0, 1) ** 1.5   # 허리 0 → 엉덩이 EASE
        RR[:min(iw, hipi + 99), c] = RR[:min(iw, hipi + 99), c] + ease[:min(iw, hipi + 99)]
        rh = RR[hipi, c]
        k = FL * (FLF + (1 - FLF) * side[c])
        yy = ys[:hipi]; line = rh + k * (yhip - yy)
        RR[:hipi, c] = np.maximum(line, RR[:hipi, c] * (yy > E('KY', 0.0)))      # 사타구니 아래 다리(벌린 기본자세) 반지름은 무시
    for _ in range(6):   # 엉덩이 꺾임을 둥글게(살 안으로는 안 들어감)
        S_ = RR.copy(); S_[1:-1] = 0.5 * RR[1:-1] + 0.25 * (RR[2:] + RR[:-2]); RR = np.where((ys < YW)[:, None], np.maximum(S_, RAW * (ys > 0.0)[:, None]), RR)
    
    

# 윗선: 앞 V(가운데 가장 낮음) → 끈 자리 높게 → 옆 겨드랑이 아래 → 등 조금 파임
k_ = [0.0, 0.62, 1.05, 1.57, 2.35, np.pi]
STRAPS = E('STRAPS', 0) > 0 or NK == 2   # 2026-12-05 사용자: 끈 없이(2단계는 넓은 끈)
yv = [E('TOPC', 3.72), E('TOPS', 4.52), 4.36, 4.22, E('TOPS', 4.52) - 0.12, E('TOPB', 3.95)] if STRAPS else \
     [E('TOPC', 5.05), E('TOPS', 5.02), E('TOPA', 4.8), E('TOPSD', 4.5), E('TOPBK', 4.4), E('TOPB', 4.35)]   # 끈 없음 + 일자 가슴선(2026-12-05 사용자: 파이지 않게, 가슴을 더 덮게)
ytop = np.interp(phi, k_, yv)
if NK == 2:   # 넓은 끈 스퀘어넥: 앞은 일자로 높게, 옆은 겨드랑이 아래, 넓은 끈이 어깨를 넘어감
    ytop = np.interp(phi, k_, [E('SQF', 5.25), E('SQF', 5.25), 4.8, 4.5, 5.0, 4.95])
elif NK == 3:  # 보트넥: 쇄골을 덮는 얕고 넓은 목선
    ytop = 5.95 - 0.2 * np.exp(-(phi / 0.8) ** 2) - 0.15 * np.exp(-((np.pi - phi) / 0.8) ** 2) + 0.12 * np.sin(phi) ** 2
elif NK == 4:  # 라운드넥(목 밑)
    ytop = 6.2 - 0.3 * np.exp(-(phi / 0.9) ** 2)
elif NK == 7:  # 한쪽 어깨(시험용): 보는 쪽 오른쪽 어깨로 넘어가는 천
    a_s = (np.arange(C) / C - 0.5) * 2 * np.pi
    ytop = np.interp(a_s, [-np.pi, -1.9, -1.2, 0.45, 2.7, np.pi], [5.1, E('OS_LO', 4.75), E('OS_LO', 4.75), 6.15, 6.15, 5.1])
elif NK == 6:  # V넥(시험용)
    ytop = E('VTOP', 6.2) - E('VD', 1.0) * np.clip(1 - phi / E('VW', 0.55), 0, 1) ** E('VP', 1.0)
elif NK == 5:  # 하이넥: 목을 감싸며 올라감
    ytop = np.full(C, E('HIN', 6.5)) - 0.08 * np.exp(-(phi / 0.8) ** 2)   # 앞이 살짝 낮게(턱에 닿지 않게)
# 앞 V는 곧은 선이 되게(끈 자리까지 선형) — interp 그대로 두면 곧다
s = np.linspace(0, 1, R) ** 1.2
Y = ytop[None, :] + (HEM - ytop[None, :]) * s[:, None]
X = np.zeros((R, C, 3))
ph0 = np.random.default_rng(3).uniform(0, 2 * np.pi)
for c in range(C):
    r = np.interp(Y[:, c], ys, RR[:, c]); z0 = np.interp(Y[:, c], ys, czf)
    # 큰 주름: 허리 아래로 내려갈수록 깊게(앞 가운데는 얕게)
    dep = np.clip((YW - 0.3 - Y[:, c]) / (YW - 0.3 - HEM), 0, 1) ** 1.3
    r = r + FOLD * dep * (np.sin(NF * th[c] + ph0) * (0.55 + 0.45 * side[c]) + 0.4)
    X[:, c, 0] = np.sin(th[c]) * (r + OFF); X[:, c, 1] = Y[:, c]; X[:, c, 2] = z0 + np.cos(th[c]) * (r + OFF)
if 'SLITY' in os.environ:
  for sa_ in SLITAS:
    c0 = int(round((sa_ / (2 * np.pi) + 0.5) * C)) % C
    for r_ in range(R):
        d_ = E('SLITW', 0.22) * np.clip((E('SLITY', -1) - Y[r_, c0]) / (E('SLITY', -1) - HEM), 0, 1) ** 0.7
        for cc_, k_s in ((c0 - 1, -0.45), (c0, -1.0), (c0 + 1, 1.0), (c0 + 2, 0.45)):
            t_ = np.array([np.cos(th[cc_ % C]), 0, -np.sin(th[cc_ % C])]); X[r_, cc_ % C] += t_ * d_ * k_s
U = np.tile(np.arange(C) / C, (R, 1)); V = 0.02 + 0.86 * np.clip((YMAX - Y) / (YMAX - HEM), 0, 1)
pos, uv, F = grid_mesh(X, U, V)
COL = np.ones(len(pos)); COL[:C + 1] = 0.82
if 'SLITY' in os.environ:
    kill = []
    for sa_ in SLITAS:
        c0 = int(round((sa_ / (2 * np.pi) + 0.5) * C)) % C
        for r_ in range(R):
            if Y[r_, c0] < E('SLITY', -1) and r_ < R - 1: kill += [(r_ * C + c0) * 2, (r_ * C + c0) * 2 + 1]
    F = np.delete(F, kill, axis=0)
if NK >= 3 and not SLEEVE:   # 민소매 팔 구멍: 팔 살에 닿거나 묻히는 천을 도려내고 가장자리 선을 고르게
    ak = cKDTree(B.P[B.isarm]); cen = pos[F].mean(1); da, _ = ak.query(cen)
    cut = (da < E('AHD', 0.3)) & (cen[:, 1] > 4.0) & (cen[:, 1] < 6.1) & (np.abs(cen[:, 0]) > 0.7)
    F = F[~cut]
    for _ in range(3):   # 혼자 튀어나온 면 깎기
        e = np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), 1)
        ue, inv, cnt = np.unique(e, axis=0, return_inverse=True, return_counts=True)
        nb_ = (cnt[inv.ravel()] == 2).reshape(3, -1).sum(0); cc_ = pos[F].mean(1)
        F = F[~((nb_ <= 1) & (cc_[:, 1] > 4.0) & (cc_[:, 1] < 6.1) & (np.abs(cc_[:, 0]) > 0.7))]
    e = np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), 1)
    ue, cnt = np.unique(e, axis=0, return_counts=True); be = ue[cnt == 1]
    be = be[~np.isin(be, np.arange(C + 1)).any(1) & (pos[be].mean(1)[:, 1] > 3.9)]
    nbr = {}
    for a_, b_ in be: nbr.setdefault(a_, []).append(b_); nbr.setdefault(b_, []).append(a_)
    vs = np.array([v for v in nbr if len(nbr[v]) == 2])
    for _ in range(int(E('AHSM', 20))):
        pos[vs] = 0.5 * pos[vs] + 0.5 * np.array([pos[nbr[v]].mean(0) for v in vs])
    COL[vs] = 0.85
    print('armhole cut', int(cut.sum()), 'edge verts', len(vs))
print('waist v', round(0.02 + 0.86 * (YMAX - YW) / (YMAX - HEM), 4))

# 어깨끈: 앞 끈 자리 → 어깨 위 → 등 끈 자리
trunk = ~B.isarm & ~B.ishead
tk = cKDTree(B.P[trunk]); TP = B.P[trunk]; TN = B.N[trunk]
sp, su, sf = [], [], []
for sd_ in ((1, -1) if STRAPS else ()):
    cf = int(np.argmin(np.abs(phi - 0.62) + (np.sin(th) * sd_ < 0) * 9))
    cb = int(np.argmin(np.abs(phi - 2.35) + (np.sin(th) * sd_ < 0) * 9))
    a = X[0, cf]; b = X[0, cb]
    sh = B.P[trunk & (np.abs(B.P[:, 0] - sd_ * E('SX', 0.8 if NK == 2 else 0.85)) < 0.18) & (np.abs(B.P[:, 2] - 0.15) < 0.5)]
    top = sh[np.argmax(sh[:, 1])]
    ctrl = np.array([a, 0.5 * (a + top) + [0, 0.1, 0.25], top + [0, 0.05, 0], 0.5 * (b + top) + [0, 0.1, -0.25], b])
    t = np.linspace(0, 1, 28); seg = np.linspace(0, 1, len(ctrl))
    path = np.stack([np.interp(t, seg, ctrl[:, j]) for j in range(3)], 1)
    for _ in range(6):
        d, i = tk.query(path); n = TN[i]; q = TP[i]; sdist = ((path - q) * n).sum(1)
        path = path + n * np.clip(OFF + 0.02 - sdist, 0, None)[:, None]
        path[1:-1] = 0.5 * path[1:-1] + 0.25 * (path[2:] + path[:-2])
    tg = np.gradient(path, axis=0); d, i = tk.query(path); n = TN[i]
    wdir = np.cross(tg, n); wdir /= np.linalg.norm(wdir, axis=1)[:, None]
    W2 = E('STRAP', 0.2 if NK == 2 else 0.03)
    base = len(pos) + sum(len(p) for p in sp)
    pts = np.concatenate([path - wdir * W2, path + wdir * W2]); n0 = len(path)
    sp.append(pts); su.append(np.stack([np.r_[t, t] * 0.4 + (0.05 if sd_ > 0 else 0.55), np.r_[np.full(n0, 0.92), np.full(n0, 0.98)]], 1))
    for j in range(n0 - 1): sf += [[base + j, base + n0 + j, base + j + 1], [base + j + 1, base + n0 + j, base + n0 + j + 1]]
if sp: pos = np.concatenate([pos] + sp); uv = np.concatenate([uv] + su); F = np.concatenate([F, np.array(sf)])
COL = np.r_[COL, np.ones(sum(len(p) for p in sp))]
nbody = len(pos); arm_in = np.zeros(len(B.P), bool)
if NK >= 3 and SLEEVE:   # 짧은 캡 소매: 몸판과 팔이 만나는 곳을 덮는다(후드티 소매와 같은 방식, 길이 CAP)
    offs = lambda t: E('SLV', 0.05) + E('SHB', 0.12) * np.clip(1 - t / 0.35, 0, 1) + E('SLB', 0) * np.sin(np.clip(t / E('CAP', 0.32), 0, 1) * np.pi) ** E('SLBP', 1.0) + E('SLE', 0) * np.clip(t / E('CAP', 0.32), 0, 1)
    for sd in ('l', 'r'):
        Xs, ts, ins = sleeve(B, sd, E('CAP0', -0.1), E('CAP', 0.32), offs, CS=28, RS=int(E('SRS', 8))); arm_in |= ins
        RS_, CS_ = Xs.shape[:2]
        p, u, f = grid_mesh(Xs, np.tile(np.arange(CS_) / CS_, (RS_, 1)), np.tile(np.linspace(0.92, 0.98, RS_)[:, None], (1, CS_)))
        F = np.concatenate([F, f + len(pos)]); pos = np.concatenate([pos, p]); uv = np.concatenate([uv, u])
        cc = np.ones(len(p)); cc[-(CS_ + 1):] = 0.85; COL = np.r_[COL, cc]

# 뼈 묶음: 가까운 몸통 살. 치마는 골반을 많이 따르고(A라인이 뻣뻣하게 서 있게), 다리 사이에서 갈라지지 않게
W = np.zeros((len(pos), B.NB))
d, i = tk.query(pos, k=8); w = 1 / (d + 1e-3) ** 2; w /= w.sum(1)[:, None]
W = np.einsum('nk,nkb->nb', w, B.D[np.nonzero(trunk)[0][i]])
sy = np.clip((0.9 - pos[:, 1]) / 0.9, 0, 1)
sx = np.clip(0.5 + pos[:, 0] / 2.4, 0, 1); sx = sx * sx * (3 - 2 * sx)
for a, b in (('thigh_l', 'thigh_r'), ('calf_l', 'calf_r')):
    ia, ib = B.bn.index(a), B.bn.index(b); tot = W[:, ia] + W[:, ib]
    W[:, ia] = (1 - sy) * W[:, ia] + sy * tot * sx; W[:, ib] = (1 - sy) * W[:, ib] + sy * tot * (1 - sx)
hh = np.clip((E('HFY', 1.0) - pos[:, 1]) / E('HFD', 1.0), 0, E('HEMFOLLOW', 0.45))[:, None]
TW = np.zeros_like(W); TW[:, B.bn.index('thigh_l')] = sx; TW[:, B.bn.index('thigh_r')] = 1 - sx
W = (1 - hh) * W + hh * TW
pel = B.bn.index('pelvis'); m = np.clip((1.2 - pos[:, 1]) / 2.0, 0, E('PELM', 0.25))
W = W * (1 - m[:, None]); W[:, pel] += m
if NK >= 3 and SLEEVE:
    sl = np.arange(len(pos)) >= nbody
    W[sl] = near_weights(B, pos[sl], B.isarm | (B.bonew(('clavicle',)) > 0.3), k=6)
    shm = (np.abs(pos[:, 0]) > 1.0) & (pos[:, 1] > 4.5) & ~sl
    W[shm] = near_weights(B, pos[shm], np.ones(len(B.P), bool))

# 가려진 몸 면: 높이마다 옷 반지름 안쪽 점
zc = np.interp(B.P[:, 1], ys, czf)
ph = np.arctan2(B.P[:, 0], B.P[:, 2] - zc); thn = (ph - np.pi) % (2 * np.pi) / (2 * np.pi) * C
rb = np.hypot(B.P[:, 0], B.P[:, 2] - zc)
c0 = np.floor(thn).astype(int) % C; c1 = (c0 + 1) % C; fr = thn - np.floor(thn)
rg = np.array([(1 - f) * np.interp(y, ys, RR[:, a]) + f * np.interp(y, ys, RR[:, b]) for y, a, b, f in zip(B.P[:, 1], c0, c1, fr)])
yt = (1 - fr) * ytop[c0] + fr * ytop[c1]
inside = (B.P[:, 1] > HEM + 0.1) & (B.P[:, 1] < yt - 0.2) & (rb < rg + OFF * 0.5) & ~B.isarm
if NK >= 3 and not SLEEVE:   # 도려낸 팔 구멍 아래 살은 숨기지 않음(구멍으로 비어 보이지 않게)
    used = np.unique(F); dcl, _ = cKDTree(pos[used]).query(B.P); inside &= dcl < E('HIDED', 0.25)
if 'SLITY' in os.environ and E('SLITKEEP', 1) > 0: inside &= ~((B.P[:, 0] > 0.05) & (B.P[:, 1] < E('SLITY', -1) + 0.3))
hid = hide_faces(B, pos, F, inside=inside, margin_ring=False)
if NK >= 3 and SLEEVE:
    pit = (np.abs(B.P[:, 0]) > 0.95) & (np.abs(B.P[:, 0]) < 2.15) & (B.P[:, 1] > 4.4) & (B.P[:, 1] < 5.4)
    hid = np.array(sorted(set(np.asarray(hid).tolist()) | set(np.nonzero((pit | arm_in)[B.F].all(1))[0].tolist())))
print('dress verts', len(pos), 'tris', len(F), 'hidden body faces', len(hid))
mesh = mesh_json(NAME, pos, uv, F, W, B.NB, NAME + '_01.jpg', {'double': True, 'rough': E('ROUGH', 0.5),
                 'col': [round(float(x), 2) for x in COL]}, nsmooth=int(E('NSM', 6)))
json.dump({'shape': NAME, 'meshes': [mesh], 'hide': runs(hid)}, open(DST, 'w'), separators=(',', ':'))
json.dump({'YMAX': YMAX, 'HEM': HEM, 'YW': YW, 'ytop': [float(x) for x in ytop], 'C': C}, open(DST + '.meta', 'w'))
print('size', os.path.getsize(DST))
