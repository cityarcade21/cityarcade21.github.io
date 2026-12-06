# 홈웨어 잠옷 세트 (2026-12-04): 깃 달린 새틴 윗도리(앞단추, 긴 소매, 엉덩이 길이) + 발목까지 오는 긴 바지. 가장자리 흰 테두리 선(파이핑)은 그림으로.
# python3 pajama.py 기본몸.json 출력.json
# 그림 자리: 윗도리 몸판 v 0.02~0.40(위→아래, u 0.5 = 앞 가운데) · 소매 v 0.42~0.55 · 깃 v 0.56~0.60 · 바지 v 0.62~0.98(위→아래)
# 앞이 열린 잠옷(2026-12-06): YV=0.2 VW=0.75 SPL=0.85 COLLAR=0 ANKLE=-0.4 POFF=0.05 → 윗도리를 "열린 띠"로 짠다. 조절값 GM(가슴 반폭)·GH(밑단 반폭, 기본 GM+SPL)·SPY·SPP·VY·PW(테두리 폭)·VHM·PSEAM
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from garment import (Body, hull_radius, smooth_rows, grid_mesh, hide_faces, runs, mesh_json, torso_tube, sleeve,
                     near_weights, combine, shoulder_section)

SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, d: float(os.environ.get(k, d))
TOPHEM = E('TOPHEM', 0.55); OFF = E('OFF', 0.13); NECK = E('NECK', 6.2); YV = E('YV', 4.6); VK = E('VK', 0.5)
WAIST = E('WAIST', 1.5); ANKLE = E('ANKLE', -6.55); POFF = E('POFF', 0.12)
SLV = E('SLV', 1.97)   # 소매 끝(팔 위치 t, 1.97 = 손목 긴 소매). 2026-12-06 반팔 시안: 0.5 안팎
M = json.load(open(SRC)); B = Body(M)
trunk = ~B.isarm & ~B.ishead

# ---- 윗도리
ytop = lambda p: min(NECK, YV + np.sin(min(p, np.pi / 2)) * 1.0 / VK) if p < np.pi / 2 else NECK
VW = E('VW', 0); VPOW = E('VPOW', 1.0); COLLAR = E('COLLAR', 1)
if VW > 0:   # 2026-12-06 단추 푼 시안: 앞 각도 VW에서 목 높이에 닿는 V(어깨 쪽이 벌어지지 않게), 깃 없이 테두리 선만
    VFL = E('VFL', 0.12)   # V 끝 평평한 폭(가운데 한 줄만 뾰족하면 가는 면이 하얗게 번쩍임)
    ytop = lambda p: min(NECK, YV + (NECK - YV) * np.clip((np.sin(min(p, np.pi / 2)) / np.sin(VW) - VFL) / (1 - VFL), 0, 1) ** VPOW)
OPEN = VW > 0 and YV < TOPHEM + 0.3   # 앞이 목에서 밑단까지 열린 잠옷(2026-12-06): 닫힌 통이 아니라 "열린 띠"로 짠다
TC = int(E('TC', 64)); TR = int(E('TR', 44 if OPEN else 34))
T = torso_tube(B, (lambda p: NECK) if OPEN else ytop, TOPHEM, OFF, FLARE=0.0, C=TC, R=TR, top=NECK + 0.1, hem_ease=0.12, hang_from=4.0, hang=0.985,
               sec=shoulder_section(B, 1.6), top_smooth=(4.9, 40))
