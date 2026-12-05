# ⑨ 니트 + 와이드 팬츠 (2026-12-05): 몸에 꼭 붙는 니트(크고 깊게 둥글게 파인 U넥, 긴 소매) +
# 허리 높은 통 넓은 바지(발목까지). 니트 끝은 바지 허리 속에 넣어 입는다.
# 처음 안은 크롭 니트(배꼽 위, 허리 맨살 2~3cm) → 깊은 V넥 → 사용자 요청으로 크고 깊은 둥근 목선(NK=crop|v|scoop, 기본 scoop)
# python3 knitwide.py 기본몸.json 출력.json
# 그림 자리: 니트 몸판 v 0.02~0.30(위→아래, u 0.5 = 앞 가운데) · 소매 v 0.32~0.48 · 바지 v 0.52~0.98(위→아래, u 0 = 다리 앞)
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from garment import (Body, hull_radius, smooth_rows, grid_mesh, hide_faces, runs, mesh_json, torso_tube, sleeve,
                     near_weights, combine, shoulder_section)

SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, d: float(os.environ.get(k, d))
NK = os.environ.get('NK', 'scoop'); CROP = NK == 'crop'
TOPHEM = E('TOPHEM', 3.32 if CROP else 2.9); OFF = E('OFF', 0.03); NECK = E('NECK', 6.2); FDROP = E('FDROP', 0.25); RIB = E('RIB', 0.22)
WAIST = E('WAIST', 3.07); ANKLE = E('ANKLE', -6.75); POFF = E('POFF', 0.05); WIDE = E('WIDE', 0.06)
M = json.load(open(SRC)); B = Body(M)
trunk = ~B.isarm & ~B.ishead

# ---- 크롭 니트: 둥근 목, 짧게. 2026-12-05 사용자: 몸에 완전히 붙게(OFF 0.08→0.03, 가슴 아래 늘어짐 없음, 소매도 팔에 붙게)
YV = E('YV', 4.0); VK = E('VK', 0.55)                       # V 가장 낮은 곳(가슴 가운데), V 기울기
SW_ = E('SW', 0.95)                                            # 둥근 목선 너비(앞 가운데에서 각도, 어깨 가까이)
if CROP: ytop = lambda p: NECK - FDROP * np.exp(-(p / 0.9) ** 2)
elif NK == 'v': ytop = lambda p: min(NECK, YV + np.sin(min(p, np.pi / 2)) * 1.0 / VK) if p < np.pi / 2 else NECK
else:   # 둥근 목선(기본: UPOW 6, SW 0.85 — 바닥 평평한 U. UPOW=0이면 원 바닥 RC 방식): 바닥은 반지름 RC의 원(가로 위치 x 기준), 원 끝에서 그 기울기로 곧게 목 높이까지 올라간다
    RC = E('RC', 0.8); X0 = 0.98 * RC; Y0 = YV + RC - np.sqrt(RC * RC - X0 * X0); SL = X0 / np.sqrt(RC * RC - X0 * X0)
    UP = E('UPOW', 3.5)
    def ytop(p):
        if p >= np.pi / 2: return NECK
        if UP > 0: return YV + (NECK - YV) * min(1.0, np.sin(p) / np.sin(SW_)) ** UP if p < SW_ else NECK   # 바닥 평평한 U(지수 UPOW)
        x = np.sin(p) * E('XR', 1.3)
        y = YV + RC - np.sqrt(max(RC * RC - x * x, 0)) if x < X0 else Y0 + SL * (x - X0)
        return min(NECK, y)
rib = lambda Y, p: -0.01 * np.clip((TOPHEM + RIB - Y) / RIB, 0, 1)
T = torso_tube(B, ytop, TOPHEM, OFF, FLARE=0.0, C=int(E('KC', 96)), R=30, top=NECK + 0.1, hem_ease=0.0, hang_from=(E('HANGY', 4.3) if E('HANGY', -1) > 0 else None), hang=0.97,
               sec=shoulder_section(B, 1.6), top_smooth=(4.9, 40), extra_r=rib)
X = T['X']; R_, C_ = X.shape[:2]
if not CROP and E('VWRAP', 0) > 0:   # (시험, 들쭉날쭉해져서 끔) V 가장자리 몇 줄은 살에 바짝(넓은 통 안쪽 면이 V로 들여다보여 어두운 조각이 생기지 않게)
    from scipy.spatial import cKDTree
    tk_ = cKDTree(B.P[trunk]); TP_, TN_ = B.P[trunk], B.N[trunk]
    for r_, w_ in enumerate((1.0, 0.85, 0.6, 0.35, 0.15)):
        for c_ in range(C_):
            if T['phi'][c_] > np.pi / 2 + 0.4: continue
            d_, i_ = tk_.query(X[r_, c_]); tgt = TP_[i_] + TN_[i_] * E('VOFF', 0.025)
            if d_ > 0.05: X[r_, c_] = (1 - w_) * X[r_, c_] + w_ * tgt
