# 홈웨어 잠옷 세트 (2026-12-04): 깃 달린 새틴 윗도리(앞단추, 긴 소매, 엉덩이 길이) + 발목까지 오는 긴 바지. 가장자리 흰 테두리 선(파이핑)은 그림으로.
# 2026-12-06: 사용자가 고른 "예전 판" 앞 열린 잠옷(e6672c4의 pajama.py, 옆으로 밀기 SPL 방식). 새 몸: YV=0.2 VW=0.95 VPOW=0.7 VFL=0.06 SPL=0.55 COLLAR=0 ANKLE=-0.4 POFF=0.05, 그림 BN=-1 tex_pajama.py
# python3 pajama.py 기본몸.json 출력.json
# 그림 자리: 윗도리 몸판 v 0.02~0.40(위→아래, u 0.5 = 앞 가운데) · 소매 v 0.42~0.55 · 깃 v 0.56~0.60 · 바지 v 0.62~0.98(위→아래)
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
T = torso_tube(B, ytop, TOPHEM, OFF, FLARE=0.0, C=64, R=34, top=NECK + 0.1, hem_ease=0.12, hang_from=4.0, hang=0.985,
               sec=shoulder_section(B, 1.6), top_smooth=(4.9, 40))
X = T['X']; R_, C_ = X.shape[:2]; th, phi = T['th'], T['phi']
SPL = E('SPL', 0); SPY = E('SPY', 3.6)   # 2026-12-06 열린 앞판이 아래로 갈수록 더 벌어지게: 밑단에서 SPL 라디안만큼 옆으로 밀고, SPY 높이부터 시작
wsp = lambda y: np.clip((SPY - y) / (SPY - TOPHEM), 0, 1) ** 1.3
if SPL > 0:
    sa = ((th - np.pi) % (2 * np.pi)) - np.pi; dth = 2 * np.pi / C_
    fade = np.clip(1 - np.abs(sa) / 1.5, 0, 1)            # 앞 가운데 쪽일수록 많이, 옆구리(1.5 라디안)에서 0
    X2 = X.copy()
    for r in range(R_):
        ring = np.vstack([X[r], X[r][:1]])
        for c in range(C_):
            fi = c + np.sign(sa[c]) * SPL * wsp(X[r, c, 1]) * fade[c] / dth   # 앞에서 멀어지는 쪽(열 번호가 앞 C/2에서 멀어짐)
            fi = fi % C_; i0 = int(np.floor(fi)); t = fi - i0
            X2[r, c] = ring[i0] * (1 - t) + ring[i0 + 1] * t
    X = X2
U = np.tile(np.arange(C_) / C_, (R_, 1)); V = 0.02 + 0.38 * T['s'][:, None] * np.ones((1, C_))
p0, u0, f0 = grid_mesh(X, U, V)
if VW > 0 and YV < TOPHEM + 0.3:   # 앞이 밑단까지 열린 잠옷: 위끝이 밑단 근처인 가운데 열은 짧은 띠로 남아 아래를 이어 버려서 뺀다
    dead = np.array([ytop(phi[c]) < TOPHEM + E('DEADM', 0.35) for c in range(C_)] + [False])
    col = f0 % (C_ + 1); col = np.where(col == C_, 0, col)
    f0 = f0[~dead[col].any(1)]