X = T['X']; R_, C_ = X.shape[:2]; th, phi = T['th'], T['phi']
trims = []
if OPEN:
    # 앞 가장자리를 격자선 자체로: 높이마다 앞 가운데에서 가장자리까지의 가로 거리 gap(y)를 매끈한 함수로 정하고,
    # 행마다 열을 [가장자리 각도, 2π-가장자리 각도]에 고르게 다시 놓는다(반지름은 torso_tube의 RR 표에서 각도로 보간) → 톱니가 없다.
    SPL = E('SPL', 0); SPY = E('SPY', 3.6); SPP = E('SPP', 1.6)   # SPL: 밑단에서 더 벌어지는 정도, SPY: 벌어지기 시작하는 높이(가슴 아래), SPP: 곡선 휨
    GM = E('GM', 0.3); GH = E('GH', GM + SPL); VY = E('VY', 4.9)   # GM: 가슴 높이 반폭, GH: 밑단 반폭, VY: 목의 V가 GM으로 좁아지는 높이
    PW = E('PW', 0.07)                                             # 가장자리 흰 테두리 띠 폭
    ysT, RRT, czT = T['ys'], T['RR'], T['cz']
    def ring_r(y, a):   # 높이 y, 앞에서 잰 각도 a(배열)의 옷 반지름(torso_tube와 같은 식)
        fi = ((a - np.pi) % (2 * np.pi)) / (2 * np.pi) * C_; i0 = np.floor(fi).astype(int) % C_; t = fi - np.floor(fi)
        rr = np.array([np.interp(y, ysT, RRT[:, c]) for c in range(C_)])
        return rr[i0] * (1 - t) + rr[(i0 + 1) % C_] * t + 0.12 * np.clip((y - (TOPHEM + 1.0)) / -1.0, 0, 1) ** 1.5 + OFF
    aa = np.linspace(0, 1.45, 300)
    def edge_ang(y, g):   # 가로 거리 g가 되는 각도
        x = ring_r(y, aa) * np.sin(aa); k = np.nonzero(x >= g)[0]
        if not len(k): return aa[np.argmax(x)]
        k = k[0]; return aa[k] if k == 0 else aa[k - 1] + (aa[k] - aa[k - 1]) * (g - x[k - 1]) / (x[k] - x[k - 1])
    GN = float(ring_r(NECK, np.array([VW]))[0] * np.sin(VW))      # 목 높이 반폭(예전 V와 같은 목 둘레)
    sm = lambda t: t * t * (3 - 2 * t)
    def gap(y):         # 앞 가운데 ~ 가장자리 가로 거리: 목 GN → (VY)가슴 GM → (SPY부터) 밑단 GH
        y = np.asarray(y, float)
        up = GM + (GN - GM) * sm(np.clip((y - VY) / (NECK - VY), 0, 1))
        return up + (GH - GM) * np.clip((SPY - y) / (SPY - TOPHEM), 0, 1) ** SPP
    yr = NECK + (TOPHEM - NECK) * T['s']
    ae = np.array([edge_ang(y, float(gap(y))) for y in yr])
    for _ in range(2): ae[1:-1] = 0.5 * ae[1:-1] + 0.25 * (ae[2:] + ae[:-2])
    def row_pts(y, a):
        r = ring_r(y, a); return np.stack([np.sin(a) * r, np.full(len(a), y), np.interp(y, ysT, czT) + np.cos(a) * r], 1)
    H = C_ // 2; Xo = np.zeros((R_, 2 * H + 2, 3)); Uo = np.zeros((R_, 2 * H + 2)); Xe = np.zeros((R_, 2, 3))
    for r, y in enumerate(yr):
        a1 = ae[r] + PW / float(ring_r(y, np.array([ae[r]]))[0])           # 테두리 띠 안쪽 선
        a = np.linspace(a1, np.pi, H + 1); a = np.concatenate([a, 2 * np.pi - a[::-1]])   # K 왼쪽 가장자리 → 등 가운데(이음매 2점) → 오른쪽 가장자리
        Xo[r] = row_pts(y, a); Uo[r] = np.concatenate([(a[:H + 1] + np.pi) / (2 * np.pi), (a[H + 1:] - np.pi) / (2 * np.pi)])
        Xe[r] = row_pts(y, np.array([ae[r], 2 * np.pi - ae[r]]))
    Vo = 0.02 + 0.38 * T['s'][:, None] * np.ones((1, 2 * H + 2))
    p0, u0, f0 = grid_mesh(Xo, Uo, Vo, closed_u=False)
    col = f0 % (2 * H + 2); f0 = f0[~((col == H).any(1) & (col == H + 1).any(1))]     # 등 이음매의 겹친 두 열 사이 빈 면 빼기
    X = Xo
    # 가장자리 테두리 띠(목~밑단): 그림의 깃 가장자리 흰 띠(v 0.596)를 쓴다
    for k, cin in ((0, 0), (1, 2 * H + 1)):
        Xt = np.stack([Xe[:, k], Xo[:, cin]], 1) if k == 0 else np.stack([Xo[:, cin], Xe[:, k]], 1)
        pt, ut, ft = grid_mesh(Xt, np.tile(np.array([0.3, 0.32]), (R_, 1)) + T['s'][:, None] * 0.3, np.full((R_, 2), 0.596), closed_u=False)
        trims.append((pt, ut, ft, np.ones(len(pt))))
