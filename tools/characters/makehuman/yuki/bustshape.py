# 가슴 모양 다듬기 (2026-12-05, 사용자 선택: 바깥으로 퍼진 폭 줄이기, 가운데로 더 모으기, 아래쪽을 둥글게 받치기)
# python3 bustshape.py 입력.json 출력.json   (size.py로 크기, bustpos.py로 높이를 맞춘 뒤에. 티셔츠 면만 고친다: 그 아래 몸 면은 없다)
#   IN: 가운데로 모으기(폭 비율)  NARROW: 꼭대기보다 바깥쪽 면을 꼭대기 쪽으로 당겨 퍼진 폭 줄이기
#   UNDER: 꼭대기 아래쪽을 볼록하게 채우고(둥근 아랫면) 그 밑(가슴 아래 선)은 갈비뼈 쪽으로 눌러 경계를 또렷하게
# 가슴 구역과 가중치는 bustpos.py와 같다(갈비뼈 앞면 RIB_Z 1.18보다 앞으로 나온 만큼). 단위 0.1m
import json, os, sys
import numpy as np
E = lambda k, v: float(os.environ.get(k, v))
IN, NARROW, UNDER, RIB_Z = E('IN', 0.3), E('NARROW', 0.2), E('UNDER', 0.5), 1.18
ARM = ('upperarm', 'lowerarm', 'hand', 'index', 'middle', 'pinky', 'ring', 'thumb')
M = json.load(open(sys.argv[1])); arm = [i for i, b in enumerate(M['bones']) if b['name'].startswith(ARM)]
def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
for m in M['meshes']:
    if m['name'] != 'tee': continue
    P = np.array(m['pos'], float); SI = np.array(m['skinIndex']).reshape(len(P), -1); SW = np.array(m['skinWeight']).reshape(len(P), -1)
    keep = 1 - np.clip(sum(SW[:, j] * np.isin(SI[:, j], arm) for j in range(SI.shape[1])), 0, 1)
    x, y, z = P[:, 0].copy(), P[:, 1], P[:, 2].copy()
    reg = ss(2.75, 3.0, y) * (1 - ss(4.7, 5.1, y)) * keep
    w = reg * ss(RIB_Z, RIB_Z + 0.3, z)
    x = x * (1 - IN * w * ss(0.05, 0.3, np.abs(x)))                                  # 모으기
    i = int(np.argmax(np.where(reg > 0.5, z, -9))); xa, ya = abs(x[i]), y[i]          # 꼭대기
    ax = np.abs(x); w2 = reg * ss(RIB_Z - 0.1, RIB_Z + 0.15, z) * (ax > xa)
    x = np.sign(x) * np.where(ax > xa, xa + (ax - xa) * (1 - NARROW * w2), ax)        # 바깥 폭 줄이기
    t = (ya - y) / 0.75; dep = np.maximum(z - RIB_Z, 0)
    z = np.where(dep > 0, RIB_Z + dep * (1 + UNDER * reg * (0.3 * np.sin(np.pi * np.clip(t, 0, 1)) - 0.6 * ss(0.8, 1.15, t))), z)   # 아랫면 둥글게 + 아래 선 또렷하게
    P[:, 0], P[:, 2] = x, z; m['pos'] = P.tolist(); m.pop('n', None)
    print('bustshape: IN', IN, 'NARROW', NARROW, 'UNDER', UNDER, '| apex x %.2f y %.2f' % (xa, ya))
json.dump(M, open(sys.argv[2], 'w'), separators=(',', ':'))
