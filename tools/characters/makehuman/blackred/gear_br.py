# 블랙레드 후드·등의 칼 두 자루 더하기: python3 gear_br.py <br.json> <출력.json> <출력폴더>
# 후드: 머리·목 뒤 살갗을 바깥으로 부풀린 껍질(얼굴 앞은 뚫음). 칼: 상자 몇 개, spine_03에 붙임. 그림 br_gear.png(은색|검정|빨강)
import sys, json, numpy as np
from PIL import Image
d = json.load(open(sys.argv[1])); OUT = sys.argv[2]; OD = sys.argv[3]
B = [b['name'] for b in d['bones']]; bi = {n: i for i, n in enumerate(B)}
m = [x for x in d['meshes'] if x['name'] == 'body'][0]
P = np.array(m['pos']); I = np.array(m['idx']).reshape(-1, 3)
si = np.array(m['skinIndex']).reshape(-1, 4); sw = np.array(m['skinWeight']).reshape(-1, 4)
U_SIL, U_BLK, U_RED, U_WHT = [0.12, 0.5], [0.375, 0.5], [0.625, 0.5], [0.875, 0.5]
g = np.zeros((8, 32, 3), np.uint8); g[:, :8] = [200, 204, 212]; g[:, 8:16] = [20, 20, 24]; g[:, 16:24] = [178, 26, 36]; g[:, 24:] = [248, 248, 244]
Image.fromarray(g).save(OD + '/br_gear.png')

# ---- 후드
key = np.round(P, 4); _, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.ravel()
nrm = np.zeros((inv.max() + 1, 3))
fn = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]])
for k in range(3): np.add.at(nrm, inv[I[:, k]], fn)
nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-9
N = nrm[inv]
x, y, z = P.T
import os
LOOK = dict(rx=0.78, ry=0.92, cy=9.45, yb=8.0, peak=0.0, drape=0.0, puff=0.22, down=0, band=9.25, bandon=1, lens=[0.27, 0.13, -0.10, 0.08], mask='band')
if os.environ.get('BR_LOOK'): LOOK.update(json.load(open(os.environ['BR_LOOK'])))
def hoodS(x, y, z):
    # 후드가 덮는 비율(0~1). 얼굴 앞 타원은 뚫고, 아래 끝은 yb(drape면 어깨·등까지)
    L = LOOK
    if L['down']:   # 후드를 벗어 목·어깨에 걸친 모양: 목 둘레만
        return np.clip((y - 7.55) / 0.2, 0, 1) * np.clip((8.65 - y) / 0.2, 0, 1) * (np.abs(x) < 1.9)
    r = np.sqrt((x / L['rx']) ** 2 + ((y - L['cy']) / L['ry']) ** 2)
    front = np.clip((z - 0.15) / 0.5, 0, 1)
    s = np.where(front > 0, np.clip((r - 1) / 0.25, 0, 1), 1.0)
    yb = L['yb'] - L['drape'] * np.clip((0.55 - z) / 0.6, 0, 1) * np.clip(1 - (np.abs(x) / 2.0) ** 2, 0, 1)
    return np.minimum(s, np.clip((y - yb) / 0.45, 0, 1)) * (np.abs(x) < 2.1)

S = hoodS(x, y, z)
headw = (sw * np.isin(si, [bi['head'], bi['neck_01']])).sum(1)
cap = (y > 8.3) & (S > 0.02) & ((sw * np.isin(si, [bi[n] for n in B if n.startswith(('hand','index','middle','ring','pinky','thumb','lowerarm'))])).sum(1) < 0.1)
use = np.where(cap)[0]; tri = I[cap[I].all(1)]
remap = -np.ones(len(P), int); remap[use] = np.arange(len(use))
s = np.clip((S[use] - 0.02) / 0.98, 0, 1) * np.clip((y[use] - 8.3) / 0.4, 0, 1); s = s * s * (3 - 2 * s)   # 어깨 망토는 칠로만(껍질 테두리가 가슴에서 들쭉날쭉해서)
PU = LOOK['puff']
if LOOK['down']: off = (0.06 + 0.16 * np.clip(-(z[use] - 0.3) / 0.8, 0, 1)) * s
else: off = (0.04 + 0.55 * PU * np.clip((y[use] - 9.2) / 1.0, 0, 1) + 0.6 * PU * np.clip(-(z[use] - 0.3) / 1.0, 0, 1) + 0.05 * (y[use] < 8.4)) * s
hp = P[use] + N[use] * off[:, None]
# 천처럼 매끈하게(귀·코 굴곡 지우기): 같은 자리 꼭짓점을 묶어 이웃 평균으로 여러 번
ku = inv[use]; uk, kinv = np.unique(ku, return_inverse=True)
tr_ = kinv[remap[tri]]
nb = [set() for _ in uk]
for a_, b_, c_ in tr_:
    nb[a_].update((b_, c_)); nb[b_].update((a_, c_)); nb[c_].update((a_, b_))
