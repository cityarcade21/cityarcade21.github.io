# 가슴 크기 줄이기·안쪽으로 모으기 (2026-12-11 사용자: "가슴 크기 한 단계 줄이고 안쪽으로 모으기")
# python3 bust_adj.py <기본 몸 폴더> <출력폴더> <s 줄이는 정도 0~0.4> <m 안쪽으로 모으는 거리(몸 단위, 0.1 ≈ 1cm)>
# 가슴 꼭짓점(x ±0.9, y 4.25, z 1.78) 둘레를 가슴벽 쪽 중심으로 s만큼 끌어당기고, 같은 둘레를 가운데로 m만큼 옮긴다
import json, os, sys, shutil
import numpy as np
D, OUT = sys.argv[1:3]; S = float(sys.argv[3]); MV = float(sys.argv[4])
if os.path.abspath(D) != os.path.abspath(OUT): shutil.copytree(D, OUT, dirs_exist_ok=True)
M = json.load(open(D + '/base.json'))
CX, CY, CZ0, RX, RY = 0.92, 4.22, 1.05, 0.72, 0.7
for m in M['meshes']:
    P = np.array(m['pos'], float); ax = np.abs(P[:, 0])
    w = np.exp(-((ax - CX) / RX) ** 2 - ((P[:, 1] - CY) / RY) ** 2) * np.clip((P[:, 2] - 0.5) / 0.5, 0, 1)
    C = np.stack([np.sign(P[:, 0]) * CX, np.full(len(P), CY), np.full(len(P), CZ0)], 1)
    P = P - S * w[:, None] * (P - C)
    mid = np.clip(ax / 0.35, 0, 1)   # 가운데 선은 넘지 않게
    P[:, 0] -= np.sign(P[:, 0]) * MV * w * mid
    m['pos'] = np.round(P, 4).tolist()
json.dump(M, open(OUT + '/base.json', 'w'), separators=(',', ':'))
print('bust', S, MV)
