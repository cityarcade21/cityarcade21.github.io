# 골반(엉덩이 옆) 폭 줄이기, 엉덩이 크기는 그대로 (2026-12-04 사용자: 하비 같아서 골반을 줄이고 엉덩이 크기는 유지)
# python3 hips.py 입력.json 출력.json   (환경 변수 HIP, BUTT)
# 옆으로 튀어나온 바깥쪽 살(골반~허벅지 위)만 x 방향으로 안쪽에 넣는다. 다리 안쪽과 뼈대는 그대로 두어 걸음·자세가 바뀌지 않는다.
# 뒤로 나온 깊이(z)는 건드리지 않아 엉덩이 크기는 남는다. BUTT를 주면 뒤쪽을 그만큼 더 내민다(폭이 줄어 작아 보이는 것을 메우기).
import json, os, sys
import numpy as np

SRC, DST = sys.argv[1], sys.argv[2]
HIP = float(os.environ.get('HIP', '0.12'))   # 한쪽 옆을 안으로 넣는 거리(0.1m 단위, 0.12 = 1.2cm)
BUTT = float(os.environ.get('BUTT', '0'))    # 엉덩이 뒤를 더 내미는 거리
ARM = ('upperarm', 'lowerarm', 'hand', 'index', 'middle', 'pinky', 'ring', 'thumb')

M = json.load(open(SRC))
names = [b['name'] for b in M['bones']]
arm = [i for i, n in enumerate(names) if n.startswith(ARM)]


def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


for m in M['meshes']:
    if m['name'] not in ('body', 'shorts', 'tee'): continue
    P = np.array(m['pos'], float).reshape(-1, 3)
    SI = np.array(m['skinIndex']).reshape(len(P), -1); SW = np.array(m['skinWeight']).reshape(len(P), -1)
    wa = sum(SW[:, j] * np.isin(SI[:, j], arm) for j in range(SI.shape[1]))
    x, y, z = P[:, 0], P[:, 1], P[:, 2]
    band = ss(-2.0, -0.3, y) * (1 - ss(1.6, 2.4, y))      # 허벅지 위 ~ 골반 위, 가운데(0~1.4)가 가장 세다
    side = ss(0.7, 1.6, np.abs(x))                          # 바깥쪽 살만
    w = band * side * (1 - np.clip(wa, 0, 1))
    P[:, 0] = x - np.sign(x) * HIP * w
    if BUTT:
        back = ss(-0.3, -0.8, z) * ss(-0.6, 0.4, y) * (1 - ss(1.4, 2.0, y)) * (1 - ss(0.6, 1.5, np.abs(x)))
        P[:, 2] = z - BUTT * back
    m['pos'] = P.tolist()
    m.pop('n', None)
json.dump(M, open(DST, 'w'), separators=(',', ':'))
print('hips', HIP, 'butt', BUTT)
