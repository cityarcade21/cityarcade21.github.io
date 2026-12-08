# 바니걸 소품(2026-12-07 K 의상 14): 토끼 귀(머리띠) · 흰 목깃 + 검은 나비넥타이 · 흰 손목 커프스를 옷 json에 조각으로 더한다.
# python3 bunny_acc.py 기본몸.json 옷.json 출력.json   (그림: 귀 바깥 EARTEX, 귀 안 bunny_pink.jpg, 흰 것 bunny_white.jpg, 넥타이 EARTEX)
# 조절값: EL 귀 길이 · EW 귀 폭 · ET 귀 두께 · EX 귀 좌우 자리 · ETILT 바깥으로 기울기(도) · EBACK 뒤로 젖힘(도) · CH 목깃 높이 · CY 목깃 가운데 높이 · KY 커프스 자리(아래팔 0~1)
import json, os, sys
import numpy as np
from garment import Body, mesh_json, near_weights

SRC, OUTF, DST = sys.argv[1:4]
E = lambda k, d: float(os.environ.get(k, d))
M = json.load(open(SRC)); B = Body(M); O = json.load(open(OUTF))
BN = {b['name']: np.array(b['head'], float) for b in M['bones']}; bi = {b['name']: i for i, b in enumerate(M['bones'])}
EARTEX = os.environ.get('EARTEX', 'leo_01.jpg'); BOWTEX = os.environ.get('BOWTEX', EARTEX)   # BOWTEX: 나비넥타이 그림(K 의상 15)


def ellipsoid(c, ax, ay, az, R, nu=24, nv=16):   # 타원체(R: 3x3 회전) — 점·uv·삼각형
    u = np.linspace(0, 2 * np.pi, nu, endpoint=False); v = np.linspace(0, np.pi, nv)
    U, V = np.meshgrid(u, v)
    X = np.stack([ax * np.sin(V) * np.cos(U), ay * np.cos(V), az * np.sin(V) * np.sin(U)], -1).reshape(-1, 3)
    X = X @ R.T + c
    uv = np.stack([U.ravel() / (2 * np.pi), 1 - V.ravel() / np.pi], 1)
    F = []
    for j in range(nv - 1):
        for i in range(nu):
            a, b = j * nu + i, j * nu + (i + 1) % nu; c_, d = a + nu, b + nu
            F += [[a, c_, b], [b, c_, d]]
    return X, uv, np.array(F)


def ring(cx, cz, rx, rz, y0, y1, nu=40, thick=0.03):   # 두께 있는 띠(바깥·안·윗단·아랫단)
    u = np.linspace(0, 2 * np.pi, nu, endpoint=False); P, F = [], []
    for k, (s, y) in enumerate([(1, y0), (1, y1), (0, y1), (0, y0)]):
        r = 1 + (thick if s else 0)
        P.append(np.stack([cx + rx * r * np.sin(u), np.full(nu, y), cz + rz * r * np.cos(u)], 1))
    P = np.concatenate(P); uv = np.stack([np.tile(u / (2 * np.pi), 4), np.repeat([0.1, 0.9, 0.9, 0.1], nu)], 1)
    for k in range(4):
        k2 = (k + 1) % 4
        for i in range(nu):
            a, b = k * nu + i, k * nu + (i + 1) % nu; c, d = k2 * nu + i, k2 * nu + (i + 1) % nu
            F += [[a, b, c], [b, d, c]]
    return P, uv, np.array(F)


def rot(axis, deg):
    a = np.radians(deg); c, s = np.cos(a), np.sin(a); x, y, z = axis
    return np.array([[c + x * x * (1 - c), x * y * (1 - c) - z * s, x * z * (1 - c) + y * s],
                     [y * x * (1 - c) + z * s, c + y * y * (1 - c), y * z * (1 - c) - x * s],
                     [z * x * (1 - c) - y * s, z * y * (1 - c) + x * s, c + z * z * (1 - c)]])


def bone_w(n, name):
    W = np.zeros((n, B.NB)); W[:, bi[name]] = 1; return W


parts = {}   # 그림 이름 → [점, uv, 삼각형, 무게]
def add(tex, P, uv, F, W):
    parts.setdefault(tex, []).append((P, uv, F, W))


