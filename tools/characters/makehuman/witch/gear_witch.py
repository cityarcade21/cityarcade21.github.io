# 마녀 장비 더하기: python3 gear_witch.py <입력.json> <출력.json> <출력폴더>
# 롱코트(coat: 몸통·팔 살갗을 부풀린 껍질 + 종아리까지 내려오는 자락, 안감 진홍), 어깨 위 검은 고양이(cat), 초승달 머리 장식(moon), 허리의 마법책(book)
import os, sys, json, numpy as np
from PIL import Image
d = json.load(open(sys.argv[1])); OUT = sys.argv[2]; OD = sys.argv[3]
B = [b['name'] for b in d['bones']]; bi = {n: i for i, n in enumerate(B)}; BH = {b['name']: np.array(b['head']) for b in d['bones']}
m = [x for x in d['meshes'] if x['name'] == 'body'][0]
P = np.array(m['pos']); I = np.array(m['idx']).reshape(-1, 3)
si = np.array(m['skinIndex']).reshape(-1, 4); sw = np.array(m['skinWeight']).reshape(-1, 4)
PAL = [[26, 24, 30], [132, 14, 36], [236, 190, 88], [9, 9, 12], [255, 214, 70], [214, 216, 226], [60, 12, 22], [240, 236, 228]]
g = np.zeros((8, 64, 3), np.uint8)
for i, c in enumerate(PAL): g[:, i * 8:i * 8 + 8] = c
Image.fromarray(g).save(OD + '/w_gear.png')
U = lambda i: [(i + .5) / 8, .5]
BLK, RED, GOLD, CAT, YEL, SIL, DRED, PAPER = range(8)
def wsum(pred):
    ok = np.array([pred(n) for n in B]); return (sw * ok[si]).sum(1)
W_hand = wsum(lambda n: n.startswith(('hand', 'index', 'middle', 'ring', 'pinky', 'thumb')))
W_arm = wsum(lambda n: n.startswith(('upperarm', 'lowerarm'))); W_leg = wsum(lambda n: n.startswith(('thigh', 'calf', 'foot', 'ball'))); W_head = wsum(lambda n: n == 'head')
key = np.round(P, 4); _, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.ravel()
nrm = np.zeros((inv.max() + 1, 3)); fn = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]])
for k in range(3): np.add.at(nrm, inv[I[:, k]], fn)
nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-9; N = nrm[inv]
x, y, z = P.T
YB = 2.0                                                   # 껍질 아래 끝(그 아래는 자락)
opn = 0.5 + 0.4 * np.clip((y - 3.0) / 3.0, 0, 1)          # 앞트임 반폭(paint_witch와 같은 식)
wrist = BH['hand_l']; el = BH['lowerarm_l']
ta = ((np.stack([np.abs(x), y, z], 1) - el) @ (wrist - el)) / ((wrist - el) @ (wrist - el))   # 아래팔 따라 0~1
cov = (W_hand < .25) & (W_head < .5) & (y > YB) & (y < 6.98) & ((W_arm > .5) & (ta < 0.93) | (W_arm <= .5) & (W_leg < .5) & ~((z > 0.25) & (np.abs(x) < opn)))
use = np.where(cov)[0]; tri = I[cov[I].all(1)]
remap = -np.ones(len(P), int); remap[use] = np.arange(len(use))
off = 0.09 + 0.05 * np.clip((y[use] - 5.6) / 0.8, 0, 1) * (W_arm[use] < .5) + 0.05 * np.clip(1 - np.abs(y[use] - YB) / 0.6, 0, 1)
hp = P[use] + N[use] * off[:, None]
ku = inv[use]; uk, kinv = np.unique(ku, return_inverse=True); tr_ = kinv[remap[tri]]
nb = [set() for _ in uk]
for a_, b_, c_ in tr_:
    nb[a_].update((b_, c_)); nb[b_].update((a_, c_)); nb[c_].update((a_, b_))
Q = np.zeros((len(uk), 3)); np.add.at(Q, kinv, hp); Q /= np.bincount(kinv)[:, None]
from collections import Counter
ec = Counter(tuple(sorted(e)) for t_ in tr_ for e in ((t_[0], t_[1]), (t_[1], t_[2]), (t_[0], t_[2])))
edge = np.zeros(len(uk), bool)
for (a_, b_), n_ in ec.items():
    if n_ == 1: edge[a_] = edge[b_] = True
