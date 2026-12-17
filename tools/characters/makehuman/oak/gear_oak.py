# 참나무 인물 OAK 부품: python3 gear_oak.py <r.json> <출력.json> <출력폴더>
# ① 몸 살갗에 껍질 굴곡(bark.py와 같은 무늬) ② 머리 위 뾰족한 나뭇조각 왕관(crown) ③ 큰 검은 눈(bigeye) ④ 새잎(leaves: 머리 3장 + 손목 잔가지 2개)
import sys, json, os, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bark import bark, vnoise
d = json.load(open(sys.argv[1])); OUT = sys.argv[2]; OD = sys.argv[3]
B = [b['name'] for b in d['bones']]; bi = {n: i for i, n in enumerate(B)}; BH = {b['name']: np.array(b['head']) for b in d['bones']}
m = [x for x in d['meshes'] if x['name'] == 'body'][0]
P = np.array(m['pos']); I = np.array(m['idx']).reshape(-1, 3)
si = np.array(m['skinIndex']).reshape(-1, 4); sw = np.array(m['skinWeight']).reshape(-1, 4)
LOOK = dict(bark=[138, 90, 52], dark=[70, 42, 22], light=[186, 136, 88], leaf=[111, 191, 58], leaf2=[150, 214, 84], eye=[0.30, 9.765],
            glint=0.052, glint2=0.0, eyetype='disc', hscale=1.0, hwide=1.0, relief=0.07, spikes=10, spikeh=0.85, eyer=[0.2, 0.235], leaves=1)
if os.environ.get('OAK_LOOK'): LOOK.update(json.load(open(os.environ['OAK_LOOK'])))
# 그림: 왼쪽 절반은 어두운 껍질→밝은 껍질 그러데이션, 오른쪽은 초록|연두|검정|흰색
g = np.zeros((8, 64, 3), np.uint8)
for i in range(32):
    t = i / 31; a, b_, c = (np.array(LOOK[k], float) for k in ('dark', 'bark', 'light'))
    g[:, i] = a + (b_ - a) * t * 2 if t < .5 else b_ + (c - b_) * (t * 2 - 1)
g[:, 32:40] = LOOK['leaf']; g[:, 40:48] = LOOK['leaf2']; g[:, 48:56] = [10, 7, 5]; g[:, 56:] = [255, 255, 255]
Image.fromarray(g).save(OD + '/oak_gear.png')
ub = lambda t: [0.02 + 0.46 * t, 0.5]
U_LEAF, U_LEAF2, U_BLK, U_WHT = [0.5625, 0.5], [0.6875, 0.5], [0.8125, 0.5], [0.9375, 0.5]

# 살갗 법선(같은 자리 꼭짓점 묶음)
key = np.round(P, 4); _, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.ravel()
nrm = np.zeros((inv.max() + 1, 3)); fn = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]])
for k in range(3): np.add.at(nrm, inv[I[:, k]], fn)
nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-9; Nn = nrm[inv]
wsum = lambda pred: (sw * np.array([pred(n) for n in B])[si]).sum(1)
W_arm = wsum(lambda n: n.startswith(('upperarm', 'lowerarm', 'hand', 'index', 'middle', 'ring', 'pinky', 'thumb')))
W_fing = wsum(lambda n: n.startswith(('index', 'middle', 'ring', 'pinky', 'thumb')))
W_head = wsum(lambda n: n == 'head')
x, y, z = P.T
# ① 껍질 굴곡: 얼굴·손가락·발가락은 약하게
ridge, crack, fine = bark(P, W_arm, BH)
face = (W_head > 0.5) & (z > 0.6) & (y < 10.3)
amp = LOOK['relief'] * np.where(face, 0.15, 1) * (1 - 0.8 * W_fing) * np.clip((y + 7.3) / 0.6, 0.2, 1)
P2 = P + Nn * ((ridge - 0.45) * 1.6 * amp - crack * amp * 0.9)[:, None]
m['pos'] = P2.round(4).tolist()

