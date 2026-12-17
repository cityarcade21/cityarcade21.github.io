# 게임 옷 치마: 앉을 때 종아리 뒤가 치마 뒤판을 뚫는 것 고치기(2026-12-07 롱드레스, 어려운 일 8)
# 까닭: 무릎 아래 무게를 고르게 펴면서(game_wsm) 뒤판도 허벅지→종아리로 아주 천천히 바뀌어(y -1.5~-5), 무릎을 굽히면 뒤판이 종아리보다 덜 꺾여 종아리 살이 뚫고 나왔다.
# 고침: 뒤쪽 점은 몸처럼 무릎 높이에서 짧게 바뀌게 한다(YA 위는 허벅지, YB 아래는 종아리). 앞쪽은 그대로(무릎 위로 부드럽게 덮임). 앞↔뒤는 z로 서서히. 왼·오른 몫과 다리 무게 합은 그대로.
# python3 game_calf_back.py chars/kay/hero_game.json 옷.json 메시이름   (환경 YA=-2.6 YB=-3.6 ZB0=0.0 ZB1=0.5)
import json, sys, os, numpy as np
H = json.load(open(sys.argv[1])); p = sys.argv[2]; O = json.load(open(p)); name = sys.argv[3]
E = lambda k, d: float(os.environ.get(k, d)); YA, YB, ZB0, ZB1 = E('YA', -2.6), E('YB', -3.6), E('ZB0', 0.0), E('ZB1', 0.5)
names = [b['name'] for b in H['bones']]; bi = {n: i for i, n in enumerate(names)}
m = next(x for x in O['meshes'] if x['name'] == name); nested = isinstance(m['skinIndex'][0], list)
P = np.array(m['pos'], float).reshape(-1, 3); SI = np.array(m['skinIndex']).reshape(-1, 4).astype(int); SW = np.array(m['skinWeight'], float).reshape(-1, 4)
W = np.zeros((len(P), len(names)))
for k in range(4): np.add.at(W, (np.arange(len(P)), SI[:, k]), SW[:, k])
ss = lambda t: t * t * (3 - 2 * t); n = 0
g = 1 - ss(np.clip((P[:, 2] - ZB0) / (ZB1 - ZB0), 0, 1))           # 뒤쪽 정도(앞 0 → 뒤 1)
cs = ss(np.clip((YA - P[:, 1]) / (YA - YB), 0, 1))                 # 몸처럼 짧게 바뀌는 종아리 몫
for s in ('l', 'r'):
    t, c = bi['thigh_' + s], bi['calf_' + s]; tot = W[:, t] + W[:, c]; cur = np.where(tot > 1e-6, W[:, c] / np.maximum(tot, 1e-6), 0)
    new = g * cs + (1 - g) * cur; sel = (tot > 1e-4) & (g > 0) & (P[:, 1] < YA + 1.5)
    W[sel, c] = (tot * new)[sel]; W[sel, t] = (tot * (1 - new))[sel]; n += int(sel.sum())
o = np.argsort(-W, 1)[:, :4]; w4 = np.take_along_axis(W, o, 1); w4 /= w4.sum(1, keepdims=True)
m['skinIndex'] = o.tolist() if nested else o.ravel().tolist(); m['skinWeight'] = w4.round(4).tolist() if nested else w4.round(4).ravel().tolist()
json.dump(O, open(p, 'w'), separators=(',', ':')); print(name, '뒤판 종아리 무게 바꿈', n)
