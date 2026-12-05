# 가슴 위치를 위로, 안쪽으로 (2026-12-05, 사용자 "가슴 위치가 좀더 위로 그리고 좀더 안쪽으로 모이게")
# python3 bustpos.py 입력.json 출력.json   (finish.sh까지 끝난 모델에. 케이의 size.py는 건드리지 않는다)
# 방법: size.py와 비슷한 가슴 구역(높이 2.75~5.1, 티셔츠 밑단 바로 위부터, 갈비뼈 앞면 RIB_Z 1.18보다 앞, 팔 제외)에서 앞으로 나온 만큼(가중치)에 비례해
#       위로 UP(0.15 = 약 1.3cm)만큼 올리고, 가운데 쪽으로 IN(0.1 = 폭의 10%)만큼 모은다. 몸과 티셔츠를 같이 옮긴다. 단위 0.1m
import json, os, sys
import numpy as np
E = lambda k, v: float(os.environ.get(k, v))
UP, IN, RIB_Z, DEPTH, APEX = E('UP', 0.15), E('IN', 0.10), 1.18, E('DEPTH', 0.3), E('APEX', 3.55)
ARM = ('upperarm', 'lowerarm', 'hand', 'index', 'middle', 'pinky', 'ring', 'thumb')
M = json.load(open(sys.argv[1])); arm = [i for i, b in enumerate(M['bones']) if b['name'].startswith(ARM)]
def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
for m in M['meshes']:
    if m['name'] not in ('body', 'tee'): continue
    P = np.array(m['pos'], float); SI = np.array(m['skinIndex']).reshape(len(P), -1); SW = np.array(m['skinWeight']).reshape(len(P), -1)
    keep = 1 - np.clip(sum(SW[:, j] * np.isin(SI[:, j], arm) for j in range(SI.shape[1])), 0, 1)
    x, y, z = P[:, 0], P[:, 1], P[:, 2]
    w = ss(2.75, 3.0, y) * (1 - ss(4.7, 5.1, y)) * keep * ss(RIB_Z, RIB_Z + DEPTH, z)
    # 올리기는 앞면 전체를 높이에 따라 매끈하게 민다(가슴 꼭대기 높이 APEX에서 UP만큼, 밑단과 목둘레에서는 0). 처음에는 앞으로 나온 점만 올렸는데, 5cm를 올리자 면이 접혀 선반처럼 꺾였다
    g = np.where(y < APEX, ss(2.75, APEX, y), 1 - ss(APEX, 5.1, y)) * ss(0.7, 1.15, z) * keep
    P[:, 1] = y + UP * g; P[:, 0] = x * (1 - IN * w * ss(0.05, 0.3, np.abs(x)))
    m['pos'] = P.tolist(); m.pop('n', None)
    print('bustpos:', m['name'], 'moved', int((w > 0.05).sum()), 'apex z', round(float(z[w > 0].max()), 2) if (w > 0).any() else None)
json.dump(M, open(sys.argv[2], 'w'), separators=(',', ':'))
