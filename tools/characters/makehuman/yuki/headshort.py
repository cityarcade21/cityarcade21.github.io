# 머리통(이마 위 두상) 높이 줄이기 (2026-12-05, 사용자 요청 "머리통이 위아래로 너무 김, 70% 정도로")
# python3 headshort.py 입력.json 출력.json   (입력은 앞머리까지 한 모델: draft/p.json)
# 방법: Y0(눈썹 바로 위) 위쪽의 모든 점(살·머리카락)을 Y0 쪽으로 K배로 눌러 내린다. 얼굴(눈썹 아래)과 머리 길이는 그대로.
#       Y0 근처 BL 구간은 서서히 시작해 이마가 꺾이지 않게 한다. 그림 좌표·뼈대 무게는 그대로. 단위 0.1m
import json, os, sys
import numpy as np
SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, v: float(os.environ.get(k, v))
K, Y0, BL = E('K', 0.7), E('Y0', 6.95), E('BL', 0.15)
M = json.load(open(SRC)); top = max(np.array(m['pos'])[:, 1].max() for m in M['meshes'] if m['name'] in ('body', 'hair'))
def f(y):                                  # 기울기가 1에서 K로 BL 동안 서서히 바뀜
    t = y - Y0
    if t <= 0: return y
    if t < BL: return Y0 + t - (1 - K) * t * t / (2 * BL)
    return Y0 + BL - (1 - K) * BL / 2 + K * (t - BL)
for m in M['meshes']:
    P = np.array(m['pos'])
    if P[:, 1].max() <= Y0 or P[:, 1].min() < 3: 
        if m['name'] != 'body': continue
    P[:, 1] = [f(y) for y in P[:, 1]]; m['pos'] = P.tolist()
json.dump(M, open(DST, 'w')); print('headshort: top', round(float(top), 2), '->', round(f(top), 2))