# ② 왕관: 머리 둘레에 뾰족한 조각
rs = np.random.RandomState(7)
hv = P[(W_head > 0.5)]; top = hv[:, 1].max(); hc = hv[hv[:, 1] > top - 1.2]; cx, cz = 0.0, (hc[:, 2].max() + hc[:, 2].min()) / 2
rx = (hc[:, 0].max() - hc[:, 0].min()) / 2; rz = (hc[:, 2].max() - hc[:, 2].min()) / 2
V, T, UVs = [], [], []
# 가지 그림(oak_bark.png): 살갗과 같은 껍질 무늬를 원통으로 편 것(가로 = 둘레, 세로 = 길이)
TW, TH = 128, 256
uu, vv = np.meshgrid((np.arange(TW) + .5) / TW, (np.arange(TH) + .5) / TH)
tp = np.stack([np.cos(2 * np.pi * uu.ravel()) * 0.3 + 5, vv.ravel() * 6.0 + 20, np.sin(2 * np.pi * uu.ravel()) * 0.3], 1)
r_, c_, f_ = bark(tp, np.zeros(len(tp)), BH)
BARK_, DARK_, LIGHT_ = (np.array(LOOK[k], float) for k in ('bark', 'dark', 'light'))
t_ = np.clip((r_ - 0.25) / 0.5, 0, 1)[:, None]; col = (DARK_ * 1.25 * (1 - t_) + LIGHT_ * t_) * 0.45 + BARK_ * 0.55
col *= (0.86 + 0.28 * f_)[:, None]; col = col * (1 - c_[:, None]) + DARK_ * 0.6 * c_[:, None]
col *= (0.82 + 0.18 * vv.ravel())[:, None]   # 밑동 쪽을 조금 어둡게
Image.fromarray(col.reshape(TH, TW, 3).clip(0, 255).astype(np.uint8)).save(OD + '/oak_bark.jpg', quality=90)
GR = []   # 삼각형마다 조각 가운데(감기 방향 맞춤용)
def shard(base, tip, w, th, V=V, T=T, UVs=UVs, GR=GR, out=None):
    # 밑이 굵고 끝이 뾰족한 여섯 모 가지(마디마다 조금씩 휨). 그림 좌표는 둘레·길이
    ax = tip - base; L = np.linalg.norm(ax); a = ax / L
    if out is None:
        out = np.array([base[0] - cx, 0, base[2] - cz]); out = out / (np.linalg.norm(out) + 1e-9) if np.linalg.norm(out) > 0.05 else np.array([0, 0, 1.])
    s = np.cross(a, out); s /= np.linalg.norm(s); f = np.cross(s, a)
    v0 = rs.rand() * 0.45; bend = (s * (rs.rand() - .5) + f * (rs.rand() - .5)) * 0.3
    o = len(V); NS = 6; rings = ((0, 1.0), (0.4, 0.82), (0.75, 0.5))
    for t_, r_ in rings:
        ph = 0.3; jit = 0.85 + 0.3 * rs.rand(NS)
        for k in range(NS + 1):
            an_ = 2 * np.pi * k / NS + ph; rr = r_ * jit[k % NS]
            V.append(base + a * L * t_ + bend * t_ * t_ + (s * w * np.cos(an_) + f * th * np.sin(an_)) * 0.5 * rr); UVs.append([k / NS, v0 + 0.5 * t_])
    V.append(tip + bend); UVs.append([0.5, v0 + 0.5])
    cen = base + a * L * 0.4; W1 = NS + 1
    for r in range(2):
        for k in range(NS):
            p, q = o + r * W1 + k, o + r * W1 + k + 1
            T.extend([(p, q, q + W1), (p, q + W1, p + W1)]); GR.extend([cen, cen])
    for k in range(NS): T.append((o + 2 * W1 + k, o + 2 * W1 + k + 1, o + 3 * W1)); GR.append(cen)
ns = LOOK['spikes']; tips = []
hall = P2[(W_head > 0.5)]
def head_r(an, yy):   # 그 방향·높이에서 머리 겉면까지 거리
    k = np.abs(hall[:, 1] - yy) < 0.25; dx, dz = hall[k, 0] - cx, hall[k, 2] - cz
    da = np.abs((np.arctan2(dx, dz) - an + np.pi) % (2 * np.pi) - np.pi); k2 = da < 0.45
    return np.hypot(dx[k2], dz[k2]).max() if k2.any() else 0.4
