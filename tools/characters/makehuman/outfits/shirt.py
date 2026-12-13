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

VPW = E('VPW', 1); VR = E('VR', 0)
VJ = E('VJ', 0)   # 2026-12-11 EMBER 깊은 V: 윗선이 옆구리(90도)까지 목 높이에 못 닿으면 거기서 계단이 져 깃이 찢어져 보인다 → 마지막 VJ(rad) 동안 목 높이로 부드럽게 올림
def ytop(p):
    if p >= np.pi / 2: return NECK
    s_ = np.sin(p); g = (np.sqrt(s_ * s_ + VR * VR) - VR) if VR > 0 else s_ ** VPW   # VR>0: V 바닥만 반지름 VR로 둥글게(2026-12-13 세리나8)
    y = min(NECK, YV + g * 1.0 / VK)
    if VJ > 0 and p > np.pi / 2 - VJ:
        t = (p - (np.pi / 2 - VJ)) / VJ; t = t * t * (3 - 2 * t); y = y + (NECK - y) * t
    return y
hem = lambda p: HEM + SIDE * np.sin(p) ** 4                       # 옆이 올라간 둥근 셔츠 밑단
T = torso_tube(B, ytop, HEM, OFF, FLARE=0.02, C=64, R=46, top=NECK + 0.1, hem_ease=0.06, hang_from=E('HANGY', 4.0),
               hang=E('HANG', 0.985), sec=shoulder_section(B, 1.6), hem_of_phi=hem, top_smooth=(4.9, int(E('TSM', 40))), drape=E('DRAPE', 0) > 0, backcap=E('BACKCAP', 0), offz=(E('OFFZ', 0) if 'OFFZ' in os.environ else None), waist=E('WAIST', 0), waist_soft=E('WSOFT', 0))
X = T['X']; R_, C_ = X.shape[:2]; th, phi = T['th'], T['phi']
SHFIT = E('SHFIT', 0)   # 2026-12-11 세리나 코트: 어깨 부분만 몸에 붙게. 어깨(바깥·위)일수록 몸판을 가장 가까운 몸 겉면 쪽으로 당김(SHGAP만 남김)
if SHFIT > 0:
    from scipy.spatial import cKDTree
    Pb = B.P[~B.ishead]; Nb = B.N[~B.ishead] if hasattr(B, 'N') else None; kt = cKDTree(Pb)
    ax_ = np.abs(X[..., 0]); w_ = np.clip((ax_ - 0.45) / 0.5, 0, 1) * np.clip((X[..., 1] - 4.9) / 0.6, 0, 1) * SHFIT
    flat = X.reshape(-1, 3); _, k_ = kt.query(flat); bp = Pb[k_]; v_ = flat - bp; d_ = np.linalg.norm(v_, axis=1, keepdims=True) + 1e-9
    tgt = bp + v_ / d_ * np.minimum(d_, E('SHGAP', 0.04)); wf = w_.reshape(-1, 1)
    D_ = ((tgt - flat) * wf).reshape(X.shape)
    for _ in range(int(E('SHSM', 0))):   # 2026-12-12 세리나7: 가장 가까운 몸 점 하나로 당겨 윗선(목·어깨)이 계단처럼 깨지던 것 → 당기는 양을 이웃과 평균해 매끄럽게
        D_ = 0.5 * D_ + 0.25 * (np.roll(D_, 1, 1) + np.roll(D_, -1, 1)); D_[1:-1] = 0.5 * D_[1:-1] + 0.25 * (D_[:-2] + D_[2:])
    X[...] = X + D_
PAD = E('PAD', 0)   # 2026-12-06 정장 재킷: 어깨 패드. 어깨 바깥쪽일수록 윗선을 올려 어깨선을 각지게
if PAD > 0:
    ax_ = np.abs(X[..., 0]); wx = np.clip((ax_ - 0.6) / 0.9, 0, 1); wy = np.clip((X[..., 1] - 4.7) / 0.8, 0, 1)
    X[..., 1] += PAD * wx * wy; X[..., 0] += np.sign(X[..., 0]) * PAD * 0.5 * wx * wy
HFL = E('HFLARE', 0)   # 2026-12-11 EMBER 코트: 허리(HFY) 아래로 갈수록 둘레를 넓혀 밑단이 퍼지게(밑단에서 1+HFL배)
if HFL > 0:
    HFY = E('HFY', 2.3); t_ = np.clip((HFY - X[..., 1]) / (HFY - HEM), 0, 1) ** 1.3; czr = np.interp(X[..., 1], T['ys'], T['cz'])
    X[..., 0] *= 1 + HFL * t_; X[..., 2] = czr + (X[..., 2] - czr) * (1 + HFL * t_)