# 1) 토끼 귀: 머리카락 꼭대기 위에 세움(머리 뼈에 딱 붙음)
hair = next(m for m in M['meshes'] if m['name'] == 'hair'); HP = np.array(hair['pos'], float).reshape(-1, 3)
EL, EW, ET, EX = E('EL', 1.0), E('EW', 0.24), E('ET', 0.06), E('EX', 0.38)
for sx in ((1, -1) if E('EARS', 1) else ()):   # EARS=0: 귀 뺌(K 의상 15 스튜어디스 소품에도 씀)
    near = HP[(np.abs(HP[:, 0] - sx * EX) < 0.12) & (np.abs(HP[:, 2] - E('EZ', 0.25)) < 0.3)]
    base = np.array([sx * EX, near[:, 1].max() - 0.12, E('EZ', 0.25)])
    R = rot((0, 0, 1), -sx * E('ETILT', 10)) @ rot((1, 0, 0), -E('EBACK', 8))
    c = base + R @ np.array([0, EL, 0])
    X, uv, F = ellipsoid(c, EW, EL, ET, R); add(EARTEX, X, uv, F, bone_w(len(X), 'head'))
    X, uv, F = ellipsoid(c + R @ np.array([0, -0.05, ET * 0.75]), EW * 0.62, EL * 0.8, ET * 0.4, R); add('bunny_pink.jpg', X, uv, F, bone_w(len(X), 'head'))

# 2) 흰 목깃 + 검은 나비넥타이: 목 단면(몸 점)에서 타원을 재서 감싼다
CY, CH = E('CY', 6.05), E('CH', 0.22)
nk = B.P[(np.abs(B.P[:, 1] - CY) < 0.08) & (np.abs(B.P[:, 0]) < 0.9) & (np.abs(B.P[:, 2]) < 1.2)]
cx, cz = 0.0, (nk[:, 2].max() + nk[:, 2].min()) / 2; rx = np.abs(nk[:, 0]).max() + E('COFF', 0.05); rz = (nk[:, 2].max() - nk[:, 2].min()) / 2 + E('COFF', 0.05)
if E('COLLAR', 1): X, uv, F = ring(cx, cz, rx, rz, CY - CH / 2, CY + CH / 2); W = near_weights(B, X, ~B.isarm, 6); add(os.environ.get('COLLARTEX', 'bunny_white.jpg'), X, uv, F, W)   # COLLARTEX: 목깃(스카프) 그림. COLLAR=0: 목깃 뺌(2026-12-07 사용자)
fz = cz + rz * 1.05; bc = np.array([E('BOWX', 0), CY - 0.02, fz + 0.04 - E('BOWBK', 0)])   # BOWX·BOWBK: 리본을 옆으로(스카프 옆 매듭)
for sx in ((1, -1) if E('BOW', 1) else ()):
    X, uv, F = ellipsoid(bc + np.array([sx * 0.16, 0, 0]), 0.15, 0.1, 0.04, rot((0, 0, 1), sx * 8))
    add(BOWTEX, X, uv, F, near_weights(B, X, ~B.isarm, 6))
for ang in ((E('ST1', 55), E('ST2', -25)) if E('SCTAIL', 0) else ()):   # SCTAIL=1: 매듭에서 옆으로 펼쳐진 스카프 끝자락 2개(각도 ST1·ST2, 길이 STL)
    R_ = rot((0, 0, 1), (90 - ang) * (1 if bc[0] >= 0 else -1)) @ rot((0, 1, 0), -15 * (1 if bc[0] >= 0 else -1)); L_ = E('STL', 0.42)
    X, uv, F = ellipsoid(bc + R_ @ np.array([0, L_ * 0.55, 0]) * np.array([1, 1, 1]) + np.array([0, 0, 0.02]), 0.11, L_ * 0.6, 0.025, R_)
    add(BOWTEX, X, uv, F, near_weights(B, X, ~B.isarm, 6))
if E('BOW', 1): X, uv, F = ellipsoid(bc + np.array([0, 0, 0.02]), 0.05, 0.065, 0.045, np.eye(3)); add(BOWTEX, X, uv, F, near_weights(B, X, ~B.isarm, 6))