for i in range(ns):
    an = 2 * np.pi * (i + 0.5 + 0.5 * (rs.rand() - .5)) / ns; h = LOOK['spikeh'] * (0.35 + 0.75 * rs.rand())
    w_ = 0.42 + 0.16 * rs.rand(); yb = top - 0.75; R_ = max(head_r(an, yb) - w_ * 0.5 - 0.02, 0.1)   # 밑동이 머리 속에 묻히게
    base = np.array([cx + R_ * np.sin(an), yb, cz + R_ * np.cos(an)]); tip = base + np.array([np.sin(an) * 0.3, 0.75 + h, np.cos(an) * 0.3])
    shard(base, tip, w_, w_ * 0.9); tips.append(tip)
for i in range(4):   # 가운데 키 큰 가지
    an = 2 * np.pi * i / 4 + 0.4; h = LOOK['spikeh'] * (1.0 + 0.4 * rs.rand())
    base = np.array([cx + rx * 0.3 * np.sin(an), top - 0.4, cz + rz * 0.3 * np.cos(an)]); tip = base + np.array([np.sin(an) * 0.12, 0.4 + h, np.cos(an) * 0.12])
    shard(base, tip, 0.55, 0.5); tips.append(tip)
V = np.array(V); T = np.array(T)
hd = bi['head']
def fix_wind(V, T, cen_of):
    for k, (a, b, c) in enumerate(T):
        n = np.cross(V[b] - V[a], V[c] - V[a])
        if np.dot(n, (V[a] + V[b] + V[c]) / 3 - cen_of(k)) < 0: T[k] = (a, c, b)
    return T
T = fix_wind(V, T, lambda k: GR[k])
crown = dict(name='crown', pos=V.round(4).tolist(), uv=UVs, idx=T.ravel().tolist(), tex='oak_bark.jpg', mat=dict(roughness=1.0), alpha=False, order=0,
             skinIndex=[hd, 0, 0, 0] * len(V), skinWeight=[1, 0, 0, 0] * len(V))

# ②-2 뿌리 발가락(roots): 발 앞에서 땅으로 뻗는 짧은 뿌리 세 가닥씩
RV, RT, RU, RG, RS_ = [], [], [], [], []
gy = P2[:, 1].min()
for sg, n in ((1, 'l'), (-1, 'r')):
    bl = BH['ball_' + n]; ft = (sw * (si == bi['ball_' + n])).sum(1) > 0.4
    fz = P2[ft, 2].max() if ft.any() else bl[2] + 0.6
    for da, ln_, w_ in ((-28, 0.75, 0.3), (2, 0.95, 0.36), (34, 0.8, 0.3)):
        an = np.radians(da) * sg; dv = np.array([np.sin(an), 0, np.cos(an)])
        base = np.array([bl[0] + dv[0] * 0.15, gy + 0.3, fz - 0.55]); tip = base + dv * ln_; tip[1] = gy + 0.05
        n0 = len(RV); shard(base, tip, w_, w_ * 0.8, V=RV, T=RT, UVs=RU, GR=RG, out=np.array([0, 1., 0])); RS_ += [bi['ball_' + n]] * (len(RV) - n0)
RV = np.array(RV); RT = fix_wind(RV, np.array(RT), lambda k: RG[k])
roots = dict(name='roots', pos=RV.round(4).tolist(), uv=RU, idx=RT.ravel().tolist(), tex='oak_bark.jpg', mat=dict(roughness=1.0), alpha=False, order=0,
             skinIndex=sum(([b, 0, 0, 0] for b in RS_), []), skinWeight=[1, 0, 0, 0] * len(RV))

# ③ 큰 검은 눈 + 흰 반짝임: 얼굴 살갗에서 조금 띄운 타원판
fr = P2[(W_head > 0.5) & (z > 0.7)]
def surfz(px, py):
    dd = (fr[:, 0] - px) ** 2 + (fr[:, 1] - py) ** 2
    return fr[dd < 0.16 ** 2, 2].max() if (dd < 0.16 ** 2).any() else fr[np.argmin(dd), 2]
