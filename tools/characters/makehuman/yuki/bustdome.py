# 가슴을 매끈한 둥근 모양으로 새로 올리기 (2026-12-05, 사용자 "가슴 부분 다시 다듬기")
# 예전 방식(size → bustpos → bustshape WIDTH)은 점을 좌우·위아래로 당겨 모아 면이 구겨지고 주름(골)이 생겼다. 여기서는 점의 좌우·높이는 그대로 두고 앞뒤(z)만 정한다
# python3 bustdome.py 입력.json 출력.json   (입력: teefine.py로 티셔츠 면을 나눈 모델. size.py·bustpos.py·bustshape.py 대신 쓴다)
# 1) 가슴 구역을 갈비뼈 앞면(RIB_Z)까지 평평하게(size.py의 BUST=0과 같은 식)  2) 좌우에 둥근 봉우리를 올림  3) 봉우리 사이에 티셔츠가 걸친 다리(BRIDGE)  4) 이음매만 살짝 고르게
#   H 나온 깊이, RX 밑넓이 반지름, UPK·DNK 위·아래 반지름 배율(위가 길면 물방울 꼴), XC·YC 꼭대기 자리, POW 클수록 봉긋(가장자리 완만), BRIDGE 0~1, FIT 아래 선 눌러 주기. 단위 0.1m
import json, os, sys
import numpy as np
E = lambda k, v: float(os.environ.get(k, v))
H, RX, UPK, DNK, XC, YC, POW, BR, FIT, RIB_Z = E('H', 0.41), E('RX', 0.45), E('UPK', 1.5), E('DNK', 0.95), E('XC', 0.63), E('YC', 3.49), E('POW', 1.5), E('BRIDGE', 0.3), E('FIT', 0), 1.18
ARM = ('upperarm', 'lowerarm', 'hand', 'index', 'middle', 'pinky', 'ring', 'thumb')
M = json.load(open(sys.argv[1])); arm = [i for i, b in enumerate(M['bones']) if b['name'].startswith(ARM)]
def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
for m in M['meshes']:
    if m['name'] != 'tee': continue
    P = np.array(m['pos'], float); SI = np.array(m['skinIndex']).reshape(len(P), -1); SW = np.array(m['skinWeight']).reshape(len(P), -1)
    keep = 1 - np.clip(sum(SW[:, j] * np.isin(SI[:, j], arm) for j in range(SI.shape[1])), 0, 1)
    x, y, z = P[:, 0], P[:, 1], P[:, 2].copy()
    reg = ss(2.75, 3.0, y) * (1 - ss(4.7, 5.1, y)) * keep; front = z > RIB_Z
    z = np.where(front, RIB_Z + (z - RIB_Z) * (1 - reg), z)                       # 1) 평평하게
    ry = RX * np.where(y > YC, UPK, DNK); v = (y - YC) / ry
    def dome(u): r2 = np.clip(u * u + v * v, 0, 1); return (1 - r2) ** POW
    ax = np.abs(x); d = dome((ax - XC) / RX)
    b = BR * np.clip(1 - v * v, 0, 1) ** POW * (1 - ss(XC - 0.15, XC + 0.05, ax)); d = (d ** 4 + b ** 4) ** 0.25   # 3) 사이 다리(부드럽게 합침: 그냥 큰 쪽을 고르면 이음매가 울퉁불퉁)
    z = np.where(front, z + H * d * reg, z)
    if FIT: z = np.where(front, z - FIT * 0.1 * reg * ss(0.9, 1.3, -v) * (1 - ss(1.3, 2.2, -v)), z)   # 아래 선 또렷하게
    key = {}; rep = np.array([key.setdefault(tuple(np.round(q, 4)), j) for j, q in enumerate(P)]); F = rep[np.array(m['idx']).reshape(-1, 3)]
    for _ in range(int(E('SMOOTH', 6))):                                           # 4) 이음매 고르기(봉우리 꼭대기는 덜)
        acc = np.zeros(len(P)); cnt = np.zeros(len(P))
        for a_, b_ in ((0, 1), (1, 2), (2, 0)):
            np.add.at(acc, F[:, a_], z[F[:, b_]]); np.add.at(cnt, F[:, a_], 1); np.add.at(acc, F[:, b_], z[F[:, a_]]); np.add.at(cnt, F[:, b_], 1)
        zs = np.where(cnt > 0, acc / np.maximum(cnt, 1), z)[rep]; k_ = 0.5 * reg * front; z = z + (zs - z) * k_; z = z[rep]
    k = front & (reg > 0.5); pk = (z[k] - RIB_Z).max(); z = np.where(front, z + (z - RIB_Z).clip(0) * (H / pk - 1) * reg * d, z)   # 고르며 깎인 꼭대기 깊이를 H로 되돌림
    P[:, 2] = z; m['pos'] = P.tolist(); m.pop('n', None)
    print('bustdome: H', H, 'RX', RX, 'apex z %.2f' % z[reg > 0.5].max())
json.dump(M, open(sys.argv[2], 'w'), separators=(',', ':'))
