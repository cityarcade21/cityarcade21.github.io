# 맨투맨 (2026-12-26 유진8, 사용자 사진 'CHICAGO USA' 초록 맨투맨): 후드티(hoodie.py)에서 모자·끈을 뺀 넉넉한 둥근 목 맨투맨.
# HEM=<밑단 높이> GRID=<저장.npz> python3 sweat.py 기본몸.json 출력.json   (GRID는 글자 그림을 앞에서 본 대로 놓는 데 씀 → tex_sweat.py)
# 그림 자리: 몸판 v 0.02~0.70(위→아래, u 0.5 = 앞 가운데) · 소매 v 0.86~0.96
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from garment import (Body, grid_mesh, hide_faces, runs, mesh_json, torso_tube, sleeve, skirt_weights, near_weights,
                     combine, shoulder_section)

SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, d: float(os.environ.get(k, d))
HEM = E('HEM', 0.02); OFF = E('OFF', 0.09); NECK = E('NECK', 6.2); FDROP = E('FDROP', 0.3); RIB = E('RIB', 0.28)
M = json.load(open(SRC)); B = Body(M)
trunk = ~B.isarm & ~B.ishead

ytop = lambda p: NECK - FDROP * np.exp(-(p / E('FW', 1.15)) ** E('FP', 4))   # 둥근 목선(바닥이 넓은 U)
rib = lambda Y, p: -0.035 * np.clip((HEM + RIB - Y) / RIB, 0, 1)   # 밑단 시보리가 살짝 조여 천이 그 위로 부풂
T = torso_tube(B, ytop, HEM, OFF, FLARE=0.0, C=int(E('KC', 64)), R=int(E('KR', 48)), top=NECK + 0.1, hem_ease=0.1, hang_from=4.2, hang=0.94,
               sec=shoulder_section(B, 1.6), top_smooth=(4.9, 40), extra_r=rib)
X = T['X']; R_, C_ = X.shape[:2]; th, phi, Y = T['th'], T['phi'], T['Y']
# 가슴 아래는 몸 굴곡(허리 들어감·배·골반)을 따라 물결지지 않게: 높이-반지름 곡선의 위 볼록 껍질로 곧게 떨어뜨림
def upper_hull(y, r):
    o = np.argsort(y); y, r = y[o], r[o]; H = []
    for p in zip(y, r):
        while len(H) >= 2 and (H[-1][0] - H[-2][0]) * (p[1] - H[-2][1]) - (H[-1][1] - H[-2][1]) * (p[0] - H[-2][0]) >= 0: H.pop()
        H.append(p)
    H = np.array(H); return np.interp(y, H[:, 0], H[:, 1])[np.argsort(o)]
HY = E('HULLY', 4.3); ribr = lambda yy: 0.035 * np.clip((HEM + RIB - yy) / RIB, 0, 1)
zc = np.median(T['cz'][T['ys'] < HY])                              # 고정 축(몸 중심이 높이마다 흔들리는 것까지 물결이 되지 않게)
for c in range(C_):
    a = np.arctan2(X[:, c, 0], X[:, c, 2] - zc); r = np.hypot(X[:, c, 0], X[:, c, 2] - zc) + ribr(Y[:, c])
    m = Y[:, c] < HY
    if m.sum() > 3:
        k = E('HK', 0.2) - E('HKS', 0.12) * np.sin(phi[c]) ** 2                    # 앞뒤는 많이, 옆은 덜 펴서 통짜가 되지 않게
        rn = r.copy(); rn[m] = r[m] + k * (np.maximum(upper_hull(Y[m, c], r[m]), r[m]) - r[m]); rn -= ribr(Y[:, c])
        X[:, c, 0] = np.sin(a) * rn; X[:, c, 2] = zc + np.cos(a) * rn
# 허리 밴딩(2026-12-26 사용자 "하의없이 허리에서 밴딩되어 몸에 붙게"): WB=밴드 가운데 높이(0이면 없음). 밴드는 몸에 바짝, 위는 BLU만큼 부풀고 아래는 몸에서 LOW만큼
WB = E('WB', 0)
if WB:
    from garment import hull_radius, smooth_rows
    WH, BLU, LOW, BG = E('WH', 0.16), E('BLU', 0.2), E('LOW', 0.06), E('BG', 0.035); sm = lambda x: x * x * (3 - 2 * x)
    ys_ = np.linspace(HEM, 4.6, 90); HR = np.zeros((90, C_))
    for i, y in enumerate(ys_): HR[i] = hull_radius(B.section(y), np.array([0, np.interp(y, T['ys'], T['cz'])]), th)
    k5 = np.ones(7) / 7; HR = np.stack([np.convolve(np.pad(HR[:, c], 3, mode='edge'), k5, 'valid') for c in range(C_)], 1)
    for r in range(R_):
        for c in range(C_):
            y = X[r, c, 1]
            if y > 4.4: continue
            z = np.interp(y, T['ys'], T['cz']); h = np.interp(y, ys_, HR[:, c]); d = np.array([X[r, c, 0], X[r, c, 2] - z]); r0 = np.hypot(*d)
            rip = np.cos(E('PLK', 26) * th[c])                                    # 밴드 위아래 잔주름
            if y > WB + WH: t = sm(np.clip((y - WB - WH) / E('BUP', 0.5), 0, 1)); g = BG + (BLU - BG) * t; rip *= E('PL', .022) * np.exp(-((y - WB - WH - .15) / .22) ** 2)
            elif y < WB - WH: t = sm(np.clip((WB - WH - y) / 0.5, 0, 1)); g = BG + (LOW - BG) * t; rip *= E('PL', .022) * .7 * np.exp(-((y - WB + WH + .13) / .2) ** 2)
            else: g = BG; rip = 0
            u_ = sm(np.clip((4.4 - y) / 0.9, 0, 1)); rt = (h + g) * u_ + r0 * (1 - u_) + rip
            X[r, c, 0] = d[0] * rt / r0; X[r, c, 2] = z + d[1] * rt / r0