U = np.tile(np.arange(C_) / C_, (R_, 1)); V = 0.02 + 0.76 * T['s'][:, None] * np.ones((1, C_))
p0, u0, f0 = grid_mesh(X, U, V)
parts = [(p0, u0, f0, np.ones(len(p0)))]

# 깃: 몸통 윗선을 따라 목 뒤로 돌아가는 띠. 안쪽은 살짝 서고(밴드) 바깥은 어깨·가슴 위로 접혀 내려온다
cs = [c for c in list(range(C_ // 2 + 4, C_)) + list(range(0, C_ // 2 - 3)) if phi[c] > 0.3]
top = X[0, cs]; rad = np.stack([np.sin(th[cs]), np.zeros(len(cs)), np.cos(th[cs])], 1)
front = np.exp(-(phi[cs] / 0.8) ** 2)                            # 앞쪽 깃 끝은 더 길게(뾰족한 깃)
r1 = top + rad * 0.03 + [0, 0.13, 0]
if E('CTAP', 0) > 0:   # 2026-12-06 군복 셔츠: 깃 앞 끝에서 선 깃(r1)이 갑자기 끊겨 계단처럼 보여서, 끝 CTAP칸 동안 서서히 낮춤
    k_ = np.arange(len(cs)); tq = np.clip(np.minimum(k_, len(cs) - 1 - k_) / E('CTAP', 0), 0, 1); tq = tq * tq * (3 - 2 * tq)
    r1 = top + rad * 0.03 * tq[:, None] + np.array([0, 0.13, 0]) * (E('CTMIN', 0.0) + (1 - E('CTMIN', 0.0)) * tq)[:, None]
r2 = top + rad * (E('CW', 0.11) + 0.1 * front[:, None]) - np.array([0, 1, 0]) * (E('CD', 0.24) + E('CPT', 0.3) * front)[:, None]   # 목 가까이 접혀 내려옴, 앞 깃 끝은 길고 뾰족하게
Xc = np.stack([top, r1, r2]); n = len(cs)
Uc = np.tile(np.linspace(0, 1, n), (3, 1)); Vc = np.tile(np.array([0.988, 0.99, 0.995])[:, None], (1, n))
if E('LAPEL', 0) > 0:   # 2026-12-06 정장 재킷: 서 있는 상자 깃 대신 가슴 위에 납작하게 눕는 노치드 라펠 + 목 뒤로 눕는 깃
    # 깃 = 몸판 윗선 바로 아래 띠를 몸판 결 그대로 따라 겉으로 조금 띄운 것(그래서 가슴에 붙어 누움). 띠 깊이(세로) dv가 라펠 너비
    cs = [c for c in list(range(C_ // 2 + 1, C_)) + list(range(0, C_ // 2)) if phi[c] > 0.02]
    LW, LCD, PN, NW, LOFF, K_ = E('LW', 0.7), E('LCD', 0.32), E('PN', 0.75), E('NW', 0.07), E('LOFF', 0.035), 7
    def wl(p_):   # 라펠 너비(윗선에 수직, 몸 위 길이): V 바닥 0 → LW, 노치(PN)에서 홈, 그 뒤는 깃 LCD
        d = LW * np.clip(p_ / E('LTIP', 0.35), 0, 1) ** 1.2 if p_ < PN else LCD
        return d * (1 - E('LNOTCH', 0.8) * np.exp(-((p_ - PN) / NW) ** 2))   # LNOTCH 0: 홈 없는 숄 깃(2026-12-13)
    ysT, czT = T['ys'], T['cz']
    def surf(P):   # 점 P를 몸판 겉면(같은 높이·같은 둘레 각도)으로 옮김
        y = P[1]; tv = np.arctan2(P[0], P[2] - np.interp(y, ysT, czT)); cf = ((tv - th[0]) % (2 * np.pi)) / (2 * np.pi) * C_
        c0 = int(np.floor(cf)) % C_; c1 = (c0 + 1) % C_; f = cf - np.floor(cf); out = []
        for c in (c0, c1):
            cy_ = X[:, c, 1]; out.append(np.array([np.interp(-y, -cy_, X[:, c, k]) for k in range(3)]))
        q = (1 - f) * out[0] + f * out[1]; return q + np.array([np.sin(tv), 0, np.cos(tv)]) * LOFF
    E0 = X[0, cs]; rows = [[] for _ in range(K_ + 1)]
    for i, c in enumerate(cs):
        t_ = E0[min(i + 1, len(cs) - 1)] - E0[max(i - 1, 0)]; nrm = np.array([np.sin(th[c]), 0, np.cos(th[c])])
        o_ = np.cross(t_, nrm); o_ = o_ / (np.linalg.norm(o_) + 1e-9)
        if o_[1] > 0: o_ = -o_
        w = wl(phi[c])
        for j in range(K_ + 1):
            q = surf(E0[i] + o_ * w * j / K_)
            if j == 0: q = q + nrm * 0.02 + [0, 0.03, 0]   # 접힌 앞선은 살짝 둥글게 들림
            rows[j].append(q)
    Xc = np.array(rows); n = len(cs)
    Uc = np.tile(np.linspace(0, 1, n), (K_ + 1, 1)); Vc = np.tile(np.linspace(0.988, 0.995, K_ + 1)[:, None], (1, n))
if E('CSM', 0) > 0:   # 깃 윗선·끝선 들쭉날쭉 펴기: 둘레 방향으로 이웃 점과 평균(끝 점은 그대로)
    for _ in range(int(E('CSM', 0))):
        Xc[:, 1:-1] = 0.25 * Xc[:, :-2] + 0.5 * Xc[:, 1:-1] + 0.25 * Xc[:, 2:]
pc, uc, fc = grid_mesh(Xc, Uc, Vc, closed_u=False)
if E('LAPEL', 0) > 0:   # 라펠이 검정 위 검정이라 묻히지 않게: 접힌 앞선은 밝게, 바깥 끝선은 어둡게(점 밝기, 1보다 크면 그림보다 밝음)
    sh_ = np.full((K_ + 1, n), E('LBR', 1.6)); sh_[0] = E('LFOLD', 2.6); sh_[1] = 2.0; sh_[-1] = 0.6
    parts.append((pc, uc, fc, sh_.ravel()))
elif E('CEDGE', 0) > 0:   # 흰 셔츠 깃이 흰 몸판에 묻히지 않게 깃 끝선을 어둡게(2026-12-06 정장 속 드레스셔츠)
    sh_ = np.full((3, n), 0.94); sh_[2] = E('CEDGE', 0.7); sh_[0] = 0.85
    parts.append((pc, uc, fc, sh_.ravel()))
elif E('NOCOL', 0) > 0:   # 2026-12-08 K 의상 18 야구 저지: 깃 없는 V넥(깃 띠를 넣지 않음)
    pass
else:
    parts.append((pc, uc, fc, np.full(len(pc), 0.94)))

# 소매: 떨어진 어깨에서 팔꿈치 위까지, 끝은 두 번 걷어 올린 두툼한 단
SL1 = E('SL1', 1.0)   # 2026-12-06 남자 셔츠: 소매 끝(1 팔꿈치, 2 손목). 끝 단은 SL1-0.07에 두툼하게
off = lambda t: E('SLO', 0.14) + 0.04 * t + 0.07 * np.exp(-((t - (SL1 - 0.07)) / 0.06) ** 2) + PAD * E('SCAP', 1.1) * np.exp(-((t + 0.04) / 0.22) ** 2)   # 소매 머리도 패드만큼 부풂(SCAP: 부푸는 정도, 2026-12-11)
arm_in = np.zeros(len(B.P), bool)
for sd in ('l', 'r'):
    Xs, ts, ins = sleeve(B, sd, -0.04, SL1, off, CS=28, RS=int(22 * max(1, SL1))); arm_in |= ins
    RS, CS = Xs.shape[:2]
    Us = np.tile(np.arange(CS) / CS, (RS, 1)); Vs = np.tile(np.linspace(0.80, 0.98, RS)[:, None], (1, CS))
    p, u, f = grid_mesh(Xs, Us, Vs)
    cl = np.ones((RS, CS + 1)); cl[ts > SL1 - 0.14] = 0.9
    parts.append((p, u, f, cl.ravel()))
pos, uv, F, col, spans = combine(parts)
nt = spans[0][1]; nc = spans[1][1] if E('NOCOL', 0) == 0 else nt; sl = np.zeros(len(pos), bool); sl[nc:] = True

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
OUT = {'shape': NAME, 'meshes': [mesh], 'hide': runs(hid)}
if T['morph'] is not None:   # 2026-12-09 BACKCAP: 옷 속 엉덩이를 안으로 넣는 몸 morph([점, dx,dy,dz, nx,ny,nz]…, 법선은 원래 것)
    bn = next(m for m in M['meshes'] if m['name'] == 'body').get('n'); mo = []
    for i, dv in zip(*T['morph']):
        nn = bn[3 * i:3 * i + 3] if bn else [0, 0, 0]
        mo += [int(i)] + [round(float(v), 4) for v in dv] + [round(float(v), 4) for v in nn]
    OUT['morph'] = mo; print('morph pts', len(T['morph'][0]))
json.dump(OUT, open(DST, 'w'), separators=(',', ':'))
print('size', os.path.getsize(DST))
