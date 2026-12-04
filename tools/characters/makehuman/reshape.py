# 몸 모양 손보기: 어깨 좁게, 가슴 크게 (2026-12-04 사용자 요청)
# python3 reshape.py 입력.json 출력.json   (환경 변수 SHOULDER=0.3 BUST=0.12)
# 상체는 몸이 아니라 티셔츠 모양이다(티 밑의 몸은 만들 때 지웠다). 그래서 몸과 옷에 같은 변형을 주어 옷이 몸에 맞는 상태를 지킨다.
# 1) 어깨: 팔(위팔부터 손가락까지)에 붙은 점은 SHOULDER만큼 몸 안쪽(x)으로 옮기고, 빗장뼈 쪽은 70%,
#    어깨 높이의 몸통 옆은 높이와 옆 거리에 따라 부드럽게 줄인다. 뼈대(위팔 아래 전부, 빗장뼈 끝)도 같이 옮긴다.
# 2) 가슴: 양쪽 가슴 안쪽에 중심을 두고, 반지름 BUST_R 안의 점을 중심에서 바깥으로 BUST 비율만큼 밀어낸다(가장자리로 갈수록 0).
import json, os, sys
import numpy as np

SRC, DST = sys.argv[1], sys.argv[2]
D = float(os.environ.get('SHOULDER', '0.3'))   # 한쪽 어깨를 안으로 옮기는 거리(0.1m 단위)
K = float(os.environ.get('BUST', '0.12'))      # 가슴 키우는 비율
R = float(os.environ.get('BUST_R', '1.3'))     # 가슴 영향 반지름(0.1m 단위)
TIP = [(0.78, 3.98, 1.77), (-0.78, 3.98, 1.77)]  # 티셔츠 위 가슴 끝(재어 둔 값)
CDEPTH = float(os.environ.get('CDEPTH', '1.3'))                                   # 중심을 끝에서 이만큼 몸 안쪽에 둔다

M = json.load(open(SRC))
names = [b['name'] for b in M['bones']]
ARM = ('upperarm', 'lowerarm', 'hand', 'index', 'middle', 'pinky', 'ring', 'thumb')


def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


def side_of(n): return 1 if n.endswith('_l') else -1


arm_bone = {i: side_of(n) for i, n in enumerate(names) if n.startswith(ARM)}
clav_bone = {i: side_of(n) for i, n in enumerate(names) if n.startswith('clavicle')}


def shoulder_dx(P, SI, SW, torso):
    dx = np.zeros(len(P)); wsum = np.zeros(len(P))
    for j in range(4):
        idx, w = SI[:, j], SW[:, j]
        for b, s in arm_bone.items():
            m = idx == b; dx[m] -= s * D * w[m]; wsum[m] += w[m]
        for b, s in clav_bone.items():
            m = idx == b; dx[m] -= s * D * 0.7 * w[m]; wsum[m] += w[m]
    if torso:
        x, y = P[:, 0], P[:, 1]
        r = ss(4.2, 5.2, y) * (1 - ss(5.8, 6.3, y)) * ss(0.3, 1.4, np.abs(x))
        dx += -np.sign(x) * D * r * np.clip(1 - wsum, 0, 1)
    return dx


def bust(P):
    out = P.copy()
    for tx, ty, tz in TIP:
        c = np.array([tx, ty, tz - CDEPTH]); v = P - c; d = np.linalg.norm(v, axis=1)
        f = np.clip(1 - (d / R) ** 2, 0, 1) ** 2 * ss(0.2, 0.6, P[:, 2])  # 앞쪽만
        out += v * (K * f)[:, None]
    return out


for m in M['meshes']:
    P = np.array(m['pos'], float)
    SI = np.array(m['skinIndex']).reshape(-1, 4); SW = np.array(m['skinWeight']).reshape(-1, 4)
    P[:, 0] += shoulder_dx(P, SI, SW, m['name'] in ('body', 'tee'))
    if m['name'] in ('body', 'tee'): P = bust(P)
    m['pos'] = P.tolist()

for b in M['bones']:
    n = b['name']
    if n.startswith(ARM):
        s = side_of(n); b['head'][0] -= s * D; b['tail'][0] -= s * D
    elif n.startswith('clavicle'):
        b['tail'][0] -= side_of(n) * D
json.dump(M, open(DST, 'w'), separators=(',', ':'))
print('shoulder', D, 'bust', K, '->', DST)
