# 야구 저지를 바지 속에 넣어 입기(2026-12-08 K 의상 18): 저지 아랫부분(y < Y1)을 몸 겉 D만큼으로 당기고
# (바지는 몸에서 0.07 떠 있으니 그 안), Y0 아래 삼각형은 잘라 낸다.
# 사용: Y0=2.2 Y1=2.85 D=0.03 python3 bb_tuck.py base.json 저지.json 출력.json
import json, sys, os, numpy as np
from scipy.spatial import cKDTree
base, src, out = sys.argv[1:4]
E = lambda k, d: float(os.environ.get(k, d))
Y0, Y1, D = E('Y0', 2.2), E('Y1', 2.85), E('D', 0.03)
bm = json.load(open(base))['meshes'][0]
B = np.array(bm['pos']).reshape(-1, 3); BN = np.array(bm['n']).reshape(-1, 3)
d = json.load(open(src)); m = d['meshes'][0]
P = np.array(m['pos'], float).reshape(-1, 3); F = np.array(m['idx']).reshape(-1, 3)
tr = cKDTree(B); low = P[:, 1] < Y1
dist, ii = tr.query(P[low], k=6)
w = 1 / (dist + 1e-4); w /= w.sum(1, keepdims=True)
b = (B[ii] * w[..., None]).sum(1); n = (BN[ii] * w[..., None]).sum(1); n /= np.linalg.norm(n, axis=1, keepdims=True)
cur = np.sum((P[low] - b) * n, 1)                     # 지금 몸에서 떠 있는 거리
t = np.clip((Y1 - P[low, 1]) / (Y1 - 2.5), 0, 1); t = t * t * (3 - 2 * t)
tgt = cur + (np.minimum(cur, D) - cur) * t
P[low] = P[low] + n * (tgt - cur)[:, None]
keep = P[F, 1].max(1) > Y0; F = F[keep]
used = np.unique(F); mp = -np.ones(len(P), int); mp[used] = np.arange(len(used)); nv = len(P)
m['pos'] = [round(v, 4) for v in P.ravel()]
for k in ('pos', 'uv', 'n', 'skinIndex', 'skinWeight', 'col'):
    if k not in m: continue
    a = np.array(m[k]); sh = a.shape; a = a.reshape(nv, -1)[used]; a = a.reshape(-1) if len(sh) == 1 else a
    m[k] = np.round(a, 4).tolist() if a.dtype.kind == 'f' else a.tolist()
m['idx'] = mp[F].reshape(-1).tolist()
print('저지 점', nv, '->', len(used), '당긴 점', low.sum())
json.dump(d, open(out, 'w'), separators=(',', ':'))
