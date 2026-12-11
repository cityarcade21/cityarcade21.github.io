# 베가 머리 줄·은판·어깨 덮개 더하기: python3 gear_vega.py <r.json> <출력.json> <출력폴더>
# crest: 머리 가운데 살갗을 부풀린 흰 줄. plate: 머리 오른쪽(-x) 얇은 은판. gear: 왼어깨 덮개(공) + 호박색 점. 그림 vg_gear.png(은|강철|호박|흰)
import sys, json, os, numpy as np
from PIL import Image
d = json.load(open(sys.argv[1])); OUT = sys.argv[2]; OD = sys.argv[3]
B = [b['name'] for b in d['bones']]; bi = {n: i for i, n in enumerate(B)}; BH = {b['name']: np.array(b['head']) for b in d['bones']}
m = [x for x in d['meshes'] if x['name'] == 'body'][0]
P = np.array(m['pos']); I = np.array(m['idx']).reshape(-1, 3)
si = np.array(m['skinIndex']).reshape(-1, 4); sw = np.array(m['skinWeight']).reshape(-1, 4)
U_SIL, U_STL, U_AMB, U_WHT = [0.125, 0.5], [0.375, 0.5], [0.625, 0.5], [0.875, 0.5]
LOOK = dict(body='suit', crest=0.2, crestH=0.16, crestcol='w', plate=1)
if os.environ.get('VG_LOOK'): LOOK.update(json.load(open(os.environ['VG_LOOK'])))
g = np.zeros((8, 32, 3), np.uint8); g[:, :8] = [176, 184, 198]; g[:, 8:16] = [62, 68, 82]; g[:, 16:24] = LOOK.get('trim', [255, 190, 70]); g[:, 24:] = [244, 241, 250]
Image.fromarray(g).save(OD + '/vg_gear.png')
key = np.round(P, 4); _, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.ravel()
nrm = np.zeros((inv.max() + 1, 3)); fn = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]])
for k in range(3): np.add.at(nrm, inv[I[:, k]], fn)
nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-9; N = nrm[inv]
x, y, z = P.T; hd = (sw * (si == bi['head'])).sum(1) > 0.5

def shell(sel, off, uv, name, smooth=6):
    use = np.where(sel)[0]; tri = I[sel[I].all(1)]; remap = -np.ones(len(P), int); remap[use] = np.arange(len(use))
    hp = P[use] + N[use] * off[use][:, None]
    ku = inv[use]; uk, kinv = np.unique(ku, return_inverse=True); tr_ = kinv[remap[tri]]
    nb = [set() for _ in uk]
    for a_, b_, c_ in tr_:
        nb[a_].update((b_, c_)); nb[b_].update((a_, c_)); nb[c_].update((a_, b_))
    Q = np.zeros((len(uk), 3)); np.add.at(Q, kinv, hp); Q /= np.bincount(kinv)[:, None]
    for _ in range(smooth):
        A = np.array([Q[list(n)].mean(0) if n else Q[i] for i, n in enumerate(nb)]); Q = Q + 0.4 * (A - Q)
    return dict(name=name, pos=Q[kinv].round(4).tolist(), uv=[uv] * len(use), idx=remap[tri].ravel().tolist(), tex='vg_gear.png', alpha=False, order=0,
                skinIndex=si[use].ravel().tolist(), skinWeight=sw[use].ravel().tolist())
out = []
# 흰 줄: 이마 위에서 정수리 넘어 목덜미까지
cw = LOOK['crest']
on = hd & (np.abs(x) < cw + 0.1) & (((z > 0.2) & (y > 8.62)) | ((z <= 0.2) & (y > 7.65)))
prof = np.clip((cw + 0.06 - np.abs(x)) / 0.07, 0, 1) * np.clip((y - np.where(z > 0.2, 8.62, 7.65)) / 0.25, 0, 1)
out.append(shell(on, 0.02 + LOOK['crestH'] * prof, U_WHT if LOOK['crestcol'] == 'w' else U_AMB, 'crest', 3))
if LOOK['plate']:
    lim = 8.34 + 0.75 * np.clip(z - 0.35, 0, 2) - 0.3 * np.clip(-z, 0, 1)
    px_ = np.abs(x) if LOOK['plate'] == 2 else -x
    on = hd & (px_ > cw + 0.02) & (y > lim - 0.04) & (y > 7.92)
    out.append(shell(on, 0.045 * np.clip((y - lim + 0.04) / 0.1, 0.3, 1), U_SIL, 'plate', 8))
# 어깨 덮개: 공 + 호박색 점
def sphere(c, r, uv, V, T, UVs, n=10):
    o = len(V)
    for i in range(n + 1):
        th = np.pi * i / n
        for j in range(n * 2):
            ph = np.pi * j / n; V.append(c + r * np.array([np.sin(th) * np.cos(ph), np.cos(th), np.sin(th) * np.sin(ph)])); UVs.append(uv)
    for i in range(n):
        for j in range(n * 2):
            a = o + i * n * 2 + j; b = o + i * n * 2 + (j + 1) % (n * 2); T += [(a, b, a + n * 2), (b, b + n * 2, a + n * 2)]
for sg in ((1, -1) if LOOK['body'] != 'suit' else (1,)):
    V, T, UVs = [], [], []
    cen = BH['upperarm_l'] * np.array([sg, 1, 1]) + np.array([0.12 * sg, 0.05, 0]); c2 = cen + np.array([0.12 * sg, 0.05, 0.47])
    sphere(cen, 0.56, U_STL, V, T, UVs); sphere(c2, 0.15, U_AMB, V, T, UVs, 6)
    V = np.array(V); T = np.array(T)
    for k, (a, b, c) in enumerate(T):
        cc = cen if a < 11 * 20 else c2; n_ = np.cross(V[b] - V[a], V[c] - V[a])
        if np.dot(n_, (V[a] + V[b] + V[c]) / 3 - cc) < 0: T[k] = (a, c, b)
    ua = bi['upperarm_l' if sg > 0 else 'upperarm_r']
    out.append(dict(name='gear' if sg > 0 else 'gear2', pos=V.round(4).tolist(), uv=UVs, idx=T.ravel().tolist(), tex='vg_gear.png', alpha=False, order=0,
                    skinIndex=[ua, 0, 0, 0] * len(V), skinWeight=[1, 0, 0, 0] * len(V)))
for mm in d['meshes']:
    if mm['name'] == 'shoes':
        sp_ = np.array(mm['pos']); top = sp_[:, 1].max(); k = sp_[:, 1] > top - 0.3; sp_[k, 1] += 0.22 * np.clip((sp_[k, 1] - top + 0.3) / 0.25, 0, 1); mm['pos'] = sp_.round(4).tolist()
d['meshes'] += out
json.dump(d, open(OUT, 'w')); print('gear', [(o['name'], len(o['pos'])) for o in out])
