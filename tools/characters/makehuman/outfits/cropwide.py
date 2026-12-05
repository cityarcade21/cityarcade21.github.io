# ⑨ 크롭 니트 + 와이드 팬츠 (2026-12-05): 배꼽 위까지 오는 짧은 니트(둥근 목, 긴 소매, 골지 단) +
# 허리 높은 통 넓은 바지(발목까지). 니트 밑단과 바지 허리 사이로 허리 맨살이 2~3cm 보인다.
# python3 cropwide.py 기본몸.json 출력.json
# 그림 자리: 니트 몸판 v 0.02~0.30(위→아래, u 0.5 = 앞 가운데) · 소매 v 0.32~0.48 · 바지 v 0.52~0.98(위→아래, u 0 = 다리 앞)
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from garment import (Body, hull_radius, smooth_rows, grid_mesh, hide_faces, runs, mesh_json, torso_tube, sleeve,
                     near_weights, combine, shoulder_section)

SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, d: float(os.environ.get(k, d))
TOPHEM = E('TOPHEM', 3.32); OFF = E('OFF', 0.03); NECK = E('NECK', 6.2); FDROP = E('FDROP', 0.25); RIB = E('RIB', 0.22)
WAIST = E('WAIST', 3.07); ANKLE = E('ANKLE', -6.75); POFF = E('POFF', 0.05); WIDE = E('WIDE', 0.06)
M = json.load(open(SRC)); B = Body(M)
trunk = ~B.isarm & ~B.ishead

# ---- 크롭 니트: 둥근 목, 짧게. 2026-12-05 사용자: 몸에 완전히 붙게(OFF 0.08→0.03, 가슴 아래 늘어짐 없음, 소매도 팔에 붙게)
ytop = lambda p: NECK - FDROP * np.exp(-(p / 0.9) ** 2)
rib = lambda Y, p: -0.01 * np.clip((TOPHEM + RIB - Y) / RIB, 0, 1)
T = torso_tube(B, ytop, TOPHEM, OFF, FLARE=0.0, C=64, R=30, top=NECK + 0.1, hem_ease=0.0, hang_from=(E('HANGY', 4.3) if E('HANGY', -1) > 0 else None), hang=0.97,
               sec=shoulder_section(B, 1.6), top_smooth=(4.9, 40), extra_r=rib)
X = T['X']; R_, C_ = X.shape[:2]
U = np.tile(np.arange(C_) / C_, (R_, 1)); V = 0.02 + 0.28 * T['s'][:, None] * np.ones((1, C_))
p0, u0, f0 = grid_mesh(X, U, V)
parts = [(p0, u0, f0, np.ones(len(p0)))]
# 긴 소매: 손목까지, 끝은 골지 단으로 좁아지고 그 위로 살짝 부풂
off = lambda t: E('SLV', 0.035) + 0.05 * np.clip(1 - t / 0.35, 0, 1) + 0.01 * np.clip(t, 0, 1.8) - 0.01 * np.clip((t - 1.8) / 0.06, 0, 1)   # 팔에 붙는 소매
arm_in = np.zeros(len(B.P), bool)
for sd in ('l', 'r'):
    Xs, ts, ins = sleeve(B, sd, -0.04, 1.97, off, CS=26, RS=28); arm_in |= ins
    RS, CS = Xs.shape[:2]
    p, u, f = grid_mesh(Xs, np.tile(np.arange(CS) / CS, (RS, 1)), np.tile(np.linspace(0.32, 0.48, RS)[:, None], (1, CS)))
    parts.append((p, u, f, np.ones(len(p))))
ntop = sum(len(x[0]) for x in parts)