# 2b) 꼬리(TAIL=1, K 의상 15): 엉덩이 위 가운데 뒤에 솜뭉치(울퉁불퉁한 공), 골반 뼈에 붙음
if E('TAIL', 0):
    TY = E('TY', 1.3); bk = B.P[(np.abs(B.P[:, 0]) < 0.15) & (np.abs(B.P[:, 1] - TY) < 0.08) & ~B.isarm]
    c = np.array([0, TY, bk[:, 2].min() - E('TR', 0.28) * 0.6]); X, uv, F = ellipsoid(c, 1, 1, 1, np.eye(3), 32, 20)
    d = X - c; rng = np.random.default_rng(3); bump = 1 + 0.12 * np.sin(d[:, 0] * 23 + 1) * np.sin(d[:, 1] * 19) * np.sin(d[:, 2] * 21 + 2) + 0.05 * rng.standard_normal(len(X))
    X = c + d * (E('TR', 0.28) * bump)[:, None]
    W = np.zeros((len(X), B.NB)); W[:, bi['pelvis']] = 1; add('bunny_white.jpg', X, uv, F, W)

# 2c) 필박스 모자(HAT=1, K 의상 15 스튜어디스): 머리카락 꼭대기 앞쪽에 낮은 원통 + 윗면, HTILT도 뒤로 기울임, 머리 뼈
if E('HAT', 0):
    hair_ = next(m for m in M['meshes'] if m['name'] == 'hair'); HP_ = np.array(hair_['pos'], float).reshape(-1, 3)
    HZ_ = E('HATZ', 0.35); top = HP_[(np.abs(HP_[:, 0]) < 0.2) & (np.abs(HP_[:, 2] - HZ_) < 0.2), 1].max()
    HR, HH = E('HATR', 0.55), E('HATH', 0.32); c0 = np.array([E('HATX', 0.15), top - E('HATSINK', 0.12), HZ_])
    X, uv, F = ring(0, 0, HR, HR * 0.92, 0, HH, 40, 0.0)
    nu_ = 40; u_ = np.linspace(0, 2 * np.pi, nu_, endpoint=False)
    cap = np.vstack([np.stack([HR * np.sin(u_), np.full(nu_, HH), HR * 0.92 * np.cos(u_)], 1), [[0, HH, 0]]])
    k0 = len(X); X = np.vstack([X, cap]); uv = np.vstack([uv, np.full((nu_ + 1, 2), 0.5)])
    F = np.vstack([F, [[k0 + i, k0 + (i + 1) % nu_, k0 + nu_] for i in range(nu_)]])
    R = rot((0, 0, 1), -E('HROLL', 8)) @ rot((1, 0, 0), -E('HTILT', 12)); X = X @ R.T + c0
    add(os.environ.get('HATTEX', 'hat.jpg'), X, uv, F, bone_w(len(X), 'head'))

# 2d) 뒷머리 리본(HRIB=1, K 의상 15 승무원 헤어 리본): 뒤통수 머리카락 겉에 나비 모양 리본 + 매듭, 머리 뼈, 그림 HRIBTEX
if E('HRIB', 0):
    hair_ = next(m for m in M['meshes'] if m['name'] == 'hair'); HP_ = np.array(hair_['pos'], float).reshape(-1, 3)
    ry = E('HRY', 7.3); bz = HP_[(np.abs(HP_[:, 0]) < 0.15) & (np.abs(HP_[:, 1] - ry) < 0.12), 2].min() - 0.06
    rc = np.array([0, ry, bz])
    for sx in (1, -1):
        X, uv, F = ellipsoid(rc + np.array([sx * 0.2, 0, -0.03]), 0.2, 0.13, 0.05, rot((0, 0, 1), sx * 10))
        add(os.environ.get('HRIBTEX', 'ribbon.jpg'), X, uv, F, bone_w(len(X), 'head'))
    X, uv, F = ellipsoid(rc + np.array([0, 0, -0.06]), 0.07, 0.09, 0.06, np.eye(3)); add(os.environ.get('HRIBTEX', 'ribbon.jpg'), X, uv, F, bone_w(len(X), 'head'))

# 2e) 머리 핀(HPIN=1, 승무원 올림머리 핀): 뒤통수 위에서 위·뒤로 솟은 가는 막대 + 끝 구슬, 머리 뼈
if E('HPIN', 0):
    hair_ = next(m for m in M['meshes'] if m['name'] == 'hair'); HP_ = np.array(hair_['pos'], float).reshape(-1, 3)
    py_ = E('HPY', 7.9); sel = HP_[(np.abs(HP_[:, 0] - E('HPX', 0.25)) < 0.15) & (np.abs(HP_[:, 1] - py_) < 0.12)]
    p0 = np.array([E('HPX', 0.25), py_, sel[:, 2].min() + 0.05]); R = rot((0, 0, 1), -E('HPROLL', 25)) @ rot((1, 0, 0), -E('HPBACK', 35))
    L_ = E('HPL', 0.9); X, uv, F = ellipsoid(p0 + R @ np.array([0, L_ / 2, 0]), 0.035, L_ / 2, 0.035, R, 12, 10)
    add(os.environ.get('HPINTEX', 'pin.jpg'), X, uv, F, bone_w(len(X), 'head'))
    X, uv, F = ellipsoid(p0 + R @ np.array([0, L_, 0]), 0.07, 0.07, 0.07, np.eye(3), 12, 8); add(os.environ.get('HPINTEX', 'pin.jpg'), X, uv, F, bone_w(len(X), 'head'))