parts = [(p0, u0, f0, np.ones(len(p0)))]
# 깃(셔츠와 같은 방식, 조금 넓게 눕힌 파자마 깃)
cs = [c for c in list(range(C_ // 2 + 4, C_)) + list(range(0, C_ // 2 - 3)) if phi[c] > 0.3]
top = X[0, cs]; rad = np.stack([np.sin(th[cs]), np.zeros(len(cs)), np.cos(th[cs])], 1)
front = np.exp(-(phi[cs] / 0.8) ** 2)
r1 = top + rad * 0.03 + [0, 0.1, 0]
r2 = top + rad * (0.14 + 0.12 * front[:, None]) - np.array([0, 1, 0]) * (0.3 + 0.32 * front)[:, None]
n = len(cs); pc, uc, fc = grid_mesh(np.stack([top, r1, r2]), np.tile(np.linspace(0, 1, n), (3, 1)),
                                    np.tile(np.array([0.565, 0.575, 0.595])[:, None], (1, n)), closed_u=False)
if COLLAR: parts.append((pc, uc, fc, np.ones(len(pc))))
# 긴 소매(손목까지, 끝은 살짝 좁게)
off = lambda t: 0.12 + 0.05 * np.clip(t, 0, 1) - 0.08 * np.clip((t - 1.85) / 0.15, 0, 1)
if SLV < 1.5: off = lambda t: 0.13 + 0.06 * np.clip(t / max(SLV, 0.1), 0, 1)   # 반팔: 끝으로 갈수록 살짝 벌어짐
arm_in = np.zeros(len(B.P), bool)
for sd in ('l', 'r'):
    Xs, ts, ins = sleeve(B, sd, -0.04, SLV, off, CS=26, RS=26); arm_in |= ins
    RS, CS = Xs.shape[:2]
    p, u, f = grid_mesh(Xs, np.tile(np.arange(CS) / CS, (RS, 1)), np.tile(np.linspace(0.42, 0.55, RS)[:, None], (1, CS)))
    parts.append((p, u, f, np.ones(len(p))))
ntop = sum(len(x[0]) for x in parts)

# ---- 바지: 다리마다 허리부터 발목까지 통. 엉덩이 높이에서는 몸 반쪽 단면, 가운데서 두 통이 만나 솔기가 된다
CL, RL = 30, 52
ang = 2 * np.pi * np.arange(CL) / CL
leg_in = np.zeros(len(B.P), bool)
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
    Ul = np.tile(np.arange(CL) / CL, (RL, 1)); Vl = np.tile(np.linspace(0.62, 0.98, RL)[:, None], (1, CL))
    p, u, f = grid_mesh(Xl, Ul, Vl); parts.append((p, u, f, np.ones(len(p))))
    # 바지 속 다리 점
    sel = (B.P[:, 0] * side > -0.05) & (B.P[:, 1] < WAIST - 0.15) & (B.P[:, 1] > ANKLE + 0.15) & ~B.isarm
    yi = np.clip(np.interp(-B.P[:, 1], -ys, np.arange(RL)), 0, RL - 1).astype(int)
    d = B.P[:, [0, 2]] - cen[yi]; a = np.arctan2(d[:, 0], d[:, 1]) % (2 * np.pi); ai = np.round(a / (2 * np.pi) * CL).astype(int) % CL
    leg_in |= sel & (np.hypot(d[:, 0], d[:, 1]) < rr[yi, ai] + POFF * 0.5)

pos, uv, F, col, spans = combine(parts)
nt = spans[0][1]; sl = np.zeros(len(pos), bool); sl[spans[2 if COLLAR else 1][0]:ntop] = True; pants = np.zeros(len(pos), bool); pants[ntop:] = True
W = near_weights(B, pos, trunk)
W[sl] = near_weights(B, pos[sl], B.isarm | (B.bonew(('clavicle',)) > 0.3), k=6)
sh = (np.abs(pos[:, 0]) > 1.0) & (pos[:, 1] > 4.5) & ~sl & ~pants
W[sh] = near_weights(B, pos[sh], np.ones(len(B.P), bool))
for side, name in ((1, 'l'), (-1, 'r')):    # 바지 다리는 그 쪽 다리 살을 따른다
    m = pants & (pos[:, 0] * side > 0)
    W[m] = near_weights(B, pos[m], trunk & (B.P[:, 0] * side > -0.1))

pit = (np.abs(B.P[:, 0]) > 0.95) & (np.abs(B.P[:, 0]) < 2.15) & (B.P[:, 1] > 4.4) & (B.P[:, 1] < 5.4)
inside = T['inside'] & (np.abs(B.P[:, 0]) < 1.55)
hid = set(hide_faces(B, pos[:nt], F[:len(f0)], inside=inside, margin_ring=False).tolist())
hid |= set(np.nonzero((pit | arm_in | leg_in)[B.F].all(1))[0].tolist())
if VW > 0:   # 단추 푼 V 안쪽(V 끝 바로 아래까지)의 몸 면은 숨기지 않는다 — 구멍 너머 옷 안쪽이 비치지 않게
    # 몸 면이 커서 꼭짓점만 보면 V 사이로 보이는 면을 놓친다(구멍이 나 옷 안쪽이 하얗게 비침, 2026-12-06) → 면 위 여러 점으로 잰다
    bw = np.array([[a, b, 6 - a - b] for a in range(7) for b in range(7 - a)]) / 6.0
    Q = np.einsum('sk,fkd->fsd', bw, B.P[B.F])
    vy = np.vectorize(lambda x, y, z: ytop(max(0.0, abs(np.arctan2(x, z)) - SPL * wsp(y))))(Q[..., 0], Q[..., 1], Q[..., 2])   # 벌어진 만큼(SPL) 열린 자리도 넓게
    keep = ((Q[..., 2] > 0.3) & (Q[..., 1] > vy - E('VHM', 0.25))).any(1) & ~B.isarm[B.F].any(1)
    hid -= set(np.nonzero(keep)[0].tolist())
hid = sorted(hid)
print('pajama verts', len(pos), 'tris', len(F), 'hidden body faces', len(hid))
mesh = mesh_json('pajama', pos, uv, F, W, B.NB, 'pajama_01.jpg', {'double': True, 'rough': 0.45}, nsmooth=3)
json.dump({'shape': 'pajama', 'meshes': [mesh], 'hide': runs(hid)}, open(DST, 'w'), separators=(',', ':'))
print('size', os.path.getsize(DST))
