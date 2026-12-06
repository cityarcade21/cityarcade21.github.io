# 오프숄더 니트 (2026-12-04): 어깨선 아래로 내려온 넓은 목(어깨·쇄골이 드러남), 손등까지 오는 넉넉한 긴 소매,
# 엉덩이 아래까지 오는 니트 미니 원피스 길이. 목둘레·밑단·소매끝은 가로 골지 단.
# python3 offknit.py 기본몸.json 출력.json
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from garment import Body, grid_mesh, hide_faces, runs, mesh_json, torso_tube, sleeve, skirt_weights, near_weights, combine

SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, d: float(os.environ.get(k, d))
HEM = E('HEM', -0.75); OFF = E('OFF', 0.16); NECK = E('NECKY', 4.70); SL0 = E('SL0', 0.24)
M = json.load(open(SRC)); B = Body(M)
trunk = ~B.isarm & ~B.ishead

# 몸통: 윗선은 거의 수평(앞 가운데만 살짝 내려감)
T = torso_tube(B, lambda p: NECK - 0.06 * np.exp(-(p / 0.5) ** 2), HEM, OFF, FLARE=0.02, C=64, R=40, top=NECK + 0.1, hem_ease=0.1, hang_from=E('HANGY', 4.2), hang=E('HANG', 0.975))
X = T['X']; R_, C_ = X.shape[:2]
band = np.clip(1 - np.abs(T['Y'] - T['ytop'][None, :]) / 0.32, 0, 1)        # 목둘레 골지 단: 살짝 두툼하게
nrm = np.stack([np.sin(T['th']), np.zeros(C_), np.cos(T['th'])], 1)
X = X + (0.03 * band)[:, :, None] * nrm[None]
U = np.tile(np.arange(C_) / C_, (R_, 1)); V = 0.02 + 0.76 * T['s'][:, None] * np.ones((1, C_))
p0, u0, f0 = grid_mesh(X, U, V)
parts = [(p0, u0, f0, np.ones(len(p0)))]

# 소매: 어깨 아래에서 시작해 손목까지, 아래팔 쪽으로 넉넉하게 부풀고 손목에서 조임
off = lambda t: 0.10 + 0.16 * np.clip((t - 0.3) / 1.0, 0, 1) - 0.2 * np.clip((t - 1.8) / 0.2, 0, 1)
arm_in = np.zeros(len(B.P), bool)
for sd in ('l', 'r'):
    Xs, ts, ins = sleeve(B, sd, SL0, 2.0, off, CS=28, RS=26); arm_in |= ins
    RS, CS = Xs.shape[:2]
    Us = np.tile(np.arange(CS) / CS, (RS, 1)); Vs = np.tile(np.linspace(0.80, 0.98, RS)[:, None], (1, CS))
    p, u, f = grid_mesh(Xs, Us, Vs); parts.append((p, u, f, np.ones(len(p))))
pos, uv, F, col, spans = combine(parts)
nt = spans[0][1]; sl = np.zeros(len(pos), bool); sl[nt:] = True

W = near_weights(B, pos, trunk)
W[sl] = near_weights(B, pos[sl], B.isarm)
W = skirt_weights(B, pos, W, keep=sl)

pit = (np.abs(B.P[:, 0]) > 0.95) & (np.abs(B.P[:, 0]) < 2.15) & (B.P[:, 1] > 4.2) & (B.P[:, 1] < NECK - 0.15)
hid = set(hide_faces(B, pos[:nt], F[:len(f0)], inside=T['inside'], margin_ring=False).tolist())
hid |= set(np.nonzero((pit | arm_in)[B.F].all(1))[0].tolist())
hid = sorted(hid)
print('offknit verts', len(pos), 'tris', len(F), 'hidden body faces', len(hid))
mesh = mesh_json('offknit', pos, uv, F, W, B.NB, 'offknit_01.jpg', {'double': True, 'rough': 0.95}, nsmooth=3)
json.dump({'shape': 'offknit', 'meshes': [mesh], 'hide': runs(hid)}, open(DST, 'w'), separators=(',', ':'))
print('size', os.path.getsize(DST))