# 2f) 가슴 배지(BADGE=1): 왼쪽 가슴 겉옷(BADGEMESH) 위 작은 금색 날개 모양(납작한 타원 2개)
if E('BADGE', 0):
    jm = next(m for m in O['meshes'] if m['name'] == os.environ.get('BADGEMESH', 'jacket')); JP = np.array(jm['pos'], float).reshape(-1, 3)
    bx, by_ = E('BGX', 0.72), E('BGY', 5.05); cand = JP[(np.abs(JP[:, 0] - bx) < 0.08) & (np.abs(JP[:, 1] - by_) < 0.08)]
    p0 = np.array([bx, by_, cand[:, 2].max() + 0.02])
    for sx in (1, -1):
        X, uv, F = ellipsoid(p0 + np.array([sx * 0.1, 0.01, 0]), 0.12, 0.035, 0.015, rot((0, 0, 1), -sx * 12), 16, 8)
        add(os.environ.get('BADGETEX', 'gold.jpg'), X, uv, F, near_weights(B, X, ~B.isarm, 6))

# 3) 손목 커프스: 아래팔 뼈 → 손 뼈 사이 KY 자리에서 팔 단면을 재서 감싼 짧은 통
for s in (('l', 'r') if E('CUFFS', 1) else ()):
    a, b = BN['lowerarm_' + s], BN['hand_' + s]; ax_ = (b - a) / np.linalg.norm(b - a)
    p0 = a + (b - a) * E('KY', 0.8)
    near = B.P[(np.abs((B.P - p0) @ ax_) < 0.06) & (np.linalg.norm(B.P - p0, axis=1) < 0.6)]
    r = np.linalg.norm((near - p0) - np.outer((near - p0) @ ax_, ax_), axis=1).max() + E('KOFF', 0.04)
    X, uv, F = ring(0, 0, r, r, -E('KH', 0.28), 0, 32)
    # 띠는 y축 둘레로 만들었으니 팔 축으로 돌려 놓는다
    yv = np.array([0, 1.0, 0]); v = np.cross(yv, ax_); sn = np.linalg.norm(v); cs = yv @ ax_
    Rm = rot(v / sn, np.degrees(np.arctan2(sn, cs))) if sn > 1e-6 else np.eye(3)
    X = X @ Rm.T + p0 + ax_ * E('KH', 0.28)
    add('bunny_white.jpg', X, uv, F, near_weights(B, X, B.isarm, 6))

# 3b) 하이힐 굽(HEEL 길이 > 0): 발 뼈에 붙은 가는 굽. 발을 HA도 세우면(발끝 아래) 굽이 똑바로 서도록 쉬는 자세에서는 앞으로 기울여 둔다
#     몸 전체는 보는 쪽에서 굽 높이만큼 올려야 함(view.html lift, 발 세우기 P.foot = HA)
if E('HEEL', 0) > 0:
    t = np.radians(E('HA', 40)); dr = np.array([0, -np.cos(t), np.sin(t)])
    for s, sx in (('l', 1), ('r', -1)):
        Lf = B.P[(B.P[:, 0] * sx > 0.8) & (B.P[:, 1] < -6.8)]
        hl = Lf[Lf[:, 2] < Lf[:, 2].min() + 0.25]; hb = hl[hl[:, 1].argmin()].copy(); hb[2] += E('HZ', 0.08); hb[1] -= 0.02
        nu, nv = 16, 8; u = np.linspace(0, 2 * np.pi, nu, endpoint=False); X, uv, F = [], [], []
        e1 = np.array([1.0, 0, 0]); e2 = np.cross(dr, e1)
        for j in range(nv + 1):
            tt = j / nv; r = E('HR0', 0.1) * (1 - tt) + E('HR1', 0.035) * tt
            c = hb + dr * E('HEEL', 1.05) * tt
            for i in range(nu):
                X.append(c + r * (np.cos(u[i]) * e1 + np.sin(u[i]) * e2)); uv.append([i / nu, tt])
        for j in range(nv):
            for i in range(nu):
                a_, b_ = j * nu + i, j * nu + (i + 1) % nu; F += [[a_, a_ + nu, b_], [b_, a_ + nu, b_ + nu]]
        X = np.array(X); tip = len(X); X = np.vstack([X, hb + dr * E('HEEL', 1.05)]); uv.append([0.5, 1])
        F += [[nv * nu + i, tip, nv * nu + (i + 1) % nu] for i in range(nu)]
        add(os.environ.get('HEELTEX', 'shoes_01.jpg'), X, np.array(uv), np.array(F), bone_w(len(X), 'foot_' + s))

