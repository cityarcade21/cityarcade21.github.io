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
def hoodS(x, y, z):
    r = np.sqrt((x / 0.78) ** 2 + ((y - 9.45) / 0.92) ** 2)
    front = np.clip((z - 0.15) / 0.5, 0, 1)
    s = np.where(front > 0, np.clip((r - 1) / 0.25, 0, 1), 1.0)
    return np.minimum(s, np.clip((y - 8.0) / 0.45, 0, 1))
S = hoodS(x, y, z)
headw = (sw * np.isin(si, [bi['head'], bi['neck_01']])).sum(1)
cap = (headw > 0.2) & (y > 7.9) & (S > 0)
use = np.where(cap)[0]; tri = I[cap[I].all(1)]
remap = -np.ones(len(P), int); remap[use] = np.arange(len(use))
s = S[use]; s = s * s * (3 - 2 * s)
off = (0.03 + 0.22 * np.clip((y[use] - 9.2) / 1.0, 0, 1) + 0.14 * np.clip(-(z[use] - 0.3) / 1.0, 0, 1)) * s
hp = P[use] + N[use] * off[:, None]
t = remap[tri]
hood = dict(name='cap', pos=hp.round(4).tolist(), uv=[U_RED] * len(use), idx=t.ravel().tolist(), tex='br_gear.png', alpha=False, order=0,
            skinIndex=si[use].ravel().tolist(), skinWeight=sw[use].ravel().tolist())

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
        top = EY + 0.13 + 0.08 * u - 0.07 * u * u; bot = EY - 0.10 + 0.06 * u + 0.03 * u * u
        if abs(u) == 1: mid = (top + bot) / 2; top = bot = mid
        for j in range(NV + 1):
            yy = bot + (top - bot) * j / NV; xx = sg * (EX + 0.27 * u)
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
d['meshes'] += [hood, swords, lens]
json.dump(d, open(OUT, 'w')); print('hood', len(use), len(t), 'swords', len(V), len(T))