EV, ET, EU = [], [], []
def disc(cx_, cy_, rx_, ry_, lift, uv, n=18, rings=3):
    o = len(EV); EV.append([cx_, cy_, surfz(cx_, cy_) + lift]); EU.append(uv)
    for r in range(1, rings + 1):
        for k in range(n):
            a = 2 * np.pi * k / n; px, py = cx_ + rx_ * r / rings * np.cos(a), cy_ + ry_ * r / rings * np.sin(a)
            EV.append([px, py, max(surfz(px, py), EV[o][2] - lift - 0.06 * r) + lift * (1 - 0.5 * r / rings)]); EU.append(uv)
    for k in range(n): ET.append((o, o + 1 + k, o + 1 + (k + 1) % n))
    for r in range(1, rings):
        for k in range(n):
            a, b = o + 1 + (r - 1) * n + k, o + 1 + (r - 1) * n + (k + 1) % n; c, e = a + n, b + n
            ET.extend([(a, c, e), (a, e, b)])
ex, ey = LOOK['eye']; erx, ery = LOOK['eyer']
for sg in ((1, -1) if LOOK['eyetype'] != 'real' else ()):
    if LOOK['eyetype'] == 'arc':   # 웃는 눈(∩): 눈 자리를 껍질색 판으로 덮고 그 위에 검은 활
        disc(sg * ex, ey, erx * 1.0, ery * 0.8, 0.045, ub(0.36))
        o = len(EV); n_ = 14
        for k in range(n_ + 1):
            a = np.radians(15 + 150 * k / n_); th = 0.04 * np.sin(np.pi * k / n_) + 0.012
            for rr in (erx * 0.8 + th, erx * 0.8 - th):
                px, py = sg * ex + rr * np.cos(a), ey - 0.1 + rr * 0.85 * np.sin(a); EV.append([px, py, surfz(px, py) + 0.085]); EU.append(U_BLK)
        for k in range(n_): ET.extend([(o + 2 * k, o + 2 * k + 1, o + 2 * k + 3), (o + 2 * k, o + 2 * k + 3, o + 2 * k + 2)])
        continue
    disc(sg * ex, ey, erx, ery, 0.05, U_BLK)
    gl = LOOK['glint']; disc(sg * ex + erx * 0.3, ey + ery * 0.36, gl, gl, 0.075, U_WHT, n=10, rings=1)
    if LOOK['glint2']: disc(sg * ex - erx * 0.32, ey - ery * 0.34, LOOK['glint2'], LOOK['glint2'], 0.075, U_WHT, n=10, rings=1)
if LOOK.get('brow'):   # 잔가지 눈썹: 안쪽 끝이 올라간 순한 모양
    for sg in (1, -1):
        o = len(EV); bw = LOOK['brow']
        for u_ in (0, 1):
            px = sg * (ex - erx * 0.9 + u_ * erx * 2.0); py = ey + ery + 0.14 - u_ * bw
            for dy in (0.028, -0.028): EV.append([px, py + dy, surfz(px, py) + 0.05]); EU.append(ub(0.02))
        ET.extend([(o, o + 1, o + 3), (o, o + 3, o + 2)])
if LOOK['eyetype'] == 'real':   # 사람 눈 모양(호박색 홍채) 그대로 씀
    for mm in d['meshes']:
        if mm['name'] == 'eyes': mm['tex'] = 'oak_eye_real.png'
    if not EV: EV = [[0, 9.5, 0.5]] * 3; EU = [U_BLK] * 3; ET = [(0, 1, 2)]
EV = np.array(EV)
ET = [t if np.cross(EV[t[1]] - EV[t[0]], EV[t[2]] - EV[t[0]])[2] >= 0 else (t[0], t[2], t[1]) for t in ET]
bigeye = dict(name='bigeye', pos=EV.round(4).tolist(), uv=EU, idx=np.array(ET).ravel().tolist(), tex='oak_gear.png', alpha=False, order=0,
              skinIndex=[hd, 0, 0, 0] * len(EV), skinWeight=[1, 0, 0, 0] * len(EV))

# ④ 새잎: 가운데가 접힌 마름모(앞뒤 양면)
LV, LT, LU, LS = [], [], [], []
def leaf(root, dirv, upv, ln, wd, bone, uv):
    a = dirv / np.linalg.norm(dirv); s = np.cross(a, upv); s /= np.linalg.norm(s); u = np.cross(s, a)
    o = len(LV); mid = root + a * ln * 0.45
    pts = [root, mid + s * wd / 2 + u * 0.06, root + a * ln, mid - s * wd / 2 + u * 0.06, mid - u * 0.03]
    LV.extend(pts); LU.extend([uv] * 5); LS.extend([bone] * 5)
    for q in ((0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)): LT.extend([(o + q[0], o + q[1], o + q[2]), (o + q[0], o + q[2], o + q[1])])
