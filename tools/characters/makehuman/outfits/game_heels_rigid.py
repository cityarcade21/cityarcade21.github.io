# 게임 옷 하이힐 발목 윗단 고치기(2026-12-08 K 의상 16): 하이힐 옷은 발을 40° 세우는데(heel.foot) 구두 윗단이 발목 살과 다르게 움직여 뾰족하게 솟았다.
# 고침: 발목 관절(foot 뼈 머리) 높이 근처 위 점은 가장 가까운 게임 몸 점의 뼈 무게를 그대로 쓰고(살과 같이 움직임), 아래는 발(종아리 몫은 발로).
# python3 game_heels_rigid.py chars/kay/hero_game.json 옷.json [조각이름=heels]   (환경 Y0=-0.35 Y1=0.05: 발목 관절 기준 섞는 구간, 모델 단위)
import json, sys, os, numpy as np
from scipy.spatial import cKDTree
H = json.load(open(sys.argv[1])); p = sys.argv[2]; O = json.load(open(p)); name = sys.argv[3] if len(sys.argv) > 3 else 'heels'
E = lambda k, d: float(os.environ.get(k, d)); Y0, Y1 = E('Y0', -0.35), E('Y1', 0.05)
names = [b['name'] for b in H['bones']]; bi = {n: i for i, n in enumerate(names)}; NB = len(names)
fy = next(b for b in H['bones'] if b['name'] == 'foot_l')['head'][1]
def Wm(m):
    P = np.array(m['pos'], float).reshape(-1, 3); SI = np.array(m['skinIndex']).reshape(-1, 4).astype(int); SW = np.array(m['skinWeight'], float).reshape(-1, 4)
    W = np.zeros((len(P), NB))
    for k in range(4): np.add.at(W, (np.arange(len(P)), SI[:, k]), SW[:, k])
    return P, W
m = next(x for x in O['meshes'] if x['name'] == name); nested = isinstance(m['skinIndex'][0], list)
P, W = Wm(m); PB, WB = Wm(next(x for x in H['meshes'] if x['name'] == 'body'))
for s in 'lr': W[:, bi['foot_' + s]] += W[:, bi['calf_' + s]]; W[:, bi['calf_' + s]] = 0
d, nn = cKDTree(PB).query(P, k=3); w = 1 / (d + 1e-3); w /= w.sum(1, keepdims=True); WS = (WB[nn] * w[..., None]).sum(1)
t = np.clip((P[:, 1] - fy - Y0) / (Y1 - Y0), 0, 1); t = t * t * (3 - 2 * t)
W = W * (1 - t[:, None]) + WS * t[:, None]
top = np.argsort(-W, 1)[:, :4]; tw = np.take_along_axis(W, top, 1); tw /= tw.sum(1, keepdims=True)
m['skinIndex'] = top.tolist() if nested else top.ravel().tolist(); m['skinWeight'] = np.round(tw, 4).tolist() if nested else np.round(tw, 4).ravel().tolist()
json.dump(O, open(p, 'w'), separators=(',', ':')); print(name, int((t > 0).sum()), '점이 발목 살 무게를 따름')