Q0 = Q.copy(); Nq = np.zeros((len(uk), 3)); np.add.at(Nq, kinv, N[use]); Nq /= np.linalg.norm(Nq, axis=1, keepdims=True) + 1e-9
for _ in range(6):
    A = np.array([Q[list(n)].mean(0) if n else Q[i] for i, n in enumerate(nb)]); Q = Q + 0.5 * (A - Q)
dz = ((Q0 - Q) * Nq).sum(1); Q += np.maximum(dz, 0)[:, None] * Nq      # 매끈하게 하다 살 속으로 들어간 곳은 다시 밖으로
hp = Q[kinv]
DR = float(os.environ.get('DRAPE', '0'))   # 가슴 아래 코트를 천처럼 떨어뜨리기(2026-12-11): 가슴 꼭대기에서 아래로 갈 때 몸 쪽으로 들어가는 기울기(작을수록 곧게 떨어짐), 0이면 끔
if DR > 0:
    _c = (y > 4.2) & (y < 6.2) & (np.abs(x) < 1.0) & (z > 0.8); _t = P[_c][np.argmax(P[_c, 2])]; AY = _t[1]
    fr = (hp[:, 2] > 0.3) & (np.abs(hp[:, 0]) < 1.3) & (hp[:, 1] < AY) & (hp[:, 1] > 2.6)
    bins = np.round(hp[:, 0] / 0.05).astype(int); top = {}
    for i in np.where((np.abs(hp[:, 1] - AY) < 0.35) & (hp[:, 2] > 0.3))[0]: top[bins[i]] = max(top.get(bins[i], -9), hp[i, 2])
    for i in np.where(fr)[0]:
        zt = max([top.get(bins[i] + d, -9) for d in (-1, 0, 1)])
        if zt < -5: continue
        dy = AY - hp[i, 1]; tgt = zt - DR * dy
        f = np.clip((hp[i, 1] - 2.9) / 0.5, 0, 1)                      # 허리 벨트 근처는 다시 몸에 붙게
        hp[i, 2] = max(hp[i, 2], hp[i, 2] + (tgt - hp[i, 2]) * f)
uvs = [U(BLK)] * len(use)
eg = edge[kinv] & (hp[:, 2] > 0.25) & (np.abs(hp[:, 0]) < 1.25) & (hp[:, 1] < 6.9)
uvs = [U(RED) if e else u for e, u in zip(eg, uvs)]                      # 앞트임 가장자리 진홍 선
CV = [list(p) for p in hp]; CU = list(uvs); CT = [tuple(t) for t in remap[tri]]
CSI = [list(r) for r in si[use]]; CSW = [list(r) for r in sw[use]]
# ---- 자락: 허리에서 종아리까지. 몸 둘레(각도별 가장 먼 곳)를 재서 그 바깥으로
zc = 0.1; NA = 40; TH0 = np.radians(34)
tors = (W_arm < .3) & (W_hand < .3)
def ring(y0, y1):
    k = tors & (y > y0) & (y < y1); a = np.arctan2(x[k], z[k] - zc); r = np.hypot(x[k], z[k] - zc)
    out = np.zeros(NA + 1)
    for i, th in enumerate(np.linspace(TH0, 2 * np.pi - TH0, NA + 1)):
        dd = np.abs((a - th + np.pi) % (2 * np.pi) - np.pi); out[i] = r[dd < 0.22].max() if (dd < 0.22).any() else 0
    return out
r_w = ring(2.2, 2.9); r_h = np.maximum(ring(-0.6, 2.2), r_w)
ths = np.linspace(TH0, 2 * np.pi - TH0, NA + 1)
YT, YE, NR = 2.75, -4.3, 14
o0 = len(CV); pe, tl, tr = bi['pelvis'], bi['thigh_l'], bi['thigh_r']
for j in range(NR + 1):
    yy = YT + (YE - YT) * j / NR; s = np.clip((YT - yy) / 1.9, 0, 1); s = s * s * (3 - 2 * s)
    rr = r_w + (r_h - r_w) * s + 0.09 - 0.05 * np.clip((0.5 - yy) / 2.5, 0, 1) * np.abs(np.sin(ths)) + 0.07 * max(0, -1.0 - yy) * np.clip(-np.cos(ths), 0, 1)   # 몸에 붙이고, 무릎 아래 뒤쪽만 조금 퍼짐
    rr = np.convolve(np.pad(rr, 2, mode='edge'), np.ones(5) / 5, 'valid')
    wt = 0.75 * np.clip((1.4 - yy) / 2.6, 0, 1)
    for i, th in enumerate(ths):
        px = rr[i] * np.sin(th); pz = zc + rr[i] * np.cos(th)
        CV.append([px, yy, pz]); CU.append(U(RED) if i in (0, NA) else U(BLK))
        l = np.clip(0.5 + px / 1.0, 0, 1)
        CSI.append([pe, tl, tr, 0]); CSW.append([1 - wt, wt * l, wt * (1 - l), 0])