def twig(root, tipp, r, bone):
    o = len(LV); a = tipp - root; a /= np.linalg.norm(a); s = np.cross(a, [0.3, 0.2, 1.]); s /= np.linalg.norm(s); u = np.cross(s, a)
    for c_, rr in ((root, r), (tipp, r * 0.6)):
        LV.extend([c_ + s * rr, c_ + u * rr, c_ - s * rr, c_ - u * rr])
    LU.extend([ub(0.3)] * 8); LS.extend([bone] * 8)
    for k in range(4):
        k2 = (k + 1) % 4; LT.extend([(o + k, o + k2, o + 4 + k2), (o + k, o + 4 + k2, o + 4 + k), (o + k, o + 4 + k2, o + k2), (o + k, o + 4 + k, o + 4 + k2)])
if LOOK['leaves']:
    order = np.argsort([-t[1] for t in tips])
    for n_, k in enumerate(order[:3]):
        t = tips[k] - np.array([0, 0.08, 0]); out = np.array([t[0] - cx, 0.9, t[2] - cz + 0.3]); out[0] += (n_ - 1) * 0.5
        leaf(t, out, np.array([0, 0, 1.]), 0.62, 0.3, hd, U_LEAF if n_ != 1 else U_LEAF2)
    for sg, n in ((1, 'l'), (-1, 'r')):
        a0, a1 = BH['lowerarm_' + n], BH['hand_' + n]; c = a0 + (a1 - a0) * 0.68; ax = (a1 - a0) / np.linalg.norm(a1 - a0)
        lw = (sw * (si == bi['lowerarm_' + n])).sum(1) > 0.5
        along = (P2 - c) @ ax; cand = np.where(lw & (np.abs(along) < 0.35))[0]
        want = np.array([sg * 1.0, 0.5, -0.4]); k = cand[np.argmax(Nn[cand] @ want)]
        root = P2[k] - Nn[k] * 0.05; nd = Nn[k] * 0.3 + np.array([0, 1.0, 0]); nd /= np.linalg.norm(nd); tipp = root + nd * 0.55
        b_ = bi['lowerarm_' + n]; twig(root, tipp, 0.055, b_)
        leaf(tipp - nd * 0.04, nd + np.array([sg * 0.5, 0.2, 0]), np.array([0, 0, 1.]), 0.6, 0.3, b_, U_LEAF)
        leaf(root + nd * 0.3, nd * 0.4 + np.array([-sg * 0.3, 0.7, 0.4]), np.array([sg, 0, 0.]), 0.42, 0.22, b_, U_LEAF2)
LV = np.array(LV)
leaves = dict(name='leaves', pos=LV.round(4).tolist(), uv=LU, idx=np.array(LT).ravel().tolist(), tex='oak_gear.png', alpha=False, order=0,
              skinIndex=sum(([b, 0, 0, 0] for b in LS), []), skinWeight=[1, 0, 0, 0] * len(LV))
for mm in d['meshes']:
    if mm['name'] == 'eyes': A_ = np.array(mm['pos']); A_[:, 2] -= 0.1; mm['pos'] = A_.round(4).tolist()   # 눈알을 뒤로(눈판 옆으로 안 비치게)
d['meshes'] += [crown, roots, bigeye] + ([leaves] if len(LV) else [])
# 머리 전체 크기(hscale): 목 위쪽을 기준점에서 키움(뼈대는 그대로)
if LOOK['hscale'] != 1 or LOOK['hwide'] != 1:
    c0 = np.array([0, 8.7, 0.45])
    for mm in d['meshes']:
        A = np.array(mm['pos']); t = np.clip((A[:, 1] - 8.45) / 0.6, 0, 1); t = t * t * (3 - 2 * t)
        if mm['name'] == 'leaves': t = t * (A[:, 1] > 9.5)
        if mm['name'] == 'body': t = t * (np.abs(A[:, 0]) < 1.6)
        A2 = c0 + (A - c0) * (1 + (LOOK['hscale'] - 1) * t)[:, None]; A2[:, 0] *= 1 + (LOOK['hwide'] - 1) * t
        mm['pos'] = A2.round(4).tolist()
json.dump(d, open(OUT, 'w')); print('crown', len(V), len(T), 'eye', len(EV), 'leaves', len(LV))
