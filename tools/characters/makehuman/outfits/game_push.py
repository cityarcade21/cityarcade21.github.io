# 게임 옷 한 조각을 겉면 방향(점 노멀)으로 조금 밀어낸다(2026-12-08 K 의상 16, 바니걸 망사: 굽힌 무릎·허벅지 살이 망사 사이로 뚫고 나옴).
# python3 game_push.py 옷.json 조각이름 거리(모델 단위, 1 = 약 10cm) [이 높이(y) 아래만, 위로 1 단위에 걸쳐 0으로]
import json, sys, numpy as np
p, name, d = sys.argv[1], sys.argv[2], float(sys.argv[3]); O = json.load(open(p))
m = next(x for x in O['meshes'] if x['name'] == name); nested = isinstance(m['pos'][0], list)
P = np.array(m['pos'], float).reshape(-1, 3); I = np.array(m['idx']).reshape(-1, 3)
N = np.zeros_like(P); fn = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]])
for k in range(3): np.add.at(N, I[:, k], fn)
N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
w = np.clip(float(sys.argv[4]) - P[:, 1], 0, 1) if len(sys.argv) > 4 else np.ones(len(P)); P += N * (d * w)[:, None]
m['pos'] = np.round(P, 5).tolist() if nested else np.round(P, 5).ravel().tolist()
json.dump(O, open(p, 'w'), separators=(',', ':')); print(name, len(P), '점을', d, '밀어냄')