no = len(CV)
for j in range(NR):
    for i in range(NA):
        a = o0 + j * (NA + 1) + i; b = a + NA + 1
        CT += [(a, a + 1, b + 1), (a, b + 1, b)]
V = np.array(CV); T = np.array(CT)
# 자락은 바깥을 보게 감기
for k in range(len(T) - 2 * NR * NA, len(T)):
    a, b, c = T[k]; n = np.cross(V[b] - V[a], V[c] - V[a]); cen = (V[a] + V[b] + V[c]) / 3
    if n[0] * cen[0] + n[2] * (cen[2] - zc) < 0: T[k] = (a, c, b)
# 안감(진홍): 자락 안쪽 면을 한 겹 더
n0 = len(V); tail = V[o0:].copy(); rad = np.hypot(tail[:, 0], tail[:, 2] - zc)[:, None]
tail[:, [0, 2]] -= 0.02 * np.stack([tail[:, 0], tail[:, 2] - zc], 1) / rad
V = np.vstack([V, tail]); CU += [U(DRED)] * len(tail); CSI += CSI[o0:no]; CSW += CSW[o0:no]
TT = T[-2 * NR * NA:]; T = np.vstack([T, (TT + (n0 - o0))[:, ::-1]])
# 세운 깃: 목 뒤·옆을 감싸고 위로 벌어짐(안쪽 진홍)
o1 = len(V); NC = 20; cth = np.linspace(np.radians(62), np.radians(298), NC + 1); cv = []; cu = []
for j, (yy, rx, rz, zz) in enumerate([(6.75, 0.95, 0.75, -0.05), (7.2, 0.9, 0.74, -0.08), (7.2, 0.9, 0.74, -0.08)]):
    for i, th in enumerate(cth):
        w = np.clip(abs(np.degrees(th) - 180) / 75, 0, 1) ** 1.5 if j == 2 else 0          # 옆은 높이 서고 뒤(머리카락 속)는 낮게
        dip = 0.5 * (abs(i - NC / 2) / (NC / 2)) ** 6 * (j / 2)                            # 앞 끝은 다시 낮게
        f = 1 + 0.22 * w
        cv.append([rx * f * np.sin(th), yy + 0.6 * w - dip, zz + rz * (1 + 0.1 * w) * (0.7 + 0.3 * np.clip(abs(np.degrees(th) - 180) / 60, 0, 1)) * np.cos(th)]); cu.append(U(RED) if j == 2 else U(BLK))
ct = []
for j in range(2):
    for i in range(NC):
        a = o1 + j * (NC + 1) + i; b_ = a + NC + 1; ct += [(a, b_ + 1, a + 1), (a, b_, b_ + 1)]
cv = np.array(cv); V = np.vstack([V, cv, cv * np.array([0.97, 1, 0.97])]); nc = len(cv)
T = np.vstack([T, np.array(ct), (np.array(ct) + nc)[:, ::-1]]); CU += cu + [U(DRED)] * nc
nk, s3 = bi['neck_01'], bi['spine_03']
for _ in range(2):
    for j in range(3):
        for i in range(NC + 1): CSI.append([s3, nk, 0, 0]); CSW.append([1 - 0.25 * j, 0.25 * j, 0, 0])
coat = dict(name='coat', pos=V.round(4).tolist(), uv=CU, idx=T.ravel().tolist(), tex='w_gear.png', alpha=False, order=0,
            skinIndex=np.array(CSI).ravel().tolist(), skinWeight=np.array(CSW).round(4).ravel().tolist())

# ---- 도형 도구
def ell(c, r, nu=12, nv=8, rot=None):
    Vs, Ts = [], []
    for j in range(nv + 1):
        ph = np.pi * j / nv
        for i in range(nu):
            th = 2 * np.pi * i / nu; p = np.array([np.sin(ph) * np.cos(th) * r[0], np.cos(ph) * r[1], np.sin(ph) * np.sin(th) * r[2]])
            if rot is not None: p = rot @ p
            Vs.append(np.array(c) + p)
    for j in range(nv):
        for i in range(nu):
            a = j * nu + i; b = j * nu + (i + 1) % nu; c_ = a + nu; d_ = b + nu
            Ts += [(a, b, d_), (a, d_, c_)]
    return Vs, Ts
