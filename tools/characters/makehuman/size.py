# 가슴·엉덩이 크기 조절 (2026-12-04 사용자: 가슴과 엉덩이를 지금의 90%로)
# python3 size.py 입력.json 출력.json   (환경 변수 BUST, BUTT: 1이면 그대로, 0.9면 90%)
# 몸에서 튀어나온 깊이(z)만 줄인다. 기준면보다 앞(가슴) 또는 뒤(엉덩이)로 나온 만큼에 비율을 곱해서 모양은 그대로 작아진다.
#   가슴: 티셔츠의 가슴 아래 갈비뼈 앞면 깊이(RIB_Z 1.18) 앞쪽, 높이 3.0~5.0
#   엉덩이: 허리 뒤·허벅지 뒤 깊이(-0.2) 뒤쪽, 높이 -1.2~2.4 (몸과 반바지)
import json, os, sys
import numpy as np

SRC, DST = sys.argv[1], sys.argv[2]
BUST = float(os.environ.get('BUST', '0.9'))
BUTT = float(os.environ.get('BUTT', '0.9'))
RIB_Z, BACK_Z = 1.18, -0.2
ARM = ('upperarm', 'lowerarm', 'hand', 'index', 'middle', 'pinky', 'ring', 'thumb')
M = json.load(open(SRC))
arm = [i for i, b in enumerate(M['bones']) if b['name'].startswith(ARM)]


def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


for m in M['meshes']:
    if m['name'] not in ('body', 'shorts', 'tee'): continue
    P = np.array(m['pos'], float)
    SI = np.array(m['skinIndex']).reshape(len(P), -1); SW = np.array(m['skinWeight']).reshape(len(P), -1)
    keep = 1 - np.clip(sum(SW[:, j] * np.isin(SI[:, j], arm) for j in range(SI.shape[1])), 0, 1)
    x, y, z = P[:, 0], P[:, 1], P[:, 2]
    wb = ss(2.9, 3.3, y) * (1 - ss(4.7, 5.1, y)) * keep * (z > RIB_Z)
    z = np.where(wb > 0, RIB_Z + (z - RIB_Z) * (1 - (1 - BUST) * wb), z)
    wr = ss(-1.4, -0.8, y) * (1 - ss(2.0, 2.5, y)) * (1 - ss(1.5, 2.0, np.abs(x))) * keep * (z < BACK_Z)
    z = np.where(wr > 0, BACK_Z + (z - BACK_Z) * (1 - (1 - BUTT) * wr), z)
    P[:, 2] = z; m['pos'] = P.tolist(); m.pop('n', None)
json.dump(M, open(DST, 'w'), separators=(',', ':'))
print('bust', BUST, 'butt', BUTT)