# ---- 와이드 팬츠: 다리마다 허리부터 발목까지 통. 엉덩이 아래로는 좁아지지 않고 곧게(조금씩 넓게) 떨어진다
CL, RL = 30, 56
ang = 2 * np.pi * np.arange(CL) / CL
leg_in = np.zeros(len(B.P), bool)
for side in (1, -1):
    ys = np.linspace(WAIST, ANKLE, RL)
    cen = []; rr = []
    for y in ys:
        q = B.section(y); q = q[q[:, 0] * side > -0.02]
        ov = E('OVL', 0.14) * np.clip((y + 0.2) / 0.8, 0, 1)        # 엉덩이 위: 가운데를 조금 넘어가 두 통이 겹치게(앞뒤 가운데가 갈라지지 않게)
        if y > -0.2: q = np.vstack([q, [[-side * ov, q[:, 1].min()], [-side * ov, q[:, 1].max()]]])
        c = np.array([np.median(q[:, 0]) if y < 0.6 else side * 0.55, np.median(q[:, 1])])
        cen.append(c); rr.append(hull_radius(q, c, ang))
    cen = np.array(cen); rr = np.array(rr)
    for k in range(4): cen = np.vstack([cen[:1], 0.5 * cen[1:-1] + 0.25 * (cen[2:] + cen[:-2]), cen[-1:]])
    rr = np.maximum(smooth_rows(rr.copy(), 2), rr)
    for _ in range(6):
        S = rr.copy(); S[1:-1] = 0.5 * rr[1:-1] + 0.25 * (rr[2:] + rr[:-2]); rr = np.maximum(S, rr)
    hp = int(np.searchsorted(-ys, -0.3))                     # 사타구니 조금 아래부터 넓은 통
    base_r = rr[hp].mean()
    for i in range(hp + 1, RL):
        rr[i] = np.maximum(rr[i], np.maximum(rr[i - 1], base_r) + WIDE * (ys[i - 1] - ys[i]) * 0.2)
        rr[i] = 0.6 * rr[i] + 0.4 * rr[i].mean()              # 둥근 통으로
    Xl = np.zeros((RL, CL, 3))
    for i, y in enumerate(ys):
        r = rr[i] + POFF + 0.06 * np.clip((0.6 - y) / 2.0, 0, 1)
        Xl[i, :, 0] = cen[i, 0] + np.sin(ang) * r; Xl[i, :, 1] = y; Xl[i, :, 2] = cen[i, 1] + np.cos(ang) * r
    Ul = np.tile(np.arange(CL) / CL, (RL, 1)); Vl = np.tile(np.linspace(0.52, 0.98, RL)[:, None], (1, CL))
    p, u, f = grid_mesh(Xl, Ul, Vl); parts.append((p, u, f, np.ones(len(p))))
    sel = (B.P[:, 0] * side > -0.05) & (B.P[:, 1] < WAIST - 0.1) & (B.P[:, 1] > ANKLE + 0.15) & ~B.isarm
    yi = np.clip(np.interp(-B.P[:, 1], -ys, np.arange(RL)), 0, RL - 1).astype(int)
    d = B.P[:, [0, 2]] - cen[yi]; a = np.arctan2(d[:, 0], d[:, 1]) % (2 * np.pi); ai = np.round(a / (2 * np.pi) * CL).astype(int) % CL
    leg_in |= sel & (np.hypot(d[:, 0], d[:, 1]) < rr[yi, ai] + POFF * 0.5)
    print('leg', side, 'thigh r', round(float(base_r), 2), 'hem r', round(float(rr[-1].mean()), 2))

pos, uv, F, col, spans = combine(parts)
nt = spans[0][1]; sl = np.zeros(len(pos), bool); sl[spans[1][0]:ntop] = True; pants = np.zeros(len(pos), bool); pants[ntop:] = True
W = near_weights(B, pos, trunk)
W[sl] = near_weights(B, pos[sl], B.isarm | (B.bonew(('clavicle',)) > 0.3), k=6)
sh = (np.abs(pos[:, 0]) > 1.0) & (pos[:, 1] > 4.5) & ~sl & ~pants
W[sh] = near_weights(B, pos[sh], np.ones(len(B.P), bool))
for side in (1, -1):    # 바지 다리는 그 쪽 다리 살을 따른다
    m = pants & (pos[:, 0] * side > 0)
    W[m] = near_weights(B, pos[m], trunk & (B.P[:, 0] * side > -0.1))

pit = (np.abs(B.P[:, 0]) > 0.95) & (np.abs(B.P[:, 0]) < 2.15) & (B.P[:, 1] > 4.4) & (B.P[:, 1] < 5.4)
inside = T['inside'] & (np.abs(B.P[:, 0]) < 1.55)
hid = set(hide_faces(B, pos[:nt], F[:len(f0)], inside=inside, margin_ring=False).tolist())
hid |= set(np.nonzero((pit | arm_in | leg_in)[B.F].all(1))[0].tolist())
hid = sorted(hid)
print('cropwide verts', len(pos), 'tris', len(F), 'hidden body faces', len(hid))
mesh = mesh_json('cropwide', pos, uv, F, W, B.NB, 'cropwide_01.jpg', {'double': True, 'rough': 0.9}, nsmooth=3)
json.dump({'shape': 'cropwide', 'meshes': [mesh], 'hide': runs(hid)}, open(DST, 'w'), separators=(',', ':'))
print('size', os.path.getsize(DST))