# 3c) 구두 껍데기(SHOEHULL=1): 발 점들의 볼록 껍질로 만들어 발가락 윤곽이 안 보이게. 윗선(뒤 SHB, 앞 SHF) 위 삼각형은 버림
if E('SHOEHULL', 0):
    from scipy.spatial import ConvexHull
    O['meshes'] = [m for m in O['meshes'] if m['name'] != 'shoes']
    for sx in (1, -1):
        idx = np.nonzero((B.P[:, 0] * sx > 0.6) & (B.P[:, 1] < -6.9))[0]; Q = B.P[idx]
        h = ConvexHull(Q); V = Q[np.unique(h.simplices)]; remap = {v: i for i, v in enumerate(np.unique(h.simplices))}
        Fh = np.vectorize(remap.get)(h.simplices)
        c = V.mean(0); Fh = np.array([f if np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]]) @ (V[f].mean(0) - c) > 0 else f[::-1] for f in Fh])
        for it in range(int(E('SHSUB', 3))):   # 잘게 나누기(뼈 무게·윗선 자르기가 고와지게)
            ed = {}; NF = []; V = list(V)
            def mid(a_, b_):
                k = (min(a_, b_), max(a_, b_))
                if k not in ed: V.append((V[a_] + V[b_]) / 2); ed[k] = len(V) - 1
                return ed[k]
            for f in Fh:
                ab, bc, ca = mid(f[0], f[1]), mid(f[1], f[2]), mid(f[2], f[0]); NF += [[f[0], ab, ca], [ab, f[1], bc], [ca, bc, f[2]], [ab, bc, ca]]
            V = np.array(V); Fh = np.array(NF)
        d = V - c; d[:, 1] *= 0.3; V = V + d / (np.linalg.norm(d, axis=1)[:, None] + 1e-9) * E('SHOFF', 0.03)
        cen = V[Fh].mean(1); yt = E('SHB', -7.25) + (E('SHF', -7.75) - E('SHB', -7.25)) * np.clip((cen[:, 2] - 0.3) / 1.2, 0, 1)
        yt = np.where(cen[:, 2] > E('VZ', 1.15), 99, yt)   # 앞코(발가락 쪽)는 다 덮음
        Fh = Fh[cen[:, 1] < yt]
        add(os.environ.get('HEELTEX', 'shoes_01.jpg'), V, np.stack([V[:, 0] * 0.3 % 1, V[:, 2] * 0.3 % 1], 1), Fh, near_weights(B, V, ~B.isarm, 6))

