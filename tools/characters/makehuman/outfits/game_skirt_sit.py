# 게임 옷의 치마가 앉을 때(허벅지 -88°) 허벅지를 덮고 따라가게 뼈 무게를 새로 짠다(2026-12-07 어려운 일 8, 정장 suit_01).
# python3 game_skirt_sit.py chars/kay/hero_game.json 옷.json 메시이름
#  까닭: slip.py 치마는 밑단까지 골반 무게가 약 50%라, 허벅지가 크게 돌면 골반 자리와 허벅지 자리의 중간으로 주저앉아 허벅지가 치마를 뚫는다.
#  방법: 엉덩이 관절 높이를 기준으로 위는 골반·허리(원래 무게에서 허벅지 몫을 골반으로), 아래는 허벅지 100%.
#        넘어가는 구간은 앞쪽(배-허벅지 접히는 곳)은 좁게 FY0~FY1, 뒤쪽(엉덩이)은 넓게 BY0~BY1(관절 높이 기준, 모델 단위 1 = 약 10cm).
#        왼·오른 허벅지는 x 위치로 부드럽게 나눔(SPREAD) → 다리 사이 천은 두 허벅지의 평균을 따라 찢어지지 않고 늘어나기만 한다.
import json, sys, os, numpy as np
E_ = lambda k, d: float(os.environ.get(k, d))
H = json.load(open(sys.argv[1])); O = json.load(open(sys.argv[2])); name = sys.argv[3]
names = [b['name'] for b in H['bones']]; NB = len(names)
J = np.array(next(b for b in H['bones'] if b['name'] == 'thigh_l')['head'], float)
m = next(x for x in O['meshes'] if x['name'] == name)
P = np.array(m['pos'], float).reshape(-1, 3); n = len(P)
si = np.array(m['skinIndex']).reshape(-1, 4); sw = np.array(m['skinWeight'], float).reshape(-1, 4)
W = np.zeros((n, NB))
for k in range(4): np.add.at(W, (np.arange(n), si[:, k]), sw[:, k])
il, ir, ip = names.index('thigh_l'), names.index('thigh_r'), names.index('pelvis')
W[:, ip] += W[:, il] + W[:, ir]; W[:, il] = 0; W[:, ir] = 0
for b in ('calf_l', 'calf_r'):
    i = names.index(b); W[:, ip] += W[:, i]; W[:, i] = 0
dy = P[:, 1] - J[1]; dz = P[:, 2] - J[2]
ss = lambda x: x * x * (3 - 2 * x)
f = ss(np.clip(0.5 + dz / (2 * E_('FB', 0.9)), 0, 1))            # 0 뒤 → 1 앞
y_hi = (1 - f) * E_('BY0', 0.3) + f * E_('FY0', 0.2)
y_lo = (1 - f) * E_('BY1', -0.9) + f * E_('FY1', -0.6)
t = ss(np.clip((y_hi - dy) / (y_hi - y_lo), 0, 1))[:, None]
sx = ss(np.clip(0.5 + P[:, 0] / E_('SPREAD', 1.8), 0, 1))
TW = np.zeros_like(W); TW[:, il] = sx; TW[:, ir] = 1 - sx
W = (1 - t) * W + t * TW
top = np.argsort(-W, 1)[:, :4]; tw = np.take_along_axis(W, top, 1); tw /= tw.sum(1, keepdims=True)
m['skinIndex'] = top.reshape(-1).tolist(); m['skinWeight'] = np.round(tw, 4).reshape(-1).tolist()
json.dump(O, open(sys.argv[2], 'w'), separators=(',', ':')); print(name, n, '점 앉는 무게로 바꿈, 허벅지 100% 점', int((t[:, 0] > .99).sum()))
