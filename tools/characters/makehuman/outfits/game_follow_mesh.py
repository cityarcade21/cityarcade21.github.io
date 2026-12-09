# 게임 옷: 한 조각(재킷 밑단 등)의 아래쪽 점이 다른 조각(치마)과 같은 뼈 무게를 따르게 한다(2026-12-08 K 의상 16, 승무원 유니폼).
# 까닭: 치마를 앉기 무게(game_skirt_sit.py)로 바꾸면 엉덩이 쪽 치마가 허벅지를 따라 부풀어, 골반만 따르는 재킷 뒷단을 뚫고 나온다.
# python3 game_follow_mesh.py chars/kay/hero_game.json 옷.json 따를조각 기준조각   (환경 Y0 위는 그대로, Y1 아래는 기준조각 무게 100%, 높이는 엉덩이 관절 기준 모델 단위)
import json, sys, os, numpy as np
from scipy.spatial import cKDTree
E = lambda k, d: float(os.environ.get(k, d)); Y0, Y1 = E('Y0', 1.2), E('Y1', 0.2)
H = json.load(open(sys.argv[1])); p = sys.argv[2]; O = json.load(open(p)); a, b = sys.argv[3], sys.argv[4]
names = [x['name'] for x in H['bones']]; NB = len(names)
J = np.array(next(x for x in H['bones'] if x['name'] == 'thigh_l')['head'], float)
def W_(m):
    P = np.array(m['pos'], float).reshape(-1, 3); SI = np.array(m['skinIndex']).reshape(-1, 4).astype(int); SW = np.array(m['skinWeight'], float).reshape(-1, 4)
    W = np.zeros((len(P), NB))
    for k in range(4): np.add.at(W, (np.arange(len(P)), SI[:, k]), SW[:, k])
    return P, W
A = next(x for x in O['meshes'] if x['name'] == a); Bm = next(x for x in O['meshes'] if x['name'] == b)
PA, WA = W_(A); PB, WB = W_(Bm)
d, nn = cKDTree(PB).query(PA, k=4); w = 1 / (d + 1e-4); w /= w.sum(1, keepdims=True)
WT = (WB[nn] * w[..., None]).sum(1)
t = np.clip((Y0 - (PA[:, 1] - J[1])) / (Y0 - Y1), 0, 1); t = t * t * (3 - 2 * t)
arm = WA[:, [i for i, n in enumerate(names) if any(k in n for k in ('arm', 'hand', 'clavicle', 'thumb', 'index', 'middle', 'ring', 'pinky'))]].sum(1)
t *= np.clip(1 - arm / 0.1, 0, 1)   # 소매(팔 뼈 무게가 있는 점)는 그대로
W = WA * (1 - t[:, None]) + WT * t[:, None]
top = np.argsort(-W, 1)[:, :4]; tw = np.take_along_axis(W, top, 1); tw /= tw.sum(1, keepdims=True)
nested = isinstance(A['skinIndex'][0], list)
A['skinIndex'] = top.tolist() if nested else top.ravel().tolist(); A['skinWeight'] = np.round(tw, 4).tolist() if nested else np.round(tw, 4).ravel().tolist()
json.dump(O, open(p, 'w'), separators=(',', ':'))
print(a, len(PA), '점 중', int((t > 0).sum()), '점이', b, '무게를 따름')
