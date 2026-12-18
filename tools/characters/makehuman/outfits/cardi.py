# 긴 니트 카디건 (2026-12-06 K 의상 9, 사용자 선택 새 옷 ④ "캐미솔 + 긴 니트 카디건"): 앞이 열린 무릎 길이 헐렁한 니트,
# 손등까지 오는 긴 소매. OFFSH=1이면 K 왼쪽(x+) 어깨가 흘러내림(목선이 윗팔까지 내려가고 소매도 윗팔 중간에서 시작).
# 안에 입는 캐미솔은 slip.py(NAME=cami STRAPS=1)로 만들고 outfit_merge.py로 합친다.
# python3 cardi.py 기본몸.json 출력.json
# 그림 자리(tex_knit.py와 같음): 몸판 v 0.02~0.78(위→아래), 소매 v 0.80~0.98
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from garment import (Body, grid_mesh, hide_faces, runs, mesh_json, torso_tube, sleeve, skirt_weights, near_weights,
                     combine, shoulder_section)

SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, d: float(os.environ.get(k, d))
HEM = E('HEM', -2.6); OFF = E('OFF', 0.1); NECK = E('NECK', 6.05)
XG = E('XG', 0.5)          # 앞 열린 곳 가장자리의 x(가운데에서 떨어진 거리, 위)
XGH = E('XGH', 0.7)        # 밑단에서의 x(아래로 갈수록 조금 벌어짐)
OFFSH = E('OFFSH', 1) > 0  # 한쪽(x+) 어깨 흘러내림
SDROP = E('SDROP', 0.75)   # 흘러내린 쪽 목선이 내려가는 정도
M = json.load(open(SRC)); B = Body(M)
trunk = ~B.isarm & ~B.ishead

ytop = lambda p: NECK - 0.15 * np.exp(-(p / 0.9) ** 2)
T = torso_tube(B, ytop, HEM, OFF, FLARE=0.05, C=72, R=56, top=NECK + 0.1, hem_ease=0.1, hang_from=4.3, hang=0.95,
               sec=shoulder_section(B, 1.65), top_smooth=(4.9, 40))
X = T['X']; R_, C_ = X.shape[:2]; th, Y = T['th'], T['Y']
# 흘러내린 어깨: x+ 쪽 위 줄을 아래로 끌어내림(옆일수록 많이). 몸판 윗부분이 윗팔 바깥까지 내려앉는다
if OFFSH:
    for c in range(C_):
        k = np.clip(np.sin(th[c]), 0, 1) ** E("SDP", 1.5) * (np.clip(np.cos(th[c]) + 1.2, 0, 1.2) / 1.2) ** E("SBK", 1.0)   # SBK 0이면 등 쪽도 같이 내려감
        if k <= 0: continue
        top = X[0, c, 1]; nt = top - SDROP * k
        Ynew = nt + (Y[:, c] - top) * (nt - HEM) / (top - HEM)
        for j in (0, 2): X[:, c, j] = np.interp(-Ynew, -Y[:, c], X[:, c, j])
        X[:, c, 1] = Ynew
        # 흘러내린 깃은 윗팔 바깥으로 넓게
        X[:6, c, 0] += k * E("SFLX", 0.0) * np.linspace(1, 0, 6)