else:
    U = np.tile(np.arange(C_) / C_, (R_, 1)); V = 0.02 + 0.38 * T['s'][:, None] * np.ones((1, C_))
    p0, u0, f0 = grid_mesh(X, U, V)
parts = [(p0, u0, f0, np.ones(len(p0)))] + trims
# 깃(셔츠와 같은 방식, 조금 넓게 눕힌 파자마 깃)
cs = [c for c in list(range(C_ // 2 + 4, C_)) + list(range(0, C_ // 2 - 3)) if phi[c] > 0.3]
top = X[0, cs]; rad = np.stack([np.sin(th[cs]), np.zeros(len(cs)), np.cos(th[cs])], 1)
front = np.exp(-(phi[cs] / 0.8) ** 2)
r1 = top + rad * 0.03 + [0, 0.1, 0]
r2 = top + rad * (0.14 + 0.12 * front[:, None]) - np.array([0, 1, 0]) * (0.3 + 0.32 * front)[:, None]
n = len(cs); pc, uc, fc = grid_mesh(np.stack([top, r1, r2]), np.tile(np.linspace(0, 1, n), (3, 1)),
                                    np.tile(np.array([0.565, 0.575, 0.595])[:, None], (1, n)), closed_u=False)
if COLLAR and not OPEN: parts.append((pc, uc, fc, np.ones(len(pc))))
# 긴 소매(손목까지, 끝은 살짝 좁게)
off = lambda t: 0.12 + 0.05 * np.clip(t, 0, 1) - 0.08 * np.clip((t - 1.85) / 0.15, 0, 1)
if SLV < 1.5: off = lambda t: 0.13 + 0.06 * np.clip(t / max(SLV, 0.1), 0, 1)   # 반팔: 끝으로 갈수록 살짝 벌어짐
arm_in = np.zeros(len(B.P), bool); nsl0 = sum(len(x[0]) for x in parts)
for sd in ('l', 'r'):
    Xs, ts, ins = sleeve(B, sd, -0.04, SLV, off, CS=26, RS=26); arm_in |= ins
    RS, CS = Xs.shape[:2]
    p, u, f = grid_mesh(Xs, np.tile(np.arange(CS) / CS, (RS, 1)), np.tile(np.linspace(0.42, 0.55, RS)[:, None], (1, CS)))
    parts.append((p, u, f, np.ones(len(p))))
ntop = sum(len(x[0]) for x in parts)

# ---- 바지: 다리마다 허리부터 발목까지 통. 엉덩이 높이에서는 몸 반쪽 단면, 가운데서 두 통이 만나 솔기가 된다
CL, RL = 30, 52
PSEAM = E('PSEAM', 1 if OPEN else 0)   # 2026-12-06 바지 앞·뒤 가운데를 매끈하게(열린 윗도리 사이로 허리 가운데가 보일 때). 기본 잠옷은 예전 그대로
ang = 2 * np.pi * np.arange(CL) / CL
leg_in = np.zeros(len(B.P), bool); zfb = {}
for side in (1, -1):
    ys = np.linspace(WAIST, ANKLE, RL)
    cen = []; rr = []
    for y in ys:
        q = B.section(y); q = q[q[:, 0] * side > -0.02]
        if y > 0.6: q = np.vstack([q, [[0.0, q[:, 1].min()], [0.0, q[:, 1].max()]]])    # 엉덩이 위: 가운데까지 덮기
        c = np.array([np.median(q[:, 0]) if y < 0.6 else side * 0.55, np.median(q[:, 1])])
        cen.append(c); rr.append(hull_radius(q, c, ang))
    cen = np.array(cen); rr = np.array(rr)
    for k in range(2): cen = np.vstack([cen[:1], 0.5 * cen[1:-1] + 0.25 * (cen[2:] + cen[:-2]), cen[-1:]])
    rr = np.maximum(smooth_rows(rr.copy(), 2), rr)
    for _ in range(6):
        S = rr.copy(); S[1:-1] = 0.5 * rr[1:-1] + 0.25 * (rr[2:] + rr[:-2]); rr = np.maximum(S, rr)
    # 무릎 아래는 곧게 떨어지는 통(종아리 굴곡을 따라가지 않음)
    kn = np.searchsorted(-ys, 3.0)
    for i in range(kn + 1, RL): rr[i] = np.maximum(rr[i], rr[i - 1] * 0.985)
    Xl = np.zeros((RL, CL, 3))
    for i, y in enumerate(ys):
        r = rr[i] + POFF * np.clip((TOPHEM + 0.1 - y) / 0.7, 0.35, 1)   # 윗도리 속(밑단 위)은 몸에 붙여 윗도리를 뚫지 않게
        Xl[i, :, 0] = cen[i, 0] + np.sin(ang) * r; Xl[i, :, 1] = y; Xl[i, :, 2] = cen[i, 1] + np.cos(ang) * r
    if PSEAM:   # 엉덩이 위(두 통이 가운데서 만나는 곳): 가운데 선을 넘지 않게 x=0에 붙이고, 앞·뒤 모서리 점을 가운데 선 위에 정확히 놓는다
        cang = lambda z, c: np.arctan2(-c[0], z - c[1]) % (2 * np.pi)
        for i, y in enumerate(ys):
            if y <= 0.6: continue
            xs = Xl[i, :, 0] * side; near = xs < 0.3
            zf, zb = zfb.setdefault(i, (Xl[i, near, 2].max(), Xl[i, near, 2].min()))   # 두 통이 같은 값을 써야 가운데 점이 정확히 겹친다(몸이 좌우 똑같지 않음)
            wall = xs <= 0
            for zc in (zf, zb): wall[np.argmin(np.abs((ang - cang(zc, cen[i]) + np.pi) % (2 * np.pi) - np.pi))] = True
            Xl[i, wall, 0] = 0; Xl[i, wall, 2] = np.clip(Xl[i, wall, 2], zb, zf)
            for zc in (zf, zb): Xl[i, np.argmin(np.abs((ang - cang(zc, cen[i]) + np.pi) % (2 * np.pi) - np.pi)), 2] = zc
    Ul = np.tile(np.arange(CL) / CL, (RL, 1)); Vl = np.tile(np.linspace(0.62, 0.98, RL)[:, None], (1, CL))
    p, u, f = grid_mesh(Xl, Ul, Vl)
    if PSEAM: f = f[~((np.abs(p[f][:, :, 0]) < 1e-9).all(1) & (p[f][:, :, 1] > 0.6).all(1))]   # 가운데 안쪽 벽 면은 뺀다(빛 방향이 섞여 가운데가 어둡게 꺾임)
    parts.append((p, u, f, np.ones(len(p))))
    # 바지 속 다리 점
    sel = (B.P[:, 0] * side > -0.05) & (B.P[:, 1] < WAIST - 0.15) & (B.P[:, 1] > ANKLE + 0.15) & ~B.isarm
    yi = np.clip(np.interp(-B.P[:, 1], -ys, np.arange(RL)), 0, RL - 1).astype(int)
    d = B.P[:, [0, 2]] - cen[yi]; a = np.arctan2(d[:, 0], d[:, 1]) % (2 * np.pi); ai = np.round(a / (2 * np.pi) * CL).astype(int) % CL
    leg_in |= sel & (np.hypot(d[:, 0], d[:, 1]) < rr[yi, ai] + POFF * 0.5)

pos, uv, F, col, spans = combine(parts)
nt = spans[0][1]; sl = np.zeros(len(pos), bool); sl[nsl0:ntop] = True; pants = np.zeros(len(pos), bool); pants[ntop:] = True
W = near_weights(B, pos, trunk)
W[sl] = near_weights(B, pos[sl], B.isarm | (B.bonew(('clavicle',)) > 0.3), k=6)
sh = (np.abs(pos[:, 0]) > 1.0) & (pos[:, 1] > 4.5) & ~sl & ~pants
W[sh] = near_weights(B, pos[sh], np.ones(len(B.P), bool))
for side, name in ((1, 'l'), (-1, 'r')):    # 바지 다리는 그 쪽 다리 살을 따른다
    m = pants & (pos[:, 0] * side > 0)
    W[m] = near_weights(B, pos[m], trunk & (B.P[:, 0] * side > -0.1))
if PSEAM:   # 가운데 선 위에 겹친 두 통의 점은 같은 묶음값(움직일 때 가운데가 벌어지지 않게)
    m = pants & (np.abs(pos[:, 0]) < 1e-6); W[m] = near_weights(B, pos[m], trunk)

pit = (np.abs(B.P[:, 0]) > 0.95) & (np.abs(B.P[:, 0]) < 2.15) & (B.P[:, 1] > 4.4) & (B.P[:, 1] < 5.4)
inside = T['inside'] & (np.abs(B.P[:, 0]) < 1.55)
if OPEN:   # 열린 사이(가장자리 함수 gap와 같은 기준)로 보이는 몸: 앞쪽이고 가로 거리가 gap(y)+VHM 안
    VHM = E('VHM', 0.22)
    in_gap = lambda Q: (Q[..., 2] > np.interp(Q[..., 1], ysT, czT)) & (np.abs(Q[..., 0]) < gap(Q[..., 1]) + VHM) & (Q[..., 1] > TOPHEM - 0.3)
    inside &= ~in_gap(B.P)
hid = set(hide_faces(B, pos[:nt], F[:len(f0)], inside=inside, margin_ring=False).tolist())
if OPEN:
    # 숨긴 몸 면이 열린 사이로 보이면 구멍이 나 옷 등판 안쪽이 하얗게 비친다. 몸 면이 커서 꼭짓점만 보면 놓치므로 면 위 여러 점으로 재서 남긴다.
    # 윗도리가 가린 면에만 적용(바지 속 면까지 되살리면 살이 바지를 뚫는다)
    bw = np.array([[a, b, 6 - a - b] for a in range(7) for b in range(7 - a)]) / 6.0
    keep = in_gap(np.einsum('sk,fkd->fsd', bw, B.P[B.F])).any(1) & ~B.isarm[B.F].any(1)
    hid -= set(np.nonzero(keep)[0].tolist())
hid |= set(np.nonzero((pit | arm_in | leg_in)[B.F].all(1))[0].tolist())
if VW > 0 and not OPEN:   # 단추 푼 V 안쪽(V 끝 바로 아래까지)의 몸 면은 숨기지 않는다 — 구멍 너머 옷 안쪽이 비치지 않게
    # 몸 면이 커서 꼭짓점만 보면 V 사이로 보이는 면을 놓친다(구멍이 나 옷 안쪽이 하얗게 비침, 2026-12-06) → 면 위 여러 점으로 잰다
    bw = np.array([[a, b, 6 - a - b] for a in range(7) for b in range(7 - a)]) / 6.0
    Q = np.einsum('sk,fkd->fsd', bw, B.P[B.F])
    vy = np.vectorize(lambda x, y, z: ytop(abs(np.arctan2(x, z))))(Q[..., 0], Q[..., 1], Q[..., 2])
    keep = ((Q[..., 2] > 0.3) & (Q[..., 1] > vy - E('VHM', 0.25))).any(1) & ~B.isarm[B.F].any(1)
    hid -= set(np.nonzero(keep)[0].tolist())
hid = sorted(hid)
print('pajama verts', len(pos), 'tris', len(F), 'hidden body faces', len(hid))
mesh = mesh_json('pajama', pos, uv, F, W, B.NB, 'pajama_01.jpg', {'double': True, 'rough': 0.45}, nsmooth=3)
json.dump({'shape': 'pajama', 'meshes': [mesh], 'hide': runs(hid)}, open(DST, 'w'), separators=(',', ':'))
print('size', os.path.getsize(DST))