def cone(base, tip, r, n=6):
    base = np.array(base); tip = np.array(tip); ax = tip - base; ax /= np.linalg.norm(ax)
    s = np.cross(ax, [0, 0, 1.]); s /= np.linalg.norm(s) + 1e-9; f = np.cross(ax, s)
    Vs = [base + r * (np.cos(2 * np.pi * i / n) * s + np.sin(2 * np.pi * i / n) * f) for i in range(n)] + [tip]
    return Vs, [(i, (i + 1) % n, n) for i in range(n)]
def tube(pts, rs, n=6):
    Vs, Ts = [], []; pts = np.array(pts)
    for k, p in enumerate(pts):
        ax = pts[min(k + 1, len(pts) - 1)] - pts[max(k - 1, 0)]; ax /= np.linalg.norm(ax)
        s = np.cross(ax, [1, 0, 0.]); s /= np.linalg.norm(s) + 1e-9; f = np.cross(ax, s)
        Vs += [p + rs[k] * (np.cos(2 * np.pi * i / n) * s + np.sin(2 * np.pi * i / n) * f) for i in range(n)]
    for k in range(len(pts) - 1):
        for i in range(n):
            a = k * n + i; b = k * n + (i + 1) % n; Ts += [(a, b, b + n), (a, b + n, a + n)]
    return Vs, Ts
def box(c, sz):
    c = np.array(c); Vs = [c + np.array([a, b, e]) * np.array(sz) / 2 for a in (-1, 1) for b in (-1, 1) for e in (-1, 1)]
    q = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    return Vs, [t for a, b, c_, d_ in q for t in ((a, b, c_), (a, c_, d_))]
class Part:
    def __init__(s): s.V = []; s.T = []; s.U = []
    def add(s, vt, uv):
        Vs, Ts = vt; o = len(s.V); Vs = np.array(Vs); cen = Vs.mean(0)
        for a, b, c in Ts:      # 바깥을 보게
            n = np.cross(Vs[b] - Vs[a], Vs[c] - Vs[a])
            s.T.append((o + a, o + c, o + b) if np.dot(n, (Vs[a] + Vs[b] + Vs[c]) / 3 - cen) < 0 else (o + a, o + b, o + c))
        s.V += list(Vs); s.U += [U(uv)] * len(Vs)
    def mesh(s, name, bone):
        return dict(name=name, pos=np.array(s.V).round(4).tolist(), uv=s.U, idx=np.array(s.T).ravel().tolist(), tex='w_gear.png', alpha=False, order=0,
                    skinIndex=[bi[bone], 0, 0, 0] * len(s.V), skinWeight=[1, 0, 0, 0] * len(s.V))
# ---- 고양이: 왼쪽 어깨 위에 앉음(얼굴은 앞)
cx = 1.12; k = (np.abs(x - cx) < 0.3) & (np.abs(z) < 0.6) & (W_head < .5); sy = y[k].max() + 0.12
c = Part()
c.add(ell([cx, sy + 0.42, -0.12], [0.34, 0.46, 0.42]), CAT)                       # 몸(앉은 자세)
c.add(ell([cx, sy + 0.22, -0.2], [0.4, 0.26, 0.46]), CAT)                         # 엉덩이
c.add(ell([cx - 0.02, sy + 0.98, 0.14], [0.27, 0.25, 0.26]), CAT)                 # 머리
for sg in (-1, 1):
    c.add(cone([cx - 0.02 + 0.15 * sg, sy + 1.14, 0.12], [cx - 0.02 + 0.2 * sg, sy + 1.42, 0.1], 0.1), CAT)   # 귀
    c.add(ell([cx - 0.02 + 0.11 * sg, sy + 1.01, 0.365], [0.05, 0.06, 0.03], 8, 6), YEL)     # 눈
    c.add(ell([cx + 0.14 * sg, sy + 0.2, 0.2], [0.09, 0.3, 0.1], 8, 6), CAT)                  # 앞다리
