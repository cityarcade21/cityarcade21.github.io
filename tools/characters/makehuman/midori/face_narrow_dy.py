# 눈·코·입은 그대로 두고 얼굴 옆선(광대·볼·턱선)만 안으로 들인다 (2026-12-11 사용자: "눈코입 그대로고 얼굴만 좁혀야")
# head-scale-horiz 같은 MakeHuman 값은 머리 전체를 가로로 줄여 눈·코·입까지 좁아졌다. 여기서는 점의 x만 고친다:
#   |x| < x0(y) 는 그대로(이목구비 구역), 그 바깥은 x0 + (|x|-x0)*(1-k) 로 눌러 넣는다. 머리카락·귀도 같은 식이라 계속 맞는다.
# python3 face_narrow.py <기본 몸 폴더> <출력폴더> <k 눈높이> [k 턱] [x0 눈높이=0.56] [x0 턱=0.36]
import json, os, sys
import numpy as np
D, OUT = sys.argv[1:3]; K = float(sys.argv[3]); KJ = float(sys.argv[4]) if len(sys.argv) > 4 else K
X0E = float(sys.argv[5]) if len(sys.argv) > 5 else 0.56; X0J = float(sys.argv[6]) if len(sys.argv) > 6 else 0.36
# 2판(2026-12-11 사용자: "볼이 패이지 않게"): 환경값 SOFT=0.35 를 주면 ① 경계에서 갑자기 꺾이지 않고 SOFT 거리에 걸쳐 서서히 눌러 넣고(볼 앞면이 평평해지지 않음)
#   ② 턱 아래쪽(목 위)까지 같이 좁혀 턱이 네모로 남지 않게 하고 ③ 입 아래 턱끝은 X0C(기본 0.24)부터 좁혀 달걀형으로 만든다. SOFT를 안 주면 예전과 같다
SOFT = float(os.environ.get('SOFT', 0)); X0C = float(os.environ.get('X0C', 0.24)); YN = 6.2 if SOFT else 6.5
os.makedirs(OUT, exist_ok=True); M = json.load(open(D + '/base.json'))
ss = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))
for m in M['meshes']:
    P = np.array(m['pos'], float); y = P[:, 1] + float(os.environ.get('DY', 0)); ax = np.abs(P[:, 0])
    j = ss((7.45 - y) / 0.5)                       # 0 눈높이 위 ~ 1 입·턱 높이
    x0 = X0E + (X0J - X0E) * j; k = (K + (KJ - K) * j) * ss((y - YN) / 0.35)   # 목 아래는 안 건드림
    if SOFT:
        x0 = x0 + (X0C - X0J) * ss((6.88 - y) / 0.2); d = np.clip(ax - x0, 0, None)
        nx = np.where(ax > x0, x0 + d * (1 - k * ss(d / SOFT)), ax)
    else: nx = np.where(ax > x0, x0 + (ax - x0) * (1 - k), ax)
    P[:, 0] = np.sign(P[:, 0]) * nx; m['pos'] = np.round(P, 4).tolist()
    if 'n' in m and m['name'] != 'body': m.pop('n')
json.dump(M, open(OUT + '/base.json', 'w'), separators=(',', ':'))
for f in os.listdir(D):
    if f.endswith(('.jpg', '.png')) and not os.path.lexists(OUT + '/' + f): os.symlink(os.path.realpath(D + '/' + f), OUT + '/' + f)
print('narrow', K, KJ)
