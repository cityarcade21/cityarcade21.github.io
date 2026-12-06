# 셔츠 원피스 (2026-12-04): 큰 남자 셔츠를 원피스처럼. 어깨가 떨어지는 넉넉한 품, 윗단추 두 개 풀린 V,
# 접힌 셔츠 깃, 팔꿈치까지 걷어 올린 소매, 옆이 올라간 둥근 밑단(허벅지 중간). 단추·앞여밈은 그림으로.
# python3 shirt.py 기본몸.json 출력.json
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from garment import (Body, grid_mesh, hide_faces, runs, mesh_json, torso_tube, sleeve, skirt_weights, near_weights,
                     combine, shoulder_section)

SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, d: float(os.environ.get(k, d))
HEM = E('HEM', -1.35); SIDE = E('SIDE', 0.55); OFF = E('OFF', 0.16); NECK = E('NECK', 6.2); YV = E('YV', 4.85); VK = E('VK', 0.55)
M = json.load(open(SRC)); B = Body(M)
trunk = ~B.isarm & ~B.ishead

ytop = lambda p: min(NECK, YV + np.sin(min(p, np.pi / 2)) * 1.0 / VK) if p < np.pi / 2 else NECK
hem = lambda p: HEM + SIDE * np.sin(p) ** 4                       # 옆이 올라간 둥근 셔츠 밑단
T = torso_tube(B, ytop, HEM, OFF, FLARE=0.02, C=64, R=46, top=NECK + 0.1, hem_ease=0.06, hang_from=E('HANGY', 4.0),
               hang=E('HANG', 0.985), sec=shoulder_section(B, 1.6), hem_of_phi=hem, top_smooth=(4.9, int(E('TSM', 40))))
X = T['X']; R_, C_ = X.shape[:2]; th, phi = T['th'], T['phi']
U = np.tile(np.arange(C_) / C_, (R_, 1)); V = 0.02 + 0.76 * T['s'][:, None] * np.ones((1, C_))
p0, u0, f0 = grid_mesh(X, U, V)
parts = [(p0, u0, f0, np.ones(len(p0)))]

# 깃: 몸통 윗선을 따라 목 뒤로 돌아가는 띠. 안쪽은 살짝 서고(밴드) 바깥은 어깨·가슴 위로 접혀 내려온다
cs = [c for c in list(range(C_ // 2 + 4, C_)) + list(range(0, C_ // 2 - 3)) if phi[c] > 0.3]
top = X[0, cs]; rad = np.stack([np.sin(th[cs]), np.zeros(len(cs)), np.cos(th[cs])], 1)
front = np.exp(-(phi[cs] / 0.8) ** 2)                            # 앞쪽 깃 끝은 더 길게(뾰족한 깃)
r1 = top + rad * 0.03 + [0, 0.13, 0]
r2 = top + rad * (E('CW', 0.11) + 0.1 * front[:, None]) - np.array([0, 1, 0]) * (E('CD', 0.24) + 0.3 * front)[:, None]   # 목 가까이 접혀 내려옴, 앞 깃 끝은 길고 뾰족하게
Xc = np.stack([top, r1, r2]); n = len(cs)
Uc = np.tile(np.linspace(0, 1, n), (3, 1)); Vc = np.tile(np.array([0.988, 0.99, 0.995])[:, None], (1, n))
pc, uc, fc = grid_mesh(Xc, Uc, Vc, closed_u=False)
parts.append((pc, uc, fc, np.full(len(pc), 0.94)))

# 소매: 떨어진 어깨에서 팔꿈치 위까지, 끝은 두 번 걷어 올린 두툼한 단
SL1 = E('SL1', 1.0)   # 2026-12-06 남자 셔츠: 소매 끝(1 팔꿈치, 2 손목). 끝 단은 SL1-0.07에 두툼하게
off = lambda t: E('SLO', 0.14) + 0.04 * t + 0.07 * np.exp(-((t - (SL1 - 0.07)) / 0.06) ** 2)
arm_in = np.zeros(len(B.P), bool)
for sd in ('l', 'r'):
    Xs, ts, ins = sleeve(B, sd, -0.04, SL1, off, CS=28, RS=int(22 * max(1, SL1))); arm_in |= ins
    RS, CS = Xs.shape[:2]
    Us = np.tile(np.arange(CS) / CS, (RS, 1)); Vs = np.tile(np.linspace(0.80, 0.98, RS)[:, None], (1, CS))
    p, u, f = grid_mesh(Xs, Us, Vs)
    cl = np.ones((RS, CS + 1)); cl[ts > SL1 - 0.14] = 0.9
    parts.append((p, u, f, cl.ravel()))
pos, uv, F, col, spans = combine(parts)
nt = spans[0][1]; nc = spans[1][1]; sl = np.zeros(len(pos), bool); sl[nc:] = True

W = near_weights(B, pos, trunk)
W[sl] = near_weights(B, pos[sl], B.isarm | (B.bonew(('clavicle',)) > 0.3), k=6)
sh = (np.abs(pos[:, 0]) > 1.0) & (pos[:, 1] > 4.5) & ~sl          # 떨어진 어깨: 팔 살까지 따라감
W[sh] = near_weights(B, pos[sh], np.ones(len(B.P), bool))
W = skirt_weights(B, pos, W, keep=sl)

pit = (np.abs(B.P[:, 0]) > 0.95) & (np.abs(B.P[:, 0]) < 2.15) & (B.P[:, 1] > 4.4) & (B.P[:, 1] < 5.4)
inside = T['inside'] & (np.abs(B.P[:, 0]) < 1.55)
hid = set(hide_faces(B, pos[:nt], F[:len(f0)], inside=inside, margin_ring=False).tolist())
hid |= set(np.nonzero((pit | arm_in)[B.F].all(1))[0].tolist())
hid = sorted(hid)
print('shirt verts', len(pos), 'tris', len(F), 'hidden body faces', len(hid))
NAME = os.environ.get('NAME', 'shirt')
mesh = mesh_json(NAME, pos, uv, F, W, B.NB, NAME + '_01.jpg', {'double': True, 'rough': 0.9, 'col': np.round(col, 2).tolist()}, nsmooth=3)
json.dump({'shape': NAME, 'meshes': [mesh], 'hide': runs(hid)}, open(DST, 'w'), separators=(',', ':'))
print('size', os.path.getsize(DST))