Q = np.zeros((len(uk), 3)); np.add.at(Q, kinv, hp); cnt = np.bincount(kinv); Q /= cnt[:, None]
wt = np.zeros(len(uk)); np.add.at(wt, kinv, s); wt /= cnt
for _ in range(10):
    A = np.array([Q[list(n)].mean(0) if n else Q[i] for i, n in enumerate(nb)])
    Q = Q + 0.5 * wt[:, None] * (A - Q)
hp = Q[kinv]
# 뾰족한 꼭대기: 머리 위 뒤쪽을 위·뒤로 당김
if LOOK['peak'] > 0:
    q = hp - np.array([0, 10.55, -0.55]); g_ = np.exp(-(q ** 2).sum(1) / 0.9)
    hp += np.outer(g_ * LOOK['peak'], [0, 0.75, -0.65])

t = remap[tri]
hood = dict(name='cap', pos=hp.round(4).tolist(), uv=[U_RED] * len(use), idx=t.ravel().tolist(), tex='br_gear.png', alpha=False, order=0,
            skinIndex=si[use].ravel().tolist(), skinWeight=sw[use].ravel().tolist())

# ---- 두건 껍질: 코 아래 얼굴을 매끈한 천으로
band_mesh = None
if LOOK.get('bandmesh'):   # 껍질 두건은 얼굴에 파묻혀 어색해서 기본은 끔(칠만 씀)
    cb = (y < LOOK['band']) & (y > 7.7) & (z > -0.3) & (hoodS(x, y, z) < 0.5) & ((sw * np.isin(si, [bi['head'], bi['neck_01'], bi['spine_03']])).sum(1) > 0.5)
    ub = np.where(cb)[0]; tb = I[cb[I].all(1)]
    rb = -np.ones(len(P), int); rb[ub] = np.arange(len(ub))
    bp = P[ub] + N[ub] * 0.05
    ku = inv[ub]; uk, kinv = np.unique(ku, return_inverse=True); tr_ = kinv[rb[tb]]
    nb = [set() for _ in uk]
    for a_, b_, c_ in tr_:
        nb[a_].update((b_, c_)); nb[b_].update((a_, c_)); nb[c_].update((a_, b_))
    Q = np.zeros((len(uk), 3)); np.add.at(Q, kinv, bp); Q /= np.bincount(kinv)[:, None]
    edge = np.zeros(len(uk), bool)
    from collections import Counter
    ec = Counter(tuple(sorted(e)) for t_ in tr_ for e in ((t_[0], t_[1]), (t_[1], t_[2]), (t_[0], t_[2])))
    for (a_, b_), n_ in ec.items():
        if n_ == 1: edge[a_] = edge[b_] = True
    Q0 = Q.copy()
    for _ in range(30):
        A = np.array([Q[list(n)].mean(0) if n else Q[i] for i, n in enumerate(nb)])
        Q = np.where(edge[:, None], Q, Q + 0.6 * (A - Q))
    # 매끈하게 하면 안으로 꺼지므로 원래보다 안쪽이면 바깥으로
    dz = ((Q0 - Q) * N[ub][np.unique(kinv, return_index=True)[1]]).sum(1); Q += (np.maximum(dz, 0) * (Q[:, 1] > 9.0))[:, None] * N[ub][np.unique(kinv, return_index=True)[1]]
    band_mesh = dict(name='band', pos=Q[kinv].round(4).tolist(), uv=[U_RED] * len(ub), idx=rb[tb].ravel().tolist(), tex='br_gear.png', alpha=False, order=0,
                     skinIndex=si[ub].ravel().tolist(), skinWeight=sw[ub].ravel().tolist())

# ---- 칼 두 자루
def box(c, ax, w, th, ln, uvc, V, T):
    ax = ax / np.linalg.norm(ax); up = np.array([0, 0, 1.]); s = np.cross(ax, up); s /= np.linalg.norm(s); f = np.cross(s, ax)
    o = len(V)
    for a in (-.5, .5):
        for b in (-.5, .5):
            for cc in (-.5, .5):
                V.append(c + ax * ln * a + s * w * b + f * th * cc)
    q = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    for a, b, cc, dd in q: T += [(o + a, o + b, o + cc), (o + a, o + cc, o + dd)]
    return [uvc] * 8