c.add(ell([cx - 0.02, sy + 0.9, 0.38], [0.11, 0.08, 0.07], 8, 6), CAT)             # 주둥이
tp = [[cx + 0.1, sy + 0.15, -0.55], [cx + 0.3, sy - 0.05, -0.7], [cx + 0.42, sy - 0.45, -0.72], [cx + 0.45, sy - 0.9, -0.68], [cx + 0.38, sy - 1.25, -0.6], [cx + 0.25, sy - 1.45, -0.56]]
c.add(tube(tp, [0.085, 0.08, 0.075, 0.07, 0.06, 0.03]), CAT)                       # 꼬리(등 뒤로 늘어짐)
cat = c.mesh('cat', 'clavicle_l')
# ---- 초승달 머리 장식: 이마 위 머리카락 앞(뿔이 위로)
hm = [mm for mm in d['meshes'] if mm['name'] == 'hair'][0]; HP = np.array(hm['pos'])
fr_ = (np.abs(HP[:, 0]) < 0.3) & (HP[:, 2] > 0.8)
MY = float(np.clip(HP[fr_, 1].min() + 0.2, 9.08, 9.3)) if fr_.any() else 9.08      # 머리선 바로 위(머리 모양마다 다름)
AP = np.vstack([HP, P[W_head > .5]]); kk = (np.abs(AP[:, 0]) < 0.3) & (np.abs(AP[:, 1] - MY) < 0.18); mz = AP[kk, 2].max() + 0.04
r0, r1, dd_ = 0.17, 0.15, 0.075; yi = (r0 * r0 - r1 * r1 + dd_ * dd_) / (2 * dd_); xi = np.sqrt(r0 * r0 - yi * yi)
a0 = np.arctan2(yi, xi); b0 = np.arctan2(yi - dd_, xi); n = 16
oa = np.linspace(a0, -np.pi - a0, n); ia = np.linspace(b0, -np.pi - b0, n)
mv = [[r0 * np.cos(a), MY + r0 * np.sin(a), mz - 0.5 * (r0 * np.cos(a)) ** 2] for a in oa] + [[r1 * np.cos(a), MY + dd_ + r1 * np.sin(a), mz - 0.5 * (r1 * np.cos(a)) ** 2] for a in ia]
mt = []
for i in range(n - 1): mt += [(i, i + 1, n + i + 1), (i, n + i + 1, n + i)]
mv = np.array(mv); mt = [t if np.cross(mv[t[1]] - mv[t[0]], mv[t[2]] - mv[t[0]])[2] > 0 else (t[0], t[2], t[1]) for t in mt]
mt += [(a + 2 * n, c_ + 2 * n, b + 2 * n) for a, b, c_ in mt]; mv2 = mv.copy(); mv2[:, 2] -= 0.03
moon = dict(name='moon', pos=np.vstack([mv, mv2]).round(4).tolist(), uv=[U(GOLD)] * (4 * n), idx=np.array(mt).ravel().tolist(), tex='w_gear.png', alpha=False, order=0,
            skinIndex=[bi['head'], 0, 0, 0] * (4 * n), skinWeight=[1, 0, 0, 0] * (4 * n))
# ---- 마법책: 오른쪽 허리, 코트 바깥
i90 = np.argmin(np.abs(ths - 1.5 * np.pi)); bx = -(r_h[i90] + 0.09 + 0.17); by = 1.15
b = Part()
BZ = -0.45
b.add(box([bx, by, 0.1], [0.3, 1.15, 0.85]), RED); b.add(box([bx + 0.0, by, 0.14], [0.24, 1.07, 0.85]), PAPER)
b.add(box([bx - 0.155, by, 0.1], [0.02, 0.4, 0.4]), GOLD); b.add(box([bx, by + 0.3, 0.1], [0.34, 0.1, 0.9]), CAT)
b.add(box([bx + 0.12, by + 0.95, 0.1], [0.08, 0.9, 0.12]), CAT)                   # 벨트에 매단 끈
for v in b.V: v[2] += BZ - 0.45; v[0] += 0.3
book = b.mesh('book', 'pelvis')
# 부츠 윗단을 올려 다리 끝과 겹치게
for mm in d['meshes']:
    if mm['name'] == 'shoes':
        sp_ = np.array(mm['pos']); k = sp_[:, 1] > -6.0; sp_[k, 1] += 0.3 * np.clip((sp_[k, 1] + 6.0) / 0.3, 0, 1); mm['pos'] = sp_.round(4).tolist()
d['meshes'] += [coat, cat, book] + ([moon] if os.environ.get('MOON') else [])   # 초승달 머리 장식은 뺌(2026-12-11 딥다크8 사용자 선택, MOON=1이면 넣음)
json.dump(d, open(OUT, 'w')); print('coat', len(V), len(T), 'cat', len(c.V), len(c.T), 'book', len(b.V))
