# 게임 옷 'skin'(Room1009 몸에서 잘라 온 살) 중 비치는 조각(망사) 가까운 점을 안쪽으로 밀어 망사 밖으로 살이 뚫지 않게(2026-12-08 K 의상 16, 바니걸)
# python3 game_skin_under.py 옷.json 비치는조각이름 [가까움 0.3] [밀기 0.06]
import json, sys, numpy as np
from scipy.spatial import cKDTree
p, nm = sys.argv[1], sys.argv[2]; R = float(sys.argv[3]) if len(sys.argv) > 3 else .3; D = float(sys.argv[4]) if len(sys.argv) > 4 else .06
O = json.load(open(p)); net = next(m for m in O['meshes'] if m['name'] == nm); sk = next(m for m in O['meshes'] if m['name'] == 'skin'); nested = isinstance(sk['pos'][0], list)
P = np.array(sk['pos'], float).reshape(-1, 3); I = np.array(sk['idx']).reshape(-1, 3)
N = np.zeros_like(P); fn = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]])
for k in range(3): np.add.at(N, I[:, k], fn)
N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
d, _ = cKDTree(np.array(net['pos']).reshape(-1, 3)).query(P); w = np.clip(1 - d / R, 0, 1) ** .5
P -= N * (D * w)[:, None]
sk['pos'] = np.round(P, 5).tolist() if nested else np.round(P, 5).ravel().tolist()
json.dump(O, open(p, 'w'), separators=(',', ':')); print('skin', int((w > 0).sum()), '점을 안쪽으로')