V, T, UVs = [], [], []
for sg in (1, -1):
    hilt = np.array([1.5 * sg, 9.1, -1.18]); tip = np.array([-1.3 * sg, 2.3, -1.02])
    ax = hilt - tip; L = np.linalg.norm(ax); a = ax / L
    UVs += box(tip + a * 3.55, a, 0.30, 0.16, 7.1, U_BLK, V, T)                # 칼집(날 전체)
    UVs += box(tip + a * 0.05, a, 0.33, 0.19, 0.2, U_RED, V, T)                # 칼집 끝 빨강
    UVs += box(tip + a * 7.2, a, 0.42, 0.2, 0.1, U_RED, V, T)                # 코등이
    UVs += box(tip + a * 8.45, a, 0.15, 0.15, 2.2, U_BLK, V, T)                # 손잡이
V = np.array(V)
# 바깥을 보게 감기 순서 맞춤
T = np.array(T)
for k, (a, b, c) in enumerate(T):
    cen = V[(k // 12) * 8:(k // 12) * 8 + 8].mean(0); n = np.cross(V[b] - V[a], V[c] - V[a])
    if np.dot(n, (V[a] + V[b] + V[c]) / 3 - cen) < 0: T[k] = (a, c, b)
sp = bi['spine_03']
swords = dict(name='swords', pos=V.round(4).tolist(), uv=UVs, idx=T.ravel().tolist(), tex='br_gear.png', alpha=False, order=0,
              skinIndex=[sp, 0, 0, 0] * len(V), skinWeight=[1, 0, 0, 0] * len(V))
# ---- 흰 눈 렌즈(바깥 끝이 올라간 모양): 얼굴 살갗 위 0.025에 붙인 판
EY, EX = 9.585, 0.31
fr = P[(sw * (si == bi['head'])).sum(1) > 0.5]; fr = fr[fr[:, 2] > 0.7]
def surfz(px, py):
    dd = (fr[:, 0] - px) ** 2 + (fr[:, 1] - py) ** 2
    return fr[dd < 0.14 ** 2, 2].max()
LV, LT = [], []
NU, NV = 14, 6
for sg in (1, -1):
    o = len(LV)
    for i in range(NU + 1):
        u = -1 + 2 * i / NU
        LW, LH, LB, LS = LOOK['lens']; top = EY + LH + LS * u - 0.07 * u * u; bot = EY + LB + 0.06 * u + 0.03 * u * u
        if abs(u) == 1: mid = (top + bot) / 2; top = bot = mid
        for j in range(NV + 1):
            yy = bot + (top - bot) * j / NV; xx = sg * (EX + LOOK['lens'][0] * u)
            LV.append([xx, yy, surfz(xx, yy) + 0.03])
    for i in range(NU):
        for j in range(NV):
            a = o + i * (NV + 1) + j; b = a + NV + 1
            tr = [(a, b, b + 1), (a, b + 1, a + 1)]
            if sg < 0: tr = [(q[0], q[2], q[1]) for q in tr]
            LT += tr
LV = np.array(LV)
# 앞(+z)을 보게
LT = [t if np.cross(LV[t[1]] - LV[t[0]], LV[t[2]] - LV[t[0]])[2] > 0 else (t[0], t[2], t[1]) for t in LT]
hd_ = bi['head']
lens = dict(name='lens', pos=LV.round(4).tolist(), uv=[U_WHT] * len(LV), idx=np.array(LT).ravel().tolist(), tex='br_gear.png', alpha=False, order=0,
            skinIndex=[hd_, 0, 0, 0] * len(LV), skinWeight=[1, 0, 0, 0] * len(LV))
# 부츠 윗단을 올려 다리 끝과 겹치게(틈으로 하늘이 비치던 것)
for mm in d['meshes']:
    if mm['name'] == 'shoes':
        sp_ = np.array(mm['pos']); k = sp_[:, 1] > -5.6; sp_[k, 1] += 0.22 * np.clip((sp_[k, 1] + 5.6) / 0.25, 0, 1); mm['pos'] = sp_.round(4).tolist()
d['meshes'] += [hood, swords, lens] + ([band_mesh] if band_mesh else [])
json.dump(d, open(OUT, 'w')); print('hood', len(use), len(t), 'swords', len(V), len(T))