# 목둘레: 윗선 가까운 줄은 통을 목 굵기로 줄여 목에 붙인다(목 옆 틈으로 뒤가 비치지 않게)
from garment import hull_radius
NH = E('NHUG', 0.55); NG = E('NGAP', 0.07)
for r in range(R_):
    for c in range(C_):
        y = X[r, c, 1]; a = np.clip(1 - (Y[0, c] - y) / NH, 0, 1); a = a * a * (3 - 2 * a)
        if a <= 0: continue
        q = B.section(y); q = q[np.abs(q[:, 0]) < 1.25] if len(q) else q
        if len(q) < 8: continue
        z = np.interp(y, T['ys'], T['cz']); rt = hull_radius(q, np.array([0, z]), np.array([th[c]]))[0] + NG
        d = np.array([X[r, c, 0], X[r, c, 2] - z]); r0 = np.hypot(*d)
        if r0 > rt: k = ((1 - a) * r0 + a * rt) / r0; X[r, c, 0] = d[0] * k; X[r, c, 2] = z + d[1] * k
for _ in range(int(E('NSM', 3))): X[1:10] = (X[1:10] * 2 + X[:9] + X[2:11]) / 4
U = np.tile(np.arange(C_) / C_, (R_, 1)); V = 0.02 + 0.68 * T['s'][:, None] * np.ones((1, C_))
p0, u0, f0 = grid_mesh(X, U, V)
parts = [(p0, u0, f0, np.ones(len(p0)))]
if os.environ.get('GRID'): np.savez(os.environ['GRID'], X=X, V=V)
# 그림 자리용: 앞 가운데 높이별 v
cf = C_ // 2
for y in (HEM + RIB, 0.0, 0.5, 1.0, 1.5): print('front y %.2f -> v %.3f' % (y, np.interp(-y, -Y[:, cf], V[:, cf])))

# 소매: 넉넉하게 손목까지, 끝은 시보리로 좁아짐(그 위로 천이 살짝 부풂)
off = lambda t: E('SLV', 0.08) + E('SHB', 0.05) * np.clip(1 - t / 0.35, 0, 1) + 0.06 * np.clip(t, 0, 1.8) + 0.04 * np.exp(-((t - 1.72) / 0.08) ** 2) - 0.13 * np.clip((t - 1.8) / 0.06, 0, 1)
arm_in = np.zeros(len(B.P), bool)
nb = len(parts)
for sd in ('l', 'r'):
    Xs, ts, ins = sleeve(B, sd, -0.04, 1.97, off, CS=28, RS=30); arm_in |= ins
    RS, CS = Xs.shape[:2]
    p, u, f = grid_mesh(Xs, np.tile(np.arange(CS) / CS, (RS, 1)), np.tile(np.linspace(0.86, 0.96, RS)[:, None], (1, CS)))
    parts.append((p, u, f, np.ones(len(p))))
pos, uv, F, col, spans = combine(parts)
nt = spans[0][1]; sl = np.zeros(len(pos), bool); sl[spans[nb][0]:] = True

W = near_weights(B, pos, trunk)
W[sl] = near_weights(B, pos[sl], B.isarm | (B.bonew(('clavicle',)) > 0.3), k=6)
sh = (np.abs(pos[:, 0]) > 1.0) & (pos[:, 1] > 4.5) & ~sl
W[sh] = near_weights(B, pos[sh], np.ones(len(B.P), bool))
W = skirt_weights(B, pos, W, keep=sl)

pit = (np.abs(B.P[:, 0]) > 0.95) & (np.abs(B.P[:, 0]) < 2.15) & (B.P[:, 1] > 4.4) & (B.P[:, 1] < 5.4)
inside = T['inside'] & (np.abs(B.P[:, 0]) < 1.55)
hid = set(hide_faces(B, pos[:nt], F[:len(f0)], inside=inside, margin_ring=False).tolist())
hid |= set(np.nonzero((pit | arm_in)[B.F].all(1))[0].tolist())
# 목선·밑단 가까운 몸 면은 숨기지 않는다(숨긴 면 경계가 드러나 뒤가 비치지 않게)
yf = B.P[B.F][:, :, 1]; xf = np.abs(B.P[B.F][:, :, 0]).max(1)
hid -= set(np.nonzero(((yf.max(1) > NECK - FDROP - E('KNECK', 0.35)) & (xf < 1.3)) | (yf.min(1) < HEM + E('KHEM', 0.4)))[0].tolist())
hid = sorted(hid)
print('sweat verts', len(pos), 'tris', len(F), 'hidden body faces', len(hid))
mesh = mesh_json('sweat', pos, uv, F, W, B.NB, 'sweat_01.jpg', {'double': True, 'rough': 0.95, 'col': np.round(col, 2).tolist()}, nsmooth=3)
json.dump({'shape': 'sweat', 'meshes': [mesh], 'hide': runs(hid)}, open(DST, 'w'), separators=(',', ':'))
print('size', os.path.getsize(DST))
