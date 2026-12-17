# 게임 옷 메시의 뼈 무게를 이웃끼리 고르게(2026-12-07 롱드레스: 앉을 때 치마 가운데 접힘·허리 꺾임 톱니 줄이기)
# python3 game_wsm.py 옷.json 메시이름 반복수 [윗한계y]   — 윗한계 y 아래 점만(0.8 높이에 걸쳐 서서히)
import json, sys, numpy as np
from scipy.sparse import coo_matrix
p, name, it = sys.argv[1], sys.argv[2], int(sys.argv[3]); YT = float(sys.argv[4]) if len(sys.argv) > 4 else 99
d = json.load(open(p)); m = next(x for x in d['meshes'] if x['name'] == name)
V = np.array(m['pos'], float).reshape(-1, 3); F = np.array(m['idx']).reshape(-1, 3); nv = len(V)
SI = np.array(m['skinIndex']).reshape(-1, 4).astype(int); SW = np.array(m['skinWeight'], float).reshape(-1, 4)
nb = SI.max() + 1; W = np.zeros((nv, nb))
for k in range(4): np.add.at(W, (np.arange(nv), SI[:, k]), SW[:, k])
key = np.round(V / 0.002).astype(np.int64); _, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.ravel()
e = np.r_[F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]; e = np.r_[e, e[:, ::-1], np.c_[np.arange(nv), np.arange(nv)]]
A = coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(nv, nv)).tocsr(); A.data[:] = 1
G = coo_matrix((np.ones(nv), (np.arange(nv), inv)), shape=(nv, inv.max() + 1)).tocsr(); A = A + G @ G.T; A.data[:] = 1
deg = np.asarray(A.sum(1)).ravel(); msk = np.clip((YT - V[:, 1]) / 0.8, 0, 1)[:, None]
for _ in range(it): W = W + msk * (A @ W / deg[:, None] - W)
o = np.argsort(-W, 1)[:, :4]; w = np.take_along_axis(W, o, 1); w /= w.sum(1, keepdims=True)
nested = isinstance(m['skinIndex'][0], list)
m['skinIndex'] = o.tolist() if nested else o.ravel().tolist(); m['skinWeight'] = w.round(4).tolist() if nested else w.round(4).ravel().tolist()
json.dump(d, open(p, 'w'), separators=(',', ':')); print(name, nv, '무게 고르게', it)