# 4) 망사 uv 다시 펴기(NETUV=1): 몸 uv는 허벅지·종아리 칸 크기가 제각각이라, 다리마다 둘레 각도(u)·높이(v)로 편다
for m in O['meshes'] if E('NETUV', 0) else []:
    if m['name'] != 'tights': continue
    P = np.array(m['pos'], float).reshape(-1, 3); F = np.array(m['idx']).reshape(-1, 3); sd = np.sign(P[:, 0]) + (P[:, 0] == 0)
    xc = np.zeros(len(P)); zc = np.zeros(len(P))
    for s_ in (1, -1):
        k = sd == s_; yb = np.round(P[k, 1] / 0.25)
        ub = np.unique(yb); ys = ub * 0.25
        mx = np.array([P[k, 0][yb == b_].mean() for b_ in ub]); mz = np.array([P[k, 2][yb == b_].mean() for b_ in ub])
        ker = np.ones(5) / 5; mx = np.convolve(np.pad(mx, 2, 'edge'), ker, 'valid'); mz = np.convolve(np.pad(mz, 2, 'edge'), ker, 'valid')
        xc[k] = np.interp(P[k, 1], ys, mx); zc[k] = np.interp(P[k, 1], ys, mz)   # 높이 따라 매끈한 다리 중심(층마다 끊기면 망사 줄이 튐)
    ang = np.arctan2(P[:, 0] - xc, P[:, 2] - zc) * sd   # 앞 가운데 0, 뒤에서 이음
    u = (ang / (2 * np.pi)) % 1.0; v = (P[:, 1] - E('NVY0', -8.2)) / E('NVL', 10.0)
    pos = list(P); uvl = [[a, b] for a, b in zip(u, v)]; Fn = F.copy()
    for t, f in enumerate(F):   # 이음매를 건너는 삼각형은 점을 복사해 u+1로
        if u[f].max() - u[f].min() > 0.5:
            for j, vi in enumerate(f):
                if u[vi] < 0.5:
                    pos.append(P[vi]); uvl.append([u[vi] + 1, v[vi]]); Fn[t, j] = len(pos) - 1
    sw = np.array(m['skinWeight']).reshape(len(P), -1); si = np.array(m['skinIndex']).reshape(len(P), -1)
    src = []
    for t, f in enumerate(F):
        for j, vi in enumerate(f):
            if Fn[t, j] >= len(P): src.append((Fn[t, j], vi))
    src = dict(src); order = [src[i] for i in range(len(P), len(pos))]
    m['pos'] = np.round(np.array(pos), 4).tolist(); m['uv'] = np.round(np.array(uvl) / [2, 1], 4).tolist(); m['idx'] = Fn.ravel().tolist()
    m['skinIndex'] = np.concatenate([si, si[order]]).ravel().tolist(); m['skinWeight'] = np.concatenate([sw, sw[order]]).ravel().tolist()
    if 'n' in m: n_ = np.array(m['n']).reshape(len(P), 3); m['n'] = np.concatenate([n_, n_[order]]).ravel().tolist()
    if 'col' in m: c_ = np.array(m['col']); m['col'] = np.concatenate([c_, c_[order]]).tolist()

# 5) 구두 매끈하게(SHOESM 번): 발가락 모양이 드러나지 않게 다듬고 그만큼 바깥으로
for m in O['meshes'] if E('SHOESM', 0) else []:
    if m['name'] != 'shoes': continue
    P = np.array(m['pos'], float).reshape(-1, 3); F = np.array(m['idx']).reshape(-1, 3)
    key = np.unique(np.round(P, 4), axis=0, return_inverse=True)[1].ravel(); G = np.zeros((key.max() + 1, 3)); cnt = np.zeros(key.max() + 1)
    np.add.at(G, key, P); np.add.at(cnt, key, 1); G /= cnt[:, None]; Fg = key[F]
    e = np.concatenate([Fg[:, [0, 1]], Fg[:, [1, 2]], Fg[:, [2, 0]]]); e = np.concatenate([e, e[:, ::-1]])
    deg = np.bincount(e[:, 0], minlength=len(G)); top = G[:, 1] > G[:, 1].max() - 0.06   # 윗선은 고정
    G0 = G.copy()
    for it in range(int(E('SHOESM', 0))):
        A = np.zeros_like(G); np.add.at(A, e[:, 0], G[e[:, 1]]); Gn = A / deg[:, None]
        G = np.where(top[:, None], G0, G + 0.6 * (Gn - G))
    d = G - G0; c = G0.mean(0)
    out_ = (G0 - c); out_[:, 1] = 0; out_ /= np.linalg.norm(out_, axis=1)[:, None] + 1e-9
    shrink = np.maximum(0, -(d * out_).sum(1))   # 안으로 줄어든 만큼 다시 밀어 냄
    G = G + out_ * (shrink + E('SHOEPAD', 0.02))[:, None] * (~top)[:, None]
    m['pos'] = np.round(G[key], 4).tolist()
    m.pop('n', None)

for tex, L in parts.items():
    P = np.concatenate([l[0] for l in L]); UV = np.concatenate([l[1] for l in L]); W = np.concatenate([l[3] for l in L])
    Fs, o = [], 0
    for l in L: Fs.append(l[2] + o); o += len(l[0])
    O['meshes'].append(mesh_json('bunny_' + tex.split('.')[0].replace('bunny_', ''), P, UV, np.concatenate(Fs), W, B.NB, tex, {'rough': 0.45, 'double': True}))
json.dump(O, open(DST, 'w'), separators=(',', ':'))
print('meshes', [m['name'] for m in O['meshes']], 'size', os.path.getsize(DST))
