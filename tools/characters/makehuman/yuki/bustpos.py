# 가슴 위치를 위로, 안쪽으로 (2026-12-05, 사용자 "가슴 위치가 좀더 위로 그리고 좀더 안쪽으로 모이게")
# python3 bustpos.py 입력.json 출력.json   (finish.sh까지 끝난 모델에. 케이의 size.py는 건드리지 않는다)
# 방법: size.py와 비슷한 가슴 구역(높이 2.75~5.1, 티셔츠 밑단 바로 위부터, 갈비뼈 앞면 RIB_Z 1.18보다 앞, 팔 제외)에서 앞으로 나온 만큼(가중치)에 비례해
#       위로 UP(0.15 = 약 1.3cm)만큼 올리고, 가운데 쪽으로 IN(0.1 = 폭의 10%)만큼 모은다. 몸과 티셔츠를 같이 옮긴다. 단위 0.1m
import json, os, sys
import numpy as np
E = lambda k, v: float(os.environ.get(k, v))
UP, IN, RIB_Z, DEPTH = E('UP', 0.15), E('IN', 0.10), 1.18, E('DEPTH', 0.3)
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
    P[:, 1] = y + UP * w; P[:, 0] = x * (1 - IN * w * ss(0.05, 0.3, np.abs(x)))
    m['pos'] = P.tolist(); m.pop('n', None)
    print('bustpos:', m['name'], 'moved', int((w > 0.05).sum()), 'apex z', round(float(z[w > 0].max()), 2) if (w > 0).any() else None)
json.dump(M, open(sys.argv[2], 'w'), separators=(',', ':'))