# 목 둘레: 높이 NB0 위로는 통 반지름을 목 굵기로 줄인다(넓은 통 안쪽 면이 목 옆으로 들여다보이지 않게, 칵테일 하이넥과 같은 방식)
NB0 = E('NB0', 5.6); NBW = E('NBW', 0.45); FY0 = E('FY0', 4.6); FPH = E('FPH', 1.25); SEC_ = shoulder_section(B, E('XSH', 1.6)) if E('NSH', 1) > 0 else B.section
for r_ in range(R_):
    yy_ = X[r_, :, 1]
    if yy_.max() <= min(NB0, FY0): continue
    for c_ in range(C_):
        y_ = X[r_, c_, 1]
        fw = np.clip((y_ - FY0) / 0.3, 0, 1) * np.clip((FPH - T['phi'][c_]) / 0.25, 0, 1) if not CROP else 0.0   # 앞판 위쪽(목선이 지나는 곳)도
        if y_ <= NB0 and fw <= 0: continue
        z_ = np.interp(y_, T['ys'], T['cz']); q_ = SEC_(y_)
        if len(q_) < 8: continue
        rt = hull_radius(q_, np.array([0, z_]), np.array([T['th'][c_]]))[0] + E('NOFF', 0.05)
        if fw > 0 and y_ > E('NCY', 5.2):   # 목과 어깨 사이 오목한 곳: 볼록 껍질 대신 그 방향 단면 점의 가장 먼 거리(오목한 곳을 따라감)
            qa = np.arctan2(q_[:, 0], q_[:, 1] - z_); dth = np.abs((qa - T['th'][c_] + np.pi) % (2 * np.pi) - np.pi)
            near_ = dth < E('NCA', 0.08)
            if near_.sum() >= 2: rt = min(rt, np.hypot(q_[near_, 0], q_[near_, 1] - z_).max() + E('NOFF', 0.05))
        a_ = np.clip((y_ - NB0) / NBW, 0, 1); a_ = max(a_ * a_ * (3 - 2 * a_), fw * fw * (3 - 2 * fw))
        a_ *= np.clip((E('NXL', 1.35) - abs(X[r_, c_, 0])) / 0.3, 0, 1)   # 어깨 바깥(소매와 만나는 곳)은 그대로 둬서 살이 안 보이게
        d_ = np.array([X[r_, c_, 0], X[r_, c_, 2] - z_]); r0 = np.hypot(*d_)
        if r0 > rt: k_ = ((1 - a_) * r0 + a_ * rt) / r0; X[r_, c_, 0] = d_[0] * k_; X[r_, c_, 2] = z_ + d_[1] * k_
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
        r = rr[i] + POFF + 0.06 * np.clip((0.6 - y) / 2.0, 0, 1) + (0 if CROP else E('TUCK', 0.05) * np.clip((y - TOPHEM + 0.3) / 0.3, 0, 1))   # 니트 끝을 덮게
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

pit = (np.abs(B.P[:, 0]) > 0.95) & (np.abs(B.P[:, 0]) < 2.2) & (B.P[:, 1] > 4.4) & (B.P[:, 1] < E('PITY', 6.0)) & ~B.ishead   # 몸에 붙는 니트라 어깨 위 살도 숨김(팔 내린 자세에서 뚫고 나옴)
inside = T['inside'] & (np.abs(B.P[:, 0]) < 1.55)
hid = set(hide_faces(B, pos[:nt], F[:len(f0)], inside=inside, margin_ring=False).tolist())
hid |= set(np.nonzero((pit | arm_in | leg_in)[B.F].all(1))[0].tolist())
hid = sorted(hid)
print('knitwide verts', len(pos), 'tris', len(F), 'hidden body faces', len(hid))
mesh = mesh_json('knitwide', pos, uv, F, W, B.NB, 'knitwide_01.jpg', {'double': True, 'rough': 0.9}, nsmooth=3)
json.dump({'shape': 'knitwide', 'meshes': [mesh], 'hide': runs(hid)}, open(DST, 'w'), separators=(',', ':'))
print('size', os.path.getsize(DST))
