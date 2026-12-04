# 몸 모양 손보기: 어깨 좁게, 가슴 크게 (2026-12-04 사용자 요청)
# python3 reshape.py 입력.json 출력.json   (환경 변수 SHOULDER=0.3 BUST=0.12)
# 상체는 몸이 아니라 티셔츠 모양이다(티 밑의 몸은 만들 때 지웠다). 그래서 몸과 옷에 같은 변형을 주어 옷이 몸에 맞는 상태를 지킨다.
# 1) 어깨: 팔(위팔부터 손가락까지)에 붙은 점은 SHOULDER만큼 몸 안쪽(x)으로 옮기고, 빗장뼈 쪽은 70%,
#    어깨 높이의 몸통 옆은 높이와 옆 거리에 따라 부드럽게 줄인다. 뼈대(위팔 아래 전부, 빗장뼈 끝)도 같이 옮긴다.
# 2) 가슴(티셔츠): 크기만 키우면 원뿔처럼 뾰족해져서, 둥글게 부풀리고 살짝 올리고 아래를 채우고 끝을 다듬는다. bust() 설명 참고
import json, os, sys
import numpy as np

SRC, DST = sys.argv[1], sys.argv[2]
D = float(os.environ.get('SHOULDER', '0.3'))   # 한쪽 어깨를 안으로 옮기는 거리(0.1m 단위)
INFL = float(os.environ.get('INFL', '0.08'))   # 가슴을 법선 방향으로 부풀리는 거리(0.1m 단위)
LIFT = float(os.environ.get('LIFT', '0.20'))   # 가슴을 위로 올리는 거리
LOWER = float(os.environ.get('LOWER', '-0.6'))  # 아래쪽을 더 채우는 비율. 음수면 아래를 덜 채운다(처져 보이지 않게)
HUG = float(os.environ.get('HUG', '0.8'))      # 가슴 아래 티셔츠를 몸에 붙이는 비율(0~1)
HUG_Y = float(os.environ.get('HUG_Y', '3.7'))  # 붙이는 높이(가슴 바로 아래)
RIB_Z = 1.18                                   # 가슴 아래 갈비뼈 앞면 깊이(배 앞면 1.1~1.14에서 어림)
TUCK = float(os.environ.get('TUCK', '0.9'))    # 아래쪽을 더 들어 올리는 비율
SPREAD = float(os.environ.get('SPREAD', '0.03'))  # 바깥으로 살짝
SMOOTH = int(os.environ.get('SMOOTH', '6'))    # 끝 다듬기 횟수
RX, RY = float(os.environ.get('RX', '0.75')), float(os.environ.get('RY', '0.85'))  # 가슴 자리 가로·세로 반지름
TIP = [(0.78, 3.98, 1.77), (-0.78, 3.98, 1.77)]  # 티셔츠 위 가슴 끝(재어 둔 값)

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


def vertex_normals_adj(P, F):
    """같은 자리 점을 한 점으로 묶은 법선과 이웃 목록(이음매에서 갈라지지 않게)."""
    key = {}; g = np.array([key.setdefault(tuple(p), len(key)) for p in np.round(P, 4)])
    n = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
    G = np.zeros((len(key), 3))
    for k in range(3): np.add.at(G, g[F[:, k]], n)
    G /= np.maximum(np.linalg.norm(G, axis=1, keepdims=True), 1e-12)
    nb = [set() for _ in range(len(key))]
    for f in g[F]:
        for i in range(3): nb[f[i]].update((f[(i+1) % 3], f[(i+2) % 3]))
    return g, G, nb


def bust(P, F):
    """가슴 모양: 1) 법선 방향으로 부풀려 둥글게(가운데서 밀면 원뿔처럼 뾰족해진다) 2) 올려서 봉긋하게(아래쪽을 더 올린다)
    3) 아래쪽은 덜 채워 처져 보이지 않게(2026-12-04 사용자: 처진 모양 싫음, 조금 작아도 봉긋하게) 4) 끝을 매끈하게 다듬어 뾰족함을 없앤다.
    5) 가슴 아래에 티셔츠를 붙인다(사용자 참고 사진: 둥글고 높고 앞으로 나온 모양, 아래가 몸에 붙은 티). 앞쪽 가슴 자리에만 준다."""
    g, G, nb = vertex_normals_adj(P, F)
    Q = np.zeros((len(G), 3)); np.add.at(Q, g, P); Q /= np.bincount(g, minlength=len(G))[:, None]
    fall = np.zeros(len(Q)); tipw = np.zeros(len(Q)); disp = np.zeros_like(Q)
    for tx, ty, tz in TIP:
        dx, dy = (Q[:, 0] - tx) / RX, (Q[:, 1] - ty) / RY
        d2 = dx * dx + dy * dy
        f = np.clip(1 - d2, 0, 1) ** 2 * ss(0.3, 0.9, Q[:, 2])
        low = 1 + LOWER * np.clip(-dy, 0, 1)            # 아래쪽 반을 채우는 정도
        disp += G * (INFL * f * low)[:, None]
        disp[:, 1] += LIFT * f * (1 + TUCK * np.clip(-dy, 0, 1))  # 아래쪽을 더 올려 처지지 않게(봉긋하게)
        disp[:, 0] += np.sign(tx) * SPREAD * f           # 살짝 바깥을 향하게
        fall = np.maximum(fall, f); tipw = np.maximum(tipw, np.exp(-d2 / 0.18) * (Q[:, 2] > 0.6))
    Q = Q + disp
    if HUG:  # 5) 가슴 아래에서 티셔츠가 갈비뼈 쪽으로 붙게(천막처럼 늘어지지 않게, 둥근 아랫선이 보이게)
        x, y, z = Q[:, 0], Q[:, 1], Q[:, 2]
        w = np.exp(-((y - HUG_Y) / 0.32) ** 2) * (1 - ss(1.1, 1.6, np.abs(x))) * (z > 0.6)
        Q[:, 2] = z - HUG * w * np.clip(z - RIB_Z, 0, None)
        tipw = np.maximum(tipw, 0.6 * w)               # 접히는 곳도 같이 매끈하게
    for _ in range(SMOOTH):                             # 끝 다듬기(라플라시안), 가슴 끝 근처만
        avg = np.array([Q[list(n)].mean(0) if n else Q[i] for i, n in enumerate(nb)])
        Q = Q + (avg - Q) * (0.5 * tipw)[:, None]
    return Q[g]


for m in M['meshes']:
    P = np.array(m['pos'], float)
    SI = np.array(m['skinIndex']).reshape(-1, 4); SW = np.array(m['skinWeight']).reshape(-1, 4)
    P[:, 0] += shoulder_dx(P, SI, SW, m['name'] in ('body', 'tee'))
    if m['name'] == 'tee' and (INFL or LIFT): P = bust(P, np.array(m['idx']).reshape(-1, 3))
    m['pos'] = P.tolist()

for b in M['bones']:
    n = b['name']
    if n.startswith(ARM):
        s = side_of(n); b['head'][0] -= s * D; b['tail'][0] -= s * D
    elif n.startswith('clavicle'):
        b['tail'][0] -= side_of(n) * D
json.dump(M, open(DST, 'w'), separators=(',', ':'))
print('shoulder', D, 'infl', INFL, 'lift', LIFT, '->', DST)
