# ⑨ 니트 + 와이드 팬츠 (2026-12-05): 몸에 꼭 붙는 니트(크고 깊게 둥글게 파인 U넥, 긴 소매) +
# 허리 높은 통 넓은 바지(발목까지). 니트 끝은 바지 허리 속에 넣어 입는다.
# 처음 안은 크롭 니트(배꼽 위, 허리 맨살 2~3cm) → 깊은 V넥 → 사용자 요청으로 크고 깊은 둥근 목선(NK=crop|v|scoop, 기본 scoop)
# python3 knitwide.py 기본몸.json 출력.json
# 그림 자리: 니트 몸판 v 0.02~0.30(위→아래, u 0.5 = 앞 가운데) · 소매 v 0.32~0.48 · 바지 v 0.52~0.98(위→아래, u 0 = 다리 앞)
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from garment import (Body, hull_radius, smooth_rows, grid_mesh, hide_faces, runs, mesh_json, torso_tube, sleeve,
                     near_weights, combine, shoulder_section, vnormals)

SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, d: float(os.environ.get(k, d))
NK = os.environ.get('NK', 'scoop'); CROP = NK == 'crop'
TOPHEM = E('TOPHEM', 3.32 if CROP else 2.9); OFF = E('OFF', 0.03); NECK = E('NECK', 6.2); FDROP = E('FDROP', 0.25); RIB = E('RIB', 0.22)
WAIST = E('WAIST', 3.07); ANKLE = E('ANKLE', -6.75); POFF = E('POFF', 0.05); WIDE = E('WIDE', 0.06)
M = json.load(open(SRC)); B = Body(M)
trunk = ~B.isarm & ~B.ishead

# ---- 크롭 니트: 둥근 목, 짧게. 2026-12-05 사용자: 몸에 완전히 붙게(OFF 0.08→0.03, 가슴 아래 늘어짐 없음, 소매도 팔에 붙게)
YV = E('YV', 4.5); VK = E('VK', 0.55)                       # V 가장 낮은 곳(가슴 가운데), V 기울기
SW_ = E('SW', 0.78)                                            # 둥근 목선 너비(앞 가운데에서 각도, 어깨 가까이)
if CROP and E('CREW', 0) > 0:   # 둥근 크루넥(2026-12-06 사용자 "라운드넥 정리"): 앞 가운데 FDROP만큼 둥글게 파이고 너비 CW(각도)에서 목 높이와 부드럽게 만남
    CW = E('CW', 1.05); CP = E('CPOW', 0.55)
    ytop = lambda p: NECK - FDROP * (0.5 + 0.5 * np.cos(np.pi * min(p, CW) / CW)) ** CP   # 코사인 곡선: 바닥 둥글고 양 끝이 목 높이에 꺾임 없이 닿음
elif CROP: ytop = lambda p: NECK - FDROP * np.exp(-(p / 0.9) ** 2)
elif NK == 'v': ytop = lambda p: min(NECK, YV + np.sin(min(p, np.pi / 2)) * 1.0 / VK) if p < np.pi / 2 else NECK
else:   # 둥근 목선(기본: UPOW 6, SW 0.85 — 바닥 평평한 U. UPOW=0이면 원 바닥 RC 방식): 바닥은 반지름 RC의 원(가로 위치 x 기준), 원 끝에서 그 기울기로 곧게 목 높이까지 올라간다
    RC = E('RC', 0.8); X0 = 0.98 * RC; Y0 = YV + RC - np.sqrt(RC * RC - X0 * X0); SL = X0 / np.sqrt(RC * RC - X0 * X0)
    UP = E('UPOW', 6)
    def ytop(p):
        if UP <= 0 and p >= np.pi / 2: return NECK
        if UP > 0:   # 바닥 평평한 U(지수 UPOW). 목 높이와 만나는 곳은 부드러운 최소값으로 꺾이지 않게(SK)
            yr = YV + (NECK - YV) * (np.sin(min(p, np.pi / 2)) / np.sin(SW_)) ** UP; k_ = E('SK', 0.18)
            yr -= E('ZD', 0.25) * max(0.0, 1 - np.sin(min(p, np.pi / 2)) / E('ZW', 0.14))   # 지퍼를 조금 내려 연 곧은 V(2026-12-05 사용자)
            yr -= E('DIP', 0) * np.exp(-(np.sin(min(p, np.pi / 2)) / E('DIPW', 0.08)) ** 2)   # 가운데만 좁게 더 파서 가슴골이 보이게(가슴 꼭지 쪽 목선 높이는 거의 그대로)
            return -k_ * np.log(np.exp(-yr / k_) + np.exp(-NECK / k_))
        x = np.sin(p) * E('XR', 1.3)
        y = YV + RC - np.sqrt(max(RC * RC - x * x, 0)) if x < X0 else Y0 + SL * (x - X0)
        return min(NECK, y)