# 앞 열기: 줄마다 둘레를 앞 왼쪽 가장자리 → 등 → 앞 오른쪽 가장자리로 다시 짠다
NC = 66
Xo = np.zeros((R_, NC, 3)); fc = C_ / 2   # 앞 가운데 열 번호
for r in range(R_):
    ring = np.concatenate([X[r], X[r, :1]]); xs = ring[:, 0]
    yy = X[r, C_ // 2, 1]; xg = XG + (XGH - XG) * np.clip((4.5 - yy) / (4.5 - HEM), 0, 1)
    # 앞 가운데에서 옆으로 가며 |x|가 xg가 되는 곳
    fp = fc + np.interp(xg, np.abs(xs[C_ // 2:C_ // 2 + C_ // 4]), np.arange(C_ // 4))   # x+ 쪽(앞 가운데 → 옆)
    fm = fc - np.interp(xg, np.abs(xs[C_ // 2 - C_ // 4:C_ // 2 + 1][::-1]), np.arange(C_ // 4 + 1))
    f = np.linspace(fp, fm + C_, NC) % C_
    i0 = np.floor(f).astype(int); t = (f - i0)[:, None]
    Xo[r] = ring[i0] * (1 - t) + ring[i0 + 1] * t
# 앞단(가장자리 띠): 조금 두툼하게 바깥으로, 몸판 가장자리는 살짝 안으로 말림
for j, dz in ((0, 0.02), (1, 0.015), (NC - 2, 0.015), (NC - 1, 0.02)):
    Xo[:, j, 2] += dz
U = np.tile(np.linspace(0.55, 1.45, NC) % 1.0, (R_, 1))
U = np.tile(np.linspace(0.04, 0.96, NC), (R_, 1))
V = 0.02 + 0.76 * T['s'][:, None] * np.ones((1, NC))
p0, u0, f0 = grid_mesh(Xo, U, V, closed_u=False)
c0 = np.ones((R_, NC)); c0[:, :2] = 0.86; c0[:, -2:] = 0.86
parts = [(p0, u0, f0, c0.ravel())]

# 소매: 넉넉하게 손등까지(끝은 살짝 좁아지는 골지 단). 흘러내린 쪽은 윗팔 중간부터
off = lambda t: E('SLV', 0.09) + 0.05 * np.clip(1 - t / 0.35, 0, 1) + 0.07 * np.clip(t, 0, 1.8) - 0.08 * np.clip((t - 1.85) / 0.1, 0, 1)
arm_in = np.zeros(len(B.P), bool)
nb = len(parts)
for sd in ('l', 'r'):
    t0 = E('SLD', 0.3) if (OFFSH and sd == 'l') else -0.04
    Xs, ts, ins = sleeve(B, sd, t0, 2.08, off, CS=28, RS=30); arm_in |= ins
    RS, CS = Xs.shape[:2]
    p, u, f = grid_mesh(Xs, np.tile(np.arange(CS) / CS, (RS, 1)), np.tile(np.linspace(0.80, 0.98, RS)[:, None], (1, CS)))
    parts.append((p, u, f, np.ones(len(p))))
pos, uv, F, col, spans = combine(parts)
nt = spans[0][1]; sl = np.zeros(len(pos), bool); sl[spans[nb][0]:] = True

W = near_weights(B, pos, trunk)
W[sl] = near_weights(B, pos[sl], B.isarm | (B.bonew(('clavicle',)) > 0.3), k=6)
sh = (np.abs(pos[:, 0]) > 0.9) & (pos[:, 1] > 4.4) & ~sl
W[sh] = near_weights(B, pos[sh], np.ones(len(B.P), bool))
W = skirt_weights(B, pos, W, keep=sl)

# 가려진 몸: 앞이 열려 있으니 몸통 안쪽 판정은 열린 곳(|x|<xg 앞쪽)을 빼고, 팔은 소매 속
pit = (np.abs(B.P[:, 0]) > 0.95) & (np.abs(B.P[:, 0]) < 2.15) & (B.P[:, 1] > 4.4) & (B.P[:, 1] < 5.4)
if OFFSH: pit &= ~((B.P[:, 0] > 0) & (B.P[:, 1] > 4.4 + 0.0))   # 흘러내린 쪽 어깨는 보인다
xgb = XG + (XGH - XG) * np.clip((4.5 - B.P[:, 1]) / (4.5 - HEM), 0, 1)
inside = T['inside'] & (np.abs(B.P[:, 0]) < 1.6) & ~((np.abs(B.P[:, 0]) < xgb + 0.25) & (B.P[:, 2] > 0.0))
if OFFSH: inside &= ~((B.P[:, 0] > 0.3) & (B.P[:, 1] > 6.05 - SDROP - 0.3))
hid = set(hide_faces(B, pos[:nt], F[:len(f0)], inside=inside, margin_ring=False).tolist())
hid |= set(np.nonzero(((pit & (E("PIT", 1) > 0)) | arm_in)[B.F].all(1))[0].tolist())   # PIT=0: 겨드랑이·어깨 살을 숨기지 않음(유진6, 작은 몸에서 옷이 덮지 못해 빈 곳으로 보임)
hid = sorted(i for i in hid if B.P[B.F[i], 1].min() < E('HIDEY', 99))   # HIDEY: 이 높이 위 몸 면은 숨기지 않음(유진6, 깃 안쪽 까만 조각)
print('cardi verts', len(pos), 'tris', len(F), 'hidden body faces', len(hid))
mesh = mesh_json('cardi', pos, uv, F, W, B.NB, 'cardi_01.jpg', {'double': True, 'rough': 0.95, 'col': np.round(col, 2).tolist()}, nsmooth=3)
json.dump({'shape': 'cardi', 'meshes': [mesh], 'hide': runs(hid)}, open(DST, 'w'), separators=(',', ':'))
print('size', os.path.getsize(DST))
