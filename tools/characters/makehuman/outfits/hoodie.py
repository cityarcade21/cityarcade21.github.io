# ⑥ 후드티 (2026-12-04): 엉덩이만 덮는 넉넉한 오버핏 후드티(하의 없이, 2026-12-04 사용자 선택). 둥근 목선,
# 등 뒤로 눕힌 모자, 앞으로 늘어진 끈 두 개, 손목까지 오는 소매와 시보리 단. 캥거루 주머니·시보리 결은 그림으로.
# python3 hoodie.py 기본몸.json 출력.json
# 그림 자리: 몸판 v 0.02~0.70(위→아래, u 0.5 = 앞 가운데) · 모자 v 0.72~0.84 · 소매 v 0.86~0.96 · 끈 v 0.97~0.99
import json, os, sys
import numpy as np
from scipy.interpolate import CubicSpline
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from garment import (Body, grid_mesh, hide_faces, runs, mesh_json, torso_tube, sleeve, skirt_weights, near_weights,
                     combine, shoulder_section)

SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, d: float(os.environ.get(k, d))
HEM = E('HEM', 0.02); OFF = E('OFF', 0.09); NECK = E('NECK', 6.2); FDROP = E('FDROP', 0.3); RIB = E('RIB', 0.28)
HOOD = E('HOOD', 1.0)
M = json.load(open(SRC)); B = Body(M)
trunk = ~B.isarm & ~B.ishead

ytop = lambda p: NECK - FDROP * np.exp(-(p / 0.9) ** 2)            # 둥근 목선(앞만 살짝 내려감)
rib = lambda Y, p: -0.035 * np.clip((HEM + RIB - Y) / RIB, 0, 1)   # 밑단 시보리가 살짝 조여 천이 그 위로 부풂
T = torso_tube(B, ytop, HEM, OFF, FLARE=0.0, C=64, R=48, top=NECK + 0.1, hem_ease=0.1, hang_from=4.2, hang=0.94,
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
U = np.tile(np.arange(C_) / C_, (R_, 1)); V = 0.02 + 0.68 * T['s'][:, None] * np.ones((1, C_))
p0, u0, f0 = grid_mesh(X, U, V)
parts = [(p0, u0, f0, np.ones(len(p0)))]
# 그림 자리용: 앞 가운데 높이별 v
cf = C_ // 2
for y in (HEM + RIB, 0.0, 0.5, 1.0, 1.5): print('front y %.2f -> v %.3f' % (y, np.interp(-y, -Y[:, cf], V[:, cf])))

# 모자: 목선 뒤쪽 반 바퀴에서 위로 살짝 섰다가 등으로 접혀 내려와 눕는다. 앞(목 옆)으로 갈수록 작아져 목선에 붙는다
cs = [c for c in range(C_) if phi[c] > 0.42]
cs = sorted(cs, key=lambda c: (th[c] - np.pi) % (2 * np.pi) if (th[c] - np.pi) % (2 * np.pi) > np.pi else (th[c] - np.pi) % (2 * np.pi) + 2 * np.pi)
up = np.array([0, 1.0, 0])
def surf(c, d, out):   # 몸판 c 줄에서 윗선부터 d만큼 아래 점, 바깥으로 out
    yy = Y[0, c] - d; i = np.clip(np.interp(-yy, -Y[:, c], np.arange(R_)), 0, R_ - 1)
    a = int(np.floor(i)); b = min(a + 1, R_ - 1); f = i - a; p = (1 - f) * X[a, c] + f * X[b, c]
    return p + np.array([np.sin(th[c]), 0, np.cos(th[c])]) * out
rows = []
for c in cs:
    b = np.clip((phi[c] - E("HB0", 1.1)) / E("HBW", 1.6), 0, 1); b = 0.12 + 0.88 * b * b * (3 - 2 * b)   # 목 옆은 얇게 감싸고 등 쪽으로 커짐
    bd = b * (0.8 + 0.5 * np.exp(-((np.pi - phi[c]) / 0.5) ** 2)) * HOOD          # 등 가운데가 가장 깊게(모자 끝)
    rad = np.array([np.sin(th[c]), 0, np.cos(th[c])])
    P0 = X[0, c]
    ctrl = [P0, P0 + up * 0.16 * b + rad * 0.05, P0 + up * 0.2 * b + rad * (0.06 + 0.2 * b),
            surf(c, 0.4 * bd, 0.06 + 0.2 * b), surf(c, 0.9 * bd, 0.05 + 0.1 * b), surf(c, 1.25 * bd, 0.05)]
    ctrl = np.array(ctrl); t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(ctrl, axis=0), axis=1))]
    rows.append(CubicSpline(t / t[-1], ctrl, bc_type='natural')(np.linspace(0, 1, 14)))
Xh = np.stack(rows, 1)                                              # [14, n, 3]
n = len(cs)
ph, uh, fh = grid_mesh(Xh, np.tile(np.linspace(0, 1, n), (14, 1)), np.tile(np.linspace(0.72, 0.84, 14)[:, None], (1, n)), closed_u=False)
parts.append((ph, uh, fh, np.full(len(ph), 0.93)))

# 끈 두 개: 목선 앞 양옆에서 가슴 위로 늘어짐(몸판 겉을 따라감)
for sgn in (1, -1):
    c = int(np.argmin(np.abs(phi - 0.28) + 9 * (np.sign(np.sin(th)) != sgn)))
    ds = np.linspace(0.08, 1.05 + 0.08 * (sgn > 0), 12)
    cen = np.array([surf(c, d, 0.035) for d in ds]); cen[:, 2] += 0.02
    e = np.array([np.cos(th[c]), 0, -np.sin(th[c])]) * 0.042
    Xs = np.stack([cen - e, cen + e], 1)
    ps, us, fs = grid_mesh(Xs, np.tile([0.3, 0.7], (12, 1)), np.tile(np.linspace(0.97, 0.99, 12)[:, None], (1, 2)), closed_u=False)
    parts.append((ps, us, fs, np.ones(len(ps))))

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
hood = np.zeros(len(pos), bool); hood[spans[1][0]:spans[nb - 1][1]] = True

W = near_weights(B, pos, trunk)
W[sl] = near_weights(B, pos[sl], B.isarm | (B.bonew(('clavicle',)) > 0.3), k=6)
sh = (np.abs(pos[:, 0]) > 1.0) & (pos[:, 1] > 4.5) & ~sl & ~hood
W[sh] = near_weights(B, pos[sh], np.ones(len(B.P), bool))
W = skirt_weights(B, pos, W, keep=sl | hood)

pit = (np.abs(B.P[:, 0]) > 0.95) & (np.abs(B.P[:, 0]) < 2.15) & (B.P[:, 1] > 4.4) & (B.P[:, 1] < 5.4)
inside = T['inside'] & (np.abs(B.P[:, 0]) < 1.55)
hid = set(hide_faces(B, pos[:nt], F[:len(f0)], inside=inside, margin_ring=False).tolist())
hid |= set(np.nonzero((pit | arm_in)[B.F].all(1))[0].tolist())
hid = sorted(hid)
print('hoodie verts', len(pos), 'tris', len(F), 'hidden body faces', len(hid))
mesh = mesh_json('hoodie', pos, uv, F, W, B.NB, 'hoodie_01.jpg', {'double': True, 'rough': 0.95, 'col': np.round(col, 2).tolist()}, nsmooth=3)
json.dump({'shape': 'hoodie', 'meshes': [mesh], 'hide': runs(hid)}, open(DST, 'w'), separators=(',', ':'))
print('size', os.path.getsize(DST))