rib = lambda Y, p: -0.01 * np.clip((TOPHEM + RIB - Y) / RIB, 0, 1)
T = torso_tube(B, ytop, TOPHEM, OFF, FLARE=0.0, C=int(E('KC', 192)), R=30, top=NECK + 0.1, hem_ease=0.0, hang_from=(E('HANGY', 4.3) if E('HANGY', -1) > 0 else None), hang=0.97,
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
# 가슴 윤곽(2026-12-05 사용자): 앞판 가슴 높이는 볼록 껍질(가슴 사이를 다리처럼 건넘) 대신 그 방향 단면 점의 가장 먼 거리를 따라
# 두 가슴 사이로 천이 파고들고 가슴 아래도 들어가게
def sec_segments(y):
    """높이 y에서 몸통(팔·머리 뺌) 삼각형이 잘린 선분들 (n,2,2) [x,z]"""
    Fm = B.F[~(B.isarm | B.ishead)[B.F].any(1)]
    Y = B.P[Fm, 1]; Fm = Fm[(Y.min(1) < y) & (Y.max(1) > y)]
    segs = []
    for f in Fm:
        pts = []
        for a, b in ((0, 1), (1, 2), (2, 0)):
            pa, pb = B.P[f[a]], B.P[f[b]]
            if (pa[1] - y) * (pb[1] - y) < 0:
                t = (y - pa[1]) / (pb[1] - pa[1]); q = pa + (pb - pa) * t; pts.append([q[0], q[2]])
        if len(pts) == 2: segs.append(pts)
    return np.array(segs)

def ray_far(segs, c, d):
    """점 c에서 방향 d로 쏜 선이 선분들과 만나는 가장 먼 거리(없으면 0)"""
    A = segs[:, 0]; Bv = segs[:, 1] - segs[:, 0]
    den = d[0] * Bv[:, 1] - d[1] * Bv[:, 0]; ok = np.abs(den) > 1e-12
    w = A - c; t = (w[:, 0] * Bv[:, 1] - w[:, 1] * Bv[:, 0]) / np.where(ok, den, 1); u = (w[:, 0] * d[1] - w[:, 1] * d[0]) / np.where(ok, den, 1)
    hit = ok & (t > 0) & (u >= 0) & (u <= 1)
    return t[hit].max() if hit.any() else 0.0

# 가슴 윤곽(2026-12-05 사용자): 앞판 가슴 높이는 볼록 껍질(가슴 사이를 다리처럼 건넘) 대신 몸 겉면을 따라
# 두 가슴 사이로 천이 파고들고 가슴 아래도 들어가게. 몸 겉면은 그 높이 단면 선분과 정확히 만나는 곳
# 가슴 모으기(2026-12-05 사용자: "가슴을 안쪽으로 모아 윤곽이 보이게"): 옷 파일로는 몸을 못 바꾸므로
# 가슴 둘레 살을 복사해 안쪽·위로 모은 "살 조각"(skin: true, body.jpg)을 옷에 넣고 원래 살은 숨긴다. 가장자리는 안 움직여 이음매 없음
P_ORIG = B.P.copy(); PUSH = (not CROP) and E('PUSH', 1) > 0
fpush = np.zeros(len(B.P))
if PUSH:
    ap = B.P[(np.abs(B.P[:, 0]) < 1.6) & (B.P[:, 1] > 3.3) & (B.P[:, 1] < 5.0) & ~B.isarm]
    ap = ap[np.argmax(ap[:, 2])]; BX, BYc = abs(ap[0]), ap[1]
    RB = E('RB', 1.05); PX, PY, PZ = E('PX', 0.75), E('PY', 0.15), E('PZ', 0.2)
    Pd = B.P.copy(); okv = ~B.isarm & ~B.ishead & (B.P[:, 2] > 0.3)
    FIELD = E('FIELD', 1) > 0; NCLEFT = None
    if FIELD:
        # 2026-12-05 어려운 일 3: 가슴 모으기를 "목표 모양에 몸 점을 얹기"로 다시 짬(FIELD=1). 예전 방식(원판 옮기기 + 집게 + 덧붙이기)은 몸 면이 구겨지고 꼭지가 원래의 두 배쯤 앞으로 나와 뾰족했다
        #  ① 가슴 없는 가슴판 base(x,y): 원래 가슴 자리(타원) 밖의 몸 점으로 얇은 판 보간
        #  ② 목표 봉우리 h(|x|,y): 가운데 쪽은 완만해서(FRXI) 두 봉우리가 가운데 선에서 높이 FMID배로 맞닿음 → 한 덩이 + 일자 골. 위쪽 반지름을 길게(FRYU) 해 옆에서 둥근 돔
        #  ③ 몸 점의 (x,y)를 꼭지째 안쪽·위로 옮기고(꼭지 둘레는 그대로 따라감 → 그림의 꼭지 자리가 봉우리 꼭대기) 나머지는 고르게 펴서 겹친 면을 없앤 뒤 z = base + h
        #  ④ 골: 가운데 선 점은 가슴판 높이에 두고, 바로 옆 점을 가운데로 바짝 붙임(FGW) → 좁고 깊은 틈. 가운데 선 점의 빛 방향을 아래로 돌려 어두운 선으로 보이게(FCLN)
        from scipy.interpolate import RBFInterpolator
        P0 = B.P; u0 = np.abs(P0[:, 0]); sgn = np.where(P0[:, 0] >= 0, 1.0, -1.0)
        CX, CY = E('FCX', 0.6), BYc + E('FCY', 0.15); RXI, RXO, RYU, RYD, FP = CX / np.sqrt(1 - E('FMID', 0.72) ** (1 / E('FPOW', 1.5))), E('FRXO', 0.85), E('FRYU', 1.15), E('FRYD', 0.8), E('FPOW', 1.5)
        def mound(u_, y_):
            a_ = (u_ - CX) / np.where(u_ > CX, RXO, RXI); b_ = (y_ - CY) / np.where(y_ > CY, RYU, RYD); return np.clip(1 - a_ * a_ - b_ * b_, 0, 1) ** FP
        inmask = lambda u_, y_: ((u_ - BX) / E('FMX', 0.78)) ** 2 + ((y_ - BYc) / np.where(y_ > BYc, E('FMYU', 0.85), E('FMYD', 0.8))) ** 2 < 1
        fr = ~B.isarm & ~B.ishead & (P0[:, 2] > 0.3)
        mid = fr & (u0 < 0.02)
        kn = ~B.isarm & ~B.ishead & (P0[:, 2] > 0.0) & (u0 < 1.9) & (P0[:, 1] > 2.6) & (P0[:, 1] < 6.4) & ~inmask(u0, P0[:, 1])
        kx = np.stack([u0[kn], P0[kn, 1]], 1); _, ki = np.unique(np.round(kx, 3), axis=0, return_index=True)
        base = RBFInterpolator(kx[ki], P0[kn, 2][ki], kernel='thin_plate_spline', smoothing=E('FBSM', 0.002))
        R2 = fr & ~mid & (inmask(u0, P0[:, 1]) | (mound(u0, P0[:, 1]) > 0))
        # 같은 자리 점(그림 이음매) 묶기 + 이웃
        g_ = np.unique(np.round(P0, 4), axis=0, return_inverse=True)[1].ravel(); NG = g_.max() + 1
        ed = np.concatenate([B.F[:, [0, 1]], B.F[:, [1, 2]], B.F[:, [2, 0]]]); eg = np.unique(np.sort(g_[ed], 1), axis=0); eg = eg[eg[:, 0] != eg[:, 1]]
        def gavg(val):
            acc = np.zeros((NG,) + val.shape[1:]); cnt = np.zeros(NG); vg = np.zeros((NG,) + val.shape[1:]); vg[g_] = val
            np.add.at(acc, eg[:, 0], vg[eg[:, 1]]); np.add.at(acc, eg[:, 1], vg[eg[:, 0]]); np.add.at(cnt, eg[:, 0], 1); np.add.at(cnt, eg[:, 1], 1)
            return (acc / np.maximum(cnt, 1).reshape((-1,) + (1,) * (val.ndim - 1)))[g_]
        # ③ (u, y) 옮기기: 꼭지 둘레는 통째로, 멀어질수록 덜
        d0 = np.hypot(u0 - BX, P0[:, 1] - BYc); fw_ = np.clip(1 - d0 / E('FRB', 1.0), 0, 1); fw_ = fw_ * fw_ * (3 - 2 * fw_)
        Q = np.stack([u0 + (CX - BX) * fw_, P0[:, 1] + (CY + E('FTY', -0.3) - BYc) * fw_], 1)   # FTY: 그림의 꼭지 자리는 봉우리 꼭대기보다 아래에(목선에서 멀리); Q[~R2] = np.stack([u0, P0[:, 1]], 1)[~R2]
        core = np.clip(1 - d0 / E('FCORE', 0.3), 0, 1); stepw = (R2 * (1 - core * core * (3 - 2 * core)))[:, None]
        sx = sgn[:, None] * np.array([1.0, 0.0]) + np.array([0.0, 1.0])
        for _ in range(int(E('FRELAX', 40))):
            Qs = Q * sx; Qs = Qs + (gavg(Qs) - Qs) * 0.5 * stepw; Q = Qs * sx
        Q[:, 0] = np.where(R2, np.maximum(Q[:, 0], 0.03), Q[:, 0])
        # ④ 골: 가운데 선 점의 이웃을 가운데로 바짝
        midg = np.zeros(NG, bool); midg[g_[mid]] = True; nbm = np.zeros(NG, bool); nbm[eg[midg[eg[:, 1]], 0]] = True; nbm[eg[midg[eg[:, 0]], 1]] = True
        ring = R2 & nbm[g_]; cst = lambda y_: np.clip(mound(np.zeros_like(y_), y_) / E('FCS', 0.25), 0, 1)
        c_ = cst(Q[:, 1]) * ring; Q[:, 0] = Q[:, 0] * (1 - c_) + E('FGW', 0.07) * c_
        Hf = (ap[2] + E('FPZ', 0.3) - base(np.array([[CX, CY]]))[0])
        Pd = P0.copy(); zz = base(Q[R2]) + Hf * mound(Q[R2, 0], Q[R2, 1])
        Pd[R2, 0] = sgn[R2] * Q[R2, 0]; Pd[R2, 1] = Q[R2, 1]; Pd[R2, 2] = zz
        cm = cst(P0[:, 1]) * mid; Pd[:, 2] += Hf * mound(np.zeros(len(P0)), P0[:, 1]) * (1 - E('FCLD', 1.0)) * mid
        fpush = np.maximum(R2.astype(float), (cm > 0).astype(float)); NCLEFT = cm
        A2 = lambda X_, F_: 0.5 * ((X_[F_[:, 1], 0] - X_[F_[:, 0], 0]) * (X_[F_[:, 2], 1] - X_[F_[:, 0], 1]) - (X_[F_[:, 2], 0] - X_[F_[:, 0], 0]) * (X_[F_[:, 1], 1] - X_[F_[:, 0], 1]))
        Fm_ = B.F[R2[B.F].any(1) & fr[B.F].all(1)]; print('field: H %.2f' % Hf, 'verts', int(R2.sum()), 'flipped faces', int((A2(Pd, Fm_) * A2(P0, Fm_) < 0).sum()), '/', len(Fm_), 'cleft verts', int((cm > 0).sum()), 'ring', int(ring.sum()))
    if FIELD:   # 덮임 검사(그림의 꼭지 색 범위 = 원래 꼭지에서 0.2 안): 가장 높은 곳이 그 자리 목선보다 얼마나 아래인지
        ar = np.nonzero(R2 & (d0 < 0.2))[0]; mg_ = min(ytop(abs(np.arctan2(Pd[i, 0], Pd[i, 2] - 0.1))) - Pd[i, 1] for i in ar)
        print('areola top below neckline %.2f' % mg_, 'OK' if mg_ >= E('AMARG', 0.15) else '*** 꼭지 색이 드러남 ***')
    for sg in ((1, -1) if not FIELD else ()):
        own = okv & (B.P[:, 0] * sg > -0.02)
        d = np.hypot((B.P[:, 0] - sg * BX), (B.P[:, 1] - BYc) * 1.1) / RB
        f = np.clip(1 - d, 0, 1); f = f * f * (3 - 2 * f) * own
        Pd[:, 0] -= sg * PX * f; Pd[:, 1] += PY * f; Pd[:, 2] += PZ * f
        if E('UPF', 0.45) > 0:   # 가슴 윗부분을 앞으로 채워 둥근 돔(옆에서 원뿔처럼 곧은 윗선이 아니게)
            gu = np.exp(-(np.hypot((B.P[:, 0] - sg * BX) * 0.8, B.P[:, 1] - BYc - E('UPY', 0.35)) / E('UPR', 0.6)) ** 2) * own
            Pd[:, 2] += E('UPF', 0.45) * gu; f = np.maximum(f, gu * (gu > 0.01))
        if E('TIPF', 0) > 0:   # 2026-12-05 사용자: 가슴 끝이 뾰족하지 않게 둥글게 — 꼭지 둘레를 살짝 눌러 둥근 돔으로
            gt = np.exp(-(np.hypot(B.P[:, 0] - sg * BX, B.P[:, 1] - BYc) / E('TIPR', 0.35)) ** 2) * own
            Pd[:, 2] -= E('TIPF', 0) * gt; f = np.maximum(f, gt * (gt > 0.01))
        if E('GAP', 0.01) >= 0:   # 2026-12-05 사용자: 따로 둥근 가슴이 아니라 서로 눌려 한 덩이, 가운데 일자 골. 가운데 선을 못 넘고 납작하게 맞닿게
            dI = np.hypot((B.P[:, 0] - sg * BX), (B.P[:, 1] - BYc) * 1.1) / (RB * E('RBI', 1.4)); wI = np.clip(1 - dI, 0, 1); wI = wI * wI * (3 - 2 * wI)
            sI = np.clip((BX - sg * B.P[:, 0]) / 0.4, 0, 1); wI = wI * sI * sI * (3 - 2 * sI) * own
            Pd[:, 0] -= sg * E('PXI', 1.0) * wI; Pd[:, 1] += E('PYI', 0.6) * wI;   # 안쪽 살만 위로(꼭지 높이는 그대로 → 목선 위로 골이 길게)
            f = np.maximum(f, wI)   # 꼭지 안쪽 살을 가운데로 더 밀어 맞닿게
            g_, k_ = E('GAP', 0.01), E('GK', 0.04); xs_ = sg * Pd[:, 0]; m_ = own & (f > 0)
            xs2 = g_ + k_ * np.logaddexp(0, (xs_ - g_) / k_)
            Pd[m_, 0] = sg * xs2[m_]
            Pd[m_, 2] += E('GZ', 0.0) * np.clip((g_ + 0.25 - xs_[m_]) / 0.25, 0, 1) * f[m_]   # 눌린 안쪽 살은 앞으로 살짝 밀려 나옴
        fpush = np.maximum(fpush, f)
    B.P = Pd                                   # 아래 니트 가슴 윤곽 계산은 모은 가슴 기준
    for sg in (1, -1):   # 덮임 검사: 모은 가슴 꼭지 높이가 그 자리 목선보다 충분히 아래인지(MARG 이상)
        i_ = int(np.argmin(np.hypot(P_ORIG[:, 0] - sg * BX, P_ORIG[:, 1] - BYc) + 9 * ~okv)); q = Pd[i_]
        zc_ = np.interp(q[1], np.arange(-10, 10, 0.1), np.interp(np.arange(-10, 10, 0.1), [3, 5], [0.1, 0.1]))
        mg = ytop(abs(np.arctan2(q[0], q[2] - 0.1))) - q[1]
        print('apex', np.round(q, 2), 'neckline margin', round(float(mg), 2), 'OK' if mg >= E('MARG', 0.19) else '*** 너무 드러남 ***')
BUSTV = np.zeros(len(B.P), bool)
if not CROP and E('BUST', 1) > 0:
    BY0, BY1, BPH = E('BY0', 3.3), E('BY1', 5.35), E('BPH', 1.1)
    RADM = np.zeros((R_, C_)); WM = np.zeros((R_, C_)); ZM = np.zeros((R_, C_))
    cache = {}
    for r_ in range(R_):
        for c_ in range(C_):
            y_ = X[r_, c_, 1]; ph_ = T['phi'][c_]
            w = np.clip((y_ - BY0) / 0.35, 0, 1) * np.clip((BY1 - y_) / 0.35, 0, 1) * np.clip((BPH - ph_) / 0.3, 0, 1)
            if w <= 0: continue
            ky = round(y_, 2)
            if ky not in cache: cache[ky] = sec_segments(ky)
            z_ = np.interp(y_, T['ys'], T['cz']); th_ = T['th'][c_]
            rf = ray_far(cache[ky], np.array([0, z_]), np.array([np.sin(th_), np.cos(th_)]))
            if rf <= 0: continue
            # 목선 가장자리에서는 살에 붙게(BOFFE), 아래로 BEW만큼 내려가며 원래 여유(BOFF)로. 가장자리까지 BOFF면 니트가 살에서 3cm 떠서 그 틈으로 안쪽 면이 보였다(2026-12-05 어려운 일 3, FIELD일 때만)
            be_ = np.clip((ytop(ph_) - y_) / E('BEW', 0.4), 0, 1); be_ = be_ * be_ * (3 - 2 * be_)
            bo_ = E('BOFF', 0.35) if not (PUSH and FIELD) else E('BOFFE', 0.07) + (E('BOFF', 0.35) - E('BOFFE', 0.07)) * be_
            RADM[r_, c_] = rf + bo_; WM[r_, c_] = w; ZM[r_, c_] = z_
    if E('BTOP', 0) > 0 or E('BRY', 4.0) > 0:   # 목선 가장자리 근처는 가슴 사이로 파고들지 않고 다리처럼 건너가게(둘레 방향 이웃 중 가장 바깥 값, 계단 모양 방지)
        NB_ = int(E('BNB', 12))
        for r_ in range(R_):
            for c_ in range(C_):
                if WM[r_, c_] <= 0: continue
                a_ = np.clip(1 - (ytop(T['phi'][c_]) - X[r_, c_, 1]) / E('BTOP', 0), 0, 1) if E('BTOP', 0) > 0 else 0.0
                if E('BRY', 4.0) > 0: a_ = max(a_, float(np.clip((E('BRY', 4.0) - X[r_, c_, 1]) / E('BRYW', 0.35), 0, 1)))   # 가슴 아래는 골로 파고들지 않고 건너가게(일자 자국이 가슴 아래에서 끝남)
                if a_ <= 0: continue
                nb = [(c_ + k) % C_ for k in range(-NB_, NB_ + 1)]
                mx = max(RADM[r_, k] for k in nb if WM[r_, k] > 0)
                RADM[r_, c_] = RADM[r_, c_] + a_ * (mx - RADM[r_, c_])
    for _ in range(int(E('BSM', 2))):   # 위아래·둘레로 살짝 고르게(살 안으로는 안 들어가게 원래 값 아래로는 내리지 않음)
        m_ = WM > 0; S_ = RADM.copy()
        S_[1:-1, 1:-1] = 0.4 * RADM[1:-1, 1:-1] + 0.15 * (RADM[2:, 1:-1] + RADM[:-2, 1:-1] + RADM[1:-1, 2:] + RADM[1:-1, :-2])
        full = m_.copy(); full[1:-1, 1:-1] &= m_[2:, 1:-1] & m_[:-2, 1:-1] & m_[1:-1, 2:] & m_[1:-1, :-2]
        RADM = np.where(full, np.maximum(S_, RADM - 0.015), RADM)
    for r_ in range(R_):
        for c_ in range(C_):
            if WM[r_, c_] <= 0: continue
            d_ = np.array([X[r_, c_, 0], X[r_, c_, 2] - ZM[r_, c_]]); r0 = np.hypot(*d_)
            if RADM[r_, c_] < r0 or PUSH:
                k_ = ((1 - WM[r_, c_]) * r0 + WM[r_, c_] * RADM[r_, c_]) / r0; X[r_, c_, 0] = d_[0] * k_; X[r_, c_, 2] = ZM[r_, c_] + d_[1] * k_
if not CROP and E('TAUT', 1) > 0:   # 2026-12-05 사용자: 가슴 때문에 옷이 팽팽 — 올록볼록 따라가지 않고 판판하게(가로: 단면 볼록 껍질, 세로: 가슴 꼭지 아래는 곧게)
    from scipy.spatial import ConvexHull
    tw_ = E('TAUT', 1); fc_ = np.nonzero(T['phi'] < E('TPH', 1.3))[0]
    czf = lambda y: np.interp(y, T['ys'], T['cz'])
    X_pre = X.copy()
    for r_ in range(R_):   # 가로
        P2 = np.stack([X[r_, :, 0], X[r_, :, 2] - czf(X[r_, :, 1])], 1)
        hv = ConvexHull(P2).vertices; hs_ = np.array([[P2[hv[i]], P2[hv[(i + 1) % len(hv)]]] for i in range(len(hv))])
        for c_ in fc_:
            r0 = np.hypot(*P2[c_]); 
            if r0 < 1e-6: continue
            rh = ray_far(hs_, np.zeros(2), P2[c_] / r0)
            if rh > r0: k_ = 1 + tw_ * (rh - r0) / r0; X[r_, c_, 0] *= k_; X[r_, c_, 2] = czf(X[r_, c_, 1]) + (X[r_, c_, 2] - czf(X[r_, c_, 1])) * k_
    for c_ in fc_:   # 세로: 가슴 꼭지(가장 튀어나온 줄) 아래는 위쪽 오목 껍질로(가슴 아래로 파고들지 않음)
        ys_ = X[:, c_, 1]; d_ = np.stack([X[:, c_, 0], X[:, c_, 2] - czf(ys_)], 1); rr_ = np.hypot(d_[:, 0], d_[:, 1])
        bz = np.nonzero((ys_ > 3.4) & (ys_ < 4.9))[0]
        if len(bz) == 0: continue
        ia = bz[np.argmax(rr_[bz])]; idx = list(range(0 if E('TVALL', 0) > 0 else ia, R_))   # TVALL: 가슴 위쪽 오목한 곳도 펴서(둥글게)
        env = []   # (y 내림차순) 위쪽 껍질
        for i in idx:
            while len(env) >= 2:
                (y1, r1), (y2, r2) = (ys_[env[-2]], rr_[env[-2]]), (ys_[env[-1]], rr_[env[-1]])
                if (r2 - r1) * (ys_[i] - y1) - (rr_[i] - r1) * (y2 - y1) <= 0: env.pop()   # 가운데 점이 직선 아래면 뺌
                else: break
            env.append(i)
        ey = ys_[env][::-1]; er = rr_[env][::-1]
        for i in idx:
            rn = np.interp(ys_[i], ey, er)
            if rn > rr_[i]: k_ = 1 + tw_ * (rn - rr_[i]) / rr_[i]; X[i, c_, 0] *= k_; X[i, c_, 2] = czf(ys_[i]) + (X[i, c_, 2] - czf(ys_[i])) * k_
    def rad_(Xa):
        zc = czf(Xa[..., 1]); return np.hypot(Xa[..., 0], Xa[..., 2] - zc)
    r_lo = rad_(X_pre)
    tipz = (X_pre[..., 1] > 3.5) & (X_pre[..., 1] < 4.8) & (T['phi'][None, :] < 0.9)
    r_lo = r_lo - E('TIPD', 0.15) * tipz   # 가슴 끝은 몸보다 살짝 안쪽까지 둥글게 펼 수 있게(몸은 아래에서 천 안으로 넣음)
    for _ in range(int(E('TSM', 20))):   # 줄마다 껍질이 달라 생기는 가로 줄무늬를 위아래·옆으로 고르게(몸 따라가던 원래 값 안으로는 안 들어감)
        r_ = rad_(X); rs = r_.copy()
        rs[1:-1] = 0.5 * r_[1:-1] + 0.25 * (r_[2:] + r_[:-2])
        rs = 0.6 * rs + 0.2 * (np.roll(rs, 1, 1) + np.roll(rs, -1, 1))
        rs = np.maximum(rs, r_lo); m_ = np.zeros(C_, bool); m_[fc_] = True
        nk = np.where(m_[None, :] & (np.arange(R_)[:, None] > 0), rs / np.maximum(r_, 1e-6), 1.0)
        zc = czf(X[..., 1]); X[..., 0] *= nk; X[..., 2] = zc + (X[..., 2] - zc) * nk
    # 목선 가장자리 근처는 살에 붙은 원래 모양으로 서서히(살에서 떠서 턱이 지지 않게)
    yt_c = np.array([ytop(p_) for p_ in T['phi']])[None, :]
    wb = np.clip((yt_c - X_pre[..., 1] - E('TNK', 0.05)) / E('TNKW', 0.45), 0, 1); wb = wb * wb * (3 - 2 * wb)
    wp = np.clip((E('TPH', 1.3) - T['phi']) / E('TPW', 0.45), 0, 1)[None, :]; wb = wb * wp * wp * (3 - 2 * wp)   # 옆구리 쪽 경계는 서서히(비스듬한 주름선 없게)
    X = X_pre + wb[..., None] * (X - X_pre)
    if E('TIPD', 0.15) > 0 and PUSH:   # 천보다 튀어나온 모은 가슴 살은 천 안쪽으로(morph에 반영)
        rk = rad_(X); thc = T['th']; mvv = np.nonzero((fpush > 1e-4) & (Pd[:, 2] > 0.3))[0]
        for i_ in mvv:
            q_ = Pd[i_]; zc = czf(q_[1]); a_ = np.arctan2(q_[0], q_[2] - zc)
            cf = ((a_ - np.pi) % (2 * np.pi)) / (2 * np.pi) * C_; c0 = int(cf) % C_; c1 = (c0 + 1) % C_; t_ = cf - int(cf)
            rr = []
            for cc in (c0, c1):
                o_ = np.argsort(X[:, cc, 1]); rr.append(np.interp(q_[1], X[o_, cc, 1], rk[o_, cc], left=np.nan, right=np.nan))
            if np.isnan(rr).any(): continue
            rmax = (1 - t_) * rr[0] + t_ * rr[1] - E('TIPG', 0.06); r0 = np.hypot(q_[0], q_[2] - zc)
            if r0 > rmax: k_ = rmax / r0; Pd[i_, 0] *= k_; Pd[i_, 2] = zc + (q_[2] - zc) * k_
if os.environ.get('DUMPX'): np.save(os.environ['DUMPX'], X)
B.P = P_ORIG
# 끝부분 다듬기(2026-12-05 사용자): 목선 가장자리 몇 줄을 둘레 방향으로 고르게(들쭉날쭉·모서리 없앰)
EW = np.clip((T['phi'] - E('EPH', 0.45)) / 0.3, 0, 1)   # 목선 옆·어깨 모서리만(가슴 쪽 바닥은 그대로: 살 조각과 맞물림)
for r_, it_ in enumerate((int(E('ESM', 8)), 6, 4, 2)):
    for _ in range(it_):
        sm_ = 0.5 * X[r_] + 0.25 * (np.roll(X[r_], 1, 0) + np.roll(X[r_], -1, 0))
        X[r_] = X[r_] + EW[:, None] * (sm_ - X[r_])
U = np.tile(np.arange(C_) / C_, (R_, 1)); V = 0.02 + 0.28 * T['s'][:, None] * np.ones((1, C_))
if E('ZVY', 1) > 0:   # 지퍼 천 자리(앞 가운데 몇 줄)는 v를 높이로 맞춤(줄마다 높이가 달라 지퍼 그림이 비스듬히 번지지 않게)
    cm_ = C_ // 2; yc_ = X[:, cm_, 1]; o_ = np.argsort(yc_)
    for c_ in range(cm_ - int(E('ZVN', 3)), cm_ + int(E('ZVN', 3)) + 1):
        V[:, c_] = np.maximum(np.interp(X[:, c_, 1], yc_[o_], V[o_, cm_]), V[0, c_] if c_ != cm_ else 0)
p0, u0, f0 = grid_mesh(X, U, V)
parts = [(p0, u0, f0, np.ones(len(p0)))]
if E('ROLL', 1) > 0:   # 목선 가장자리를 둥글게 말아 접은 단(두께 2*RR_): 겉면 → 위로 넘어 → 안쪽으로
    RR_ = E('ROLLR', 0.028); e_ = X[0]; dv = X[1] - X[0]; dv /= np.linalg.norm(dv, axis=1)[:, None]
    zc_ = np.interp(e_[:, 1], T['ys'], T['cz']); o_ = np.stack([e_[:, 0], np.zeros(C_), e_[:, 2] - zc_], 1)
    o_ -= dv * (o_ * dv).sum(1)[:, None]; o_ /= np.linalg.norm(o_, axis=1)[:, None]
    c0 = e_ - o_ * RR_; aa = np.linspace(0, E('ROLLA', 1.0) * np.pi, 6)   # ROLLA<1: 안쪽으로 덜 말아 목선 안쪽 그늘 띠가 안 보이게
    Xr = np.stack([c0 + o_ * RR_ * np.cos(a) - dv * RR_ * np.sin(a) for a in aa])
    pr, ur, fr = grid_mesh(Xr, np.tile(np.arange(C_) / C_, (len(aa), 1)), np.full((len(aa), C_), 0.025))
    parts.append((pr, ur, fr, np.full(len(pr), 0.92)))

# 긴 소매: 손목까지, 끝은 골지 단으로 좁아지고 그 위로 살짝 부풂
off = lambda t: E('SLV', 0.035) + 0.05 * np.clip(1 - t / 0.35, 0, 1) + 0.01 * np.clip(t, 0, 1.8) - 0.01 * np.clip((t - 1.8) / 0.06, 0, 1)   # 팔에 붙는 소매
arm_in = np.zeros(len(B.P), bool)
for sd in ('l', 'r'):
    Xs, ts, ins = sleeve(B, sd, -0.04, E('SLEND', 1.97), off, CS=26, RS=int(28 * E('SLEND', 1.97) / 1.97) + 4); arm_in |= ins   # SLEND: 소매 끝(0.5 = 반팔, 2026-12-06 크롭티)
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
    cen = []; rr = []; qs_ = []
    for y in ys:
        q = B.section(y); q = q[q[:, 0] * side > -0.02]
        ov = E('OVL', 0.14) * np.clip((y + 0.2) / 0.8, 0, 1)        # 엉덩이 위: 가운데를 조금 넘어가 두 통이 겹치게(앞뒤 가운데가 갈라지지 않게)
        if y > -0.2: q = np.vstack([q, [[-side * ov, q[:, 1].min()], [-side * ov, q[:, 1].max()]]])
        c = np.array([np.median(q[:, 0]) if y < 0.6 else side * 0.55, np.median(q[:, 1])])
        cen.append(c); rr.append(hull_radius(q, c, ang)); qs_.append(q)
    cen = np.array(cen); rr = np.array(rr)
    for k in range(4): cen = np.vstack([cen[:1], 0.5 * cen[1:-1] + 0.25 * (cen[2:] + cen[:-2]), cen[-1:]])
    if E('FOLLOW', 0) > 0: rr = np.array([hull_radius(q, c, ang) for q, c in zip(qs_, cen)])   # 2026-12-06: 옮긴 중심에서 반지름을 다시 잼(엉덩이 아래 바지가 뒤로 밀려 불룩하던 것)
    rr = np.maximum(smooth_rows(rr.copy(), 2), rr)
    raw_ = rr.copy()
    for _ in range(6):
        S = rr.copy(); S[1:-1] = 0.5 * rr[1:-1] + 0.25 * (rr[2:] + rr[:-2])
        rr = np.maximum(S, raw_) if E('FOLLOW', 0) > 0 else np.maximum(S, rr)   # FOLLOW=1(2026-12-06 스키니진): 엉덩이 아래 접힘을 따라 들어감(예전엔 위아래로 큰 값만 남아 엉덩이 뒤가 불룩)
    hp = int(np.searchsorted(-ys, -0.3))                     # 사타구니 조금 아래부터 넓은 통
    base_r = rr[hp].mean()
    for i in range(hp + 1, RL):
        if E('SKINNY', 0) > 0: continue                       # 2026-12-06 스키니진: 다리 단면 그대로(넓히지 않음)
        rr[i] = np.maximum(rr[i], np.maximum(rr[i - 1], base_r) + WIDE * (ys[i - 1] - ys[i]) * 0.2)
        rr[i] = 0.6 * rr[i] + 0.4 * rr[i].mean()              # 둥근 통으로
    Xl = np.zeros((RL, CL, 3))
    for i, y in enumerate(ys):
        r = rr[i] + POFF + E('LOOSE', 0.06) * np.clip((0.6 - y) / 2.0, 0, 1) + (0 if CROP else E('TUCK', 0.05) * np.clip((y - TOPHEM + 0.3) / 0.3, 0, 1))   # 니트 끝을 덮게
        Xl[i, :, 0] = cen[i, 0] + np.sin(ang) * r; Xl[i, :, 1] = y; Xl[i, :, 2] = cen[i, 1] + np.cos(ang) * r
    Ul = np.tile(np.arange(CL) / CL, (RL, 1)); Vl = np.tile(np.linspace(0.52, 0.98, RL)[:, None], (1, CL))
    p, u, f = grid_mesh(Xl, Ul, Vl); parts.append((p, u, f, np.ones(len(p))))
    sel = (B.P[:, 0] * side > -0.05) & (B.P[:, 1] < WAIST - 0.1) & (B.P[:, 1] > ANKLE + 0.15) & ~B.isarm
    yi = np.clip(np.interp(-B.P[:, 1], -ys, np.arange(RL)), 0, RL - 1).astype(int)
    d = B.P[:, [0, 2]] - cen[yi]; a = np.arctan2(d[:, 0], d[:, 1]) % (2 * np.pi); ai = np.round(a / (2 * np.pi) * CL).astype(int) % CL
    leg_in |= sel & (np.hypot(d[:, 0], d[:, 1]) < rr[yi, ai] + POFF * 0.5)
    if E('FOLLOW', 0) > 0: leg_in |= sel   # 스키니진: 허리~발목 다리 살은 모두 숨김(몸에 붙어 살이 점처럼 비치던 것)
    print('leg', side, 'thigh r', round(float(base_r), 2), 'hem r', round(float(rr[-1].mean()), 2))

pos, uv, F, col, spans = combine(parts)
nt = spans[0][1]; sl = np.zeros(len(pos), bool); sl[spans[1 + int(E('ROLL', 1) > 0)][0]:ntop] = True; pants = np.zeros(len(pos), bool); pants[ntop:] = True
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
NAME = os.environ.get('NAME', 'knitwide')
mesh = mesh_json(NAME, pos, uv, F, W, B.NB, NAME + '_01.jpg', {'double': True, 'rough': 0.9}, nsmooth=3)
meshes = [mesh]; extra_out = {}
MODE = os.environ.get('PUSHMODE', 'morph')   # morph: 몸 점을 옮기는 값(Room1009가 적용) / patch: 살 조각 메시
if PUSH and MODE == 'morph':
    bm = B.mesh; Nd = vnormals(Pd, B.F); N0 = np.array(bm['n']).reshape(-1, 3) if 'n' in bm else B.N
    a = np.clip(fpush * 8, 0, 1)[:, None]; Nn = (1 - a) * N0 + a * Nd; Nn /= np.linalg.norm(Nn, axis=1)[:, None]
    am = (np.clip(1 - np.abs(Pd[:, 0]) / E('MNX', 0.18), 0, 1) * (fpush > 1e-4) * (NCLEFT is None))[:, None]   # 가운데 맞닿은 살 면은 빛 방향을 앞쪽으로(옆을 향해 밝은 삼각형이 생기지 않게)
    tgt_ = np.stack([np.sign(Pd[:, 0]) * E('MNT', 0.45), np.full(len(Pd), 0.15), np.ones(len(Pd))], 1)   # 양쪽을 살짝 반대로 기울여 골 선은 남김
    Nn = (1 - am) * Nn + am * tgt_; Nn /= np.linalg.norm(Nn, axis=1)[:, None]
    if NCLEFT is not None:
        ac = (NCLEFT * E('FCLN', 0.15))[:, None]; Nn = (1 - ac) * Nn + ac * np.array([0.0, -1.0, 0.15]); Nn /= np.linalg.norm(Nn, axis=1)[:, None]
    mv = np.nonzero(fpush > 1e-4)[0]; dd = Pd[mv] - P_ORIG[mv]
    extra_out['morph'] = np.round(np.concatenate([mv[:, None], dd, Nn[mv]], 1), 4).ravel().tolist()
    extra_out['morph'] = [int(x) if k % 7 == 0 else x for k, x in enumerate(extra_out['morph'])]
    print('morph verts', len(mv))
    cand = np.nonzero((fpush[B.F] > 1e-4).any(1))[0]                    # 움직인 살 가운데 목선 아래(니트 속)는 숨김
    cc_ = Pd[B.F[cand]].mean(1); zc_ = np.interp(cc_[:, 1], T['ys'], T['cz'])
    pc_ = np.abs(np.arctan2(cc_[:, 0], cc_[:, 2] - zc_)); yt_ = np.array([ytop(p_) for p_ in pc_])
    hid = sorted(set(hid) | set(cand[cc_[:, 1] < yt_ - E('PUND', 0.9)].tolist()))
if PUSH and MODE == 'morph' and NCLEFT is not None:   # FIELD: 움직인 몸 면은 옮긴 자리로 다시 판단 — 세 꼭짓점이 모두 목선보다 FHM 넘게 아래일 때만 숨김(원래 자리로 판단하면 목선 가장자리에 구멍이 남)
    mvf = np.nonzero((fpush[B.F] > 1e-4).any(1))[0]; q_ = Pd[B.F[mvf]]; zc_ = np.interp(q_[..., 1], T['ys'], T['cz'])
    pv_ = np.abs(np.arctan2(q_[..., 0], q_[..., 2] - zc_)); yt_ = np.vectorize(ytop)(pv_)
    under = (q_[..., 1] < yt_ - E('FHM', 0.12)).all(1)
    hid = sorted((set(hid) - set(mvf.tolist())) | set(mvf[under].tolist())); print('field hide', int(under.sum()), '/', len(mvf))
if PUSH and NCLEFT is None and E('UNHIDE', 1) > 0:   # 목선 위(밖으로 보이는 곳)인 몸 면은 숨기지 않음(가슴골 틈으로 니트 안쪽이 비치지 않게)
    PP_ = Pd if MODE == 'morph' else P_ORIG; hh_ = np.array(hid, int)
    cc_ = PP_[B.F[hh_]].mean(1); zc_ = np.interp(cc_[:, 1], T['ys'], T['cz'])
    fr_ = (cc_[:, 2] > 0.3) & (np.abs(cc_[:, 0]) < 1.2)
    pc_ = np.abs(np.arctan2(cc_[:, 0], cc_[:, 2] - zc_)); yt_ = np.array([ytop(p_) for p_ in pc_])
    keep_ = fr_ & (cc_[:, 1] > yt_ + E('UNH', -0.25))
    print('unhide', int(keep_.sum())); hid = sorted(hh_[~keep_].tolist())
if PUSH and MODE == 'patch':
    hs = set(hid)
    cand = [i for i in np.nonzero((fpush[B.F] > 1e-4).any(1))[0] if i not in hs]
    cc_ = Pd[B.F[cand]].mean(1); zc_ = np.interp(cc_[:, 1], T['ys'], T['cz'])
    pc_ = np.abs(np.arctan2(cc_[:, 0], cc_[:, 2] - zc_)); yt_ = np.array([ytop(p_) for p_ in pc_])
    under = cc_[:, 1] < yt_ - E('PUND', 0.9)                      # 목선 아래(니트 속): 살 조각에 넣지 않고 숨김
    pf = [i for i, u_ in zip(cand, under) if not u_]; hs |= {i for i, u_ in zip(cand, under) if u_}   # 보이는 움직인 살만
    vv = np.unique(B.F[pf]); remap = -np.ones(len(B.P), int); remap[vv] = np.arange(len(vv))
    bm = B.mesh; I4 = np.array(bm['skinIndex']).reshape(-1, 4); W4 = np.array(bm['skinWeight']).reshape(-1, 4)
    # 빛 방향: 움직인 몸 전체로 다시 재고, 가장자리(안 움직인 점)는 원래 몸 값
    Nd = vnormals(Pd, B.F); N0 = np.array(bm['n']).reshape(-1, 3) if 'n' in bm else B.N
    a = np.clip(fpush * 8, 0, 1)[:, None]; Nn = (1 - a) * N0 + a * Nd; Nn /= np.linalg.norm(Nn, axis=1)[:, None]
    meshes.append({'name': 'knitwide_skin', 'skin': True, 'tex': bm['tex'], 'order': 0,
                   'pos': np.round(Pd[vv], 4).ravel().tolist(), 'uv': np.array(bm['uv']).reshape(-1, 2)[vv].ravel().tolist(),
                   'idx': remap[B.F[pf]].ravel().tolist(), 'skinIndex': I4[vv].ravel().tolist(), 'skinWeight': W4[vv].ravel().tolist(),
                   'n': np.round(Nn[vv], 2).ravel().tolist()})
    hid = sorted(hs | set(pf))
    print('push-up skin patch verts', len(vv), 'tris', len(pf))
json.dump({'shape': NAME, 'meshes': meshes, 'hide': runs(hid), **extra_out}, open(DST, 'w'), separators=(',', ':'))
print('size', os.path.getsize(DST))
