# 참나무 인물 OAK 몸 다듬기(칠하기 전): python3 shape_oak.py <r.json> <출력.json>
# 사람 티를 줄인다: 근육 굴곡 펴기(줄기처럼), 귀 없애기, 코 낮추기, 입술 펴기, 머리 위를 늘려 줄기 끝처럼
import sys, json, os, numpy as np
d = json.load(open(sys.argv[1])); OUT = sys.argv[2]
B = [b['name'] for b in d['bones']]
m = [x for x in d['meshes'] if x['name'] == 'body'][0]
P = np.array(m['pos']); I = np.array(m['idx']).reshape(-1, 3)
si = np.array(m['skinIndex']).reshape(-1, 4); sw = np.array(m['skinWeight']).reshape(-1, 4)
LOOK = dict(smooth=20, puff=0.16, nose=0.1, head=1.45, headw=0.14, cheek=0.0, lip=14, seam=8.93, lid=25, toes=25, footw=1.22)   # 몸은 B(굵은 줄기, 2026-12-12 사용자 선택)
if os.environ.get('OAK_LOOK'): LOOK.update({k: v for k, v in json.load(open(os.environ['OAK_LOOK'])).items() if k in LOOK})
wsum = lambda pred: (sw * np.array([pred(n) for n in B])[si]).sum(1)
W_fing = wsum(lambda n: n.startswith(('index', 'middle', 'ring', 'pinky', 'thumb', 'hand')))
key = np.round(P, 4); uk, first, inv = np.unique(key, axis=0, return_index=True, return_inverse=True); inv = inv.ravel()
Q = P[first].copy(); T = inv[I]
nb = [set() for _ in Q]
for a, b, c in T: nb[a].update((b, c)); nb[b].update((a, c)); nb[c].update((a, b))
nbl = [np.array(list(s)) for s in nb]
def normals(Q):
    n = np.zeros_like(Q); fn = np.cross(Q[T[:, 1]] - Q[T[:, 0]], Q[T[:, 2]] - Q[T[:, 0]])
    for k in range(3): np.add.at(n, T[:, k], fn)
    return n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-9)
def smooth(Q, w, it, lam=0.5):
    idx = np.where(w > 0.01)[0]
    for _ in range(it):
        A = np.array([Q[nbl[i]].mean(0) for i in idx]); Q[idx] += lam * w[idx, None] * (A - Q[idx])
    return Q
x, y, z = Q.T; fing = W_fing[first]
# 귀: 옆으로 나온 것을 머리 옆면까지 밀어 넣고 편다
ear = (y > 9.05) & (y < 10.25) & (z < 0.8) & (np.abs(x) > 0.72) & (fing < 0.1) & (y > 8.4)
Q[ear, 0] = np.sign(x[ear]) * (0.72 + (np.abs(x[ear]) - 0.72) * 0.08)
earz = (y > 8.95) & (y < 10.35) & (z < 0.95) & (z > -0.3) & (np.abs(x) > 0.55) & (fing < 0.1)
Q = smooth(Q, earz.astype(float), 12)
# 코: 낮은 옹이처럼
x, y, z = Q.T
nose = (np.abs(x) < 0.34) & (y > 9.05) & (y < 9.8) & (z > 1.5)
Q[nose, 2] = 1.5 + (z[nose] - 1.5) * LOOK['nose']
Q = smooth(Q, ((np.abs(x) < 0.5) & (y > 8.95) & (y < 9.65) & (z > 1.15)).astype(float), 14)
# 입술: 벌어진 틈을 입 줄로 모으고 편다
x, y, z = Q.T
mk = (np.abs(x) < 0.45) & (z > 0.9) & (np.abs(y - LOOK['seam']) < 0.16) & (fing < 0.1)
fw = np.clip((0.16 - np.abs(y[mk] - LOOK['seam'])) / 0.09, 0, 1)
Q[mk, 1] = LOOK['seam'] + (y[mk] - LOOK['seam']) * (1 - 0.8 * fw)
x, y, z = Q.T
Q = smooth(Q, ((np.abs(x) < 0.6) & (y > 8.55) & (y < 9.2) & (z > 1.0)).astype(float), LOOK['lip'])
# 볼: 통통하게
if LOOK['cheek']:
    x, y, z = Q.T; g = np.exp(-(((np.abs(x) - 0.42) / 0.3) ** 2 + ((y - 9.12) / 0.32) ** 2)) * (z > 0.9) * (y > 8.5) * (fing < 0.1)
    Q += normals(Q) * (LOOK['cheek'] * g)[:, None]
# 눈꺼풀 선 펴기(검은 눈판 옆으로 비치지 않게), 발가락을 뭉툭한 뿌리 끝처럼
x, y, z = Q.T
Q = smooth(Q, ((np.abs(np.abs(x) - 0.31) < 0.3) & (np.abs(y - 9.765) < 0.24) & (z > 1.0)).astype(float), LOOK['lid'])
W_toe = wsum(lambda n: n.startswith('ball'))[first]
Q = smooth(Q, np.clip(W_toe * 2, 0, 1), LOOK['toes'])
# 몸: 근육 굴곡 펴고 조금 부풀림(손·발끝·머리는 빼고)
x, y, z = Q.T
w = np.clip((8.6 - y) / 0.4, 0, 1) * (1 - np.clip(fing * 2, 0, 1)) * np.clip((y + 7.0) / 0.4, 0, 1)
Q0 = Q.copy(); Q = smooth(Q, w, LOOK['smooth'])
Q += normals(Q) * (LOOK['puff'] * w)[:, None]
# 발: 옆으로 넓혀 밑동처럼
x, y, z = Q.T; W_ft = np.clip(wsum(lambda n: n.startswith(('foot', 'ball')))[first] * 1.5, 0, 1)
for sg in (1, -1):
    k = (x * sg > 0) & (W_ft > 0); cxf = np.average(x[k], weights=W_ft[k])
    Q[k, 0] = cxf + (x[k] - cxf) * (1 + (LOOK['footw'] - 1) * W_ft[k])
# 머리 위: 늘리고 조금 넓힘(줄기 끝)
x, y, z = Q.T; hd = (y > 10.0) & (np.abs(x) < 1.2) & (fing < 0.1)
t = np.clip((y[hd] - 10.0) / 1.0, 0, 1)
Q[hd, 1] = 10.0 + (y[hd] - 10.0) * LOOK['head']
Q[hd, 0] *= 1 + LOOK['headw'] * t; Q[hd, 2] = 0.55 + (z[hd] - 0.55) * (1 + LOOK['headw'] * t)
m['pos'] = Q[inv].round(4).tolist()
d['meshes'] = [mm for mm in d['meshes'] if mm['name'] not in ('teeth', 'tongue')]
m['mat'] = dict(roughness=1.0)
json.dump(d, open(OUT, 'w')); print('shape ok', len(Q))
