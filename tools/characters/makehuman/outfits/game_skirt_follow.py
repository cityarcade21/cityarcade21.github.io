# 게임 옷의 치마가 앉을 때 허벅지를 따라가게(2026-12-06 정장 → 카지노): 치마 점의 뼈 무게를 가까운 게임 몸 점 K개 무게의 거리 가중 평균으로 바꾼다
# python3 game_skirt_follow.py chars/kay/hero_game.json 옷.json 메시이름 [K]
import json, sys, numpy as np
from scipy.spatial import cKDTree
H = json.load(open(sys.argv[1])); O = json.load(open(sys.argv[2])); name = sys.argv[3]; K = int(sys.argv[4]) if len(sys.argv) > 4 else 8
b = next(m for m in H['meshes'] if m['name'] == 'body'); NB = len(H['bones'])
BP = np.array(b['pos'], float).reshape(-1, 3); bi = np.array(b['skinIndex']).reshape(-1, 4); bw = np.array(b['skinWeight'], float).reshape(-1, 4)
Wb = np.zeros((len(BP), NB))
for k in range(4): np.add.at(Wb, (np.arange(len(BP)), bi[:, k]), bw[:, k])
names = [x['name'] for x in H['bones']]; bad = [i for i, n in enumerate(names) if 'arm' in n or 'hand' in n or 'breast' in n]
ok = Wb[:, bad].sum(1) < 0.05   # 팔·손·가슴 점은 쓰지 않음
tree = cKDTree(BP[ok]); Wo = Wb[ok]
m = next(x for x in O['meshes'] if x['name'] == name)
P = np.array(m['pos'], float).reshape(-1, 3); d, nn = tree.query(P, k=K); w = 1 / (d + 1e-3); w /= w.sum(1, keepdims=True)
W = (Wo[nn] * w[:, :, None]).sum(1)
top = np.argsort(-W, 1)[:, :4]; tw = np.take_along_axis(W, top, 1); tw /= tw.sum(1, keepdims=True)
m['skinIndex'] = top.reshape(-1).tolist(); m['skinWeight'] = np.round(tw, 4).reshape(-1).tolist()
json.dump(O, open(sys.argv[2], 'w'), separators=(',', ':')); print(name, len(P), '점 무게 바꿈')
