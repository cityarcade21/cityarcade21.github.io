# 반바지 끝단 안쪽이 들쭉날쭉하고 허벅지 살이 비져나오는 것 고치기 (2026-12-04 사용자: 반바지 끝단 다듬기)
# 원인: 원본 반바지가 좌우 대칭이 아니다. 케이 오른쪽 다리(-x) 통이 안쪽(사타구니 쪽)에서 1cm쯤 덜 덮어서 끝단 안쪽에 허벅지 살이 보인다
# python3 hem.py 폴더/hero_game.json   → 같은 파일의 반바지 점만 고친다(게임용으로 줄인 뒤에, 한 번만 돌려도 되고 여러 번 돌려도 같다)
# 오른쪽 다리의 반바지 점마다, 왼쪽 다리 반바지를 거울에 비춘 단면에서 같은 방향의 반지름을 재어 그보다 안쪽이면 그만큼 바깥으로 민다
import json, os, sys
import numpy as np

DST = sys.argv[1]
TOP = float(os.environ.get('HEM_TOP', '0.9'))  # 이 높이 아래(다리 통)만
M = json.load(open(DST)); m = next(m for m in M['meshes'] if m['name'] == 'shorts')
P = np.array(m['pos'], float)
L = P[(P[:, 0] > 0) & (P[:, 1] < TOP + 0.1)] * [-1, 1, 1]  # 왼쪽 다리를 거울에 비춘 것
moved = 0
for i in np.where((P[:, 0] < 0) & (P[:, 1] < TOP))[0]:
    p = P[i]; band = L[np.abs(L[:, 1] - p[1]) < 0.08]
    if len(band) < 6: continue
    c = band[:, [0, 2]].mean(0); d = p[[0, 2]] - c; r = np.linalg.norm(d); u = d / r
    bd = band[:, [0, 2]] - c; br = np.linalg.norm(bd, axis=1); near = (bd / br[:, None]) @ u > np.cos(np.radians(20))
    if not near.any(): continue
    rl = br[near].max()
    if r < rl - 0.005: P[i, [0, 2]] = c + u * rl; moved += 1
m['pos'] = P.tolist()
json.dump(M, open(DST, 'w'), separators=(',', ':'))
print('hem: moved shorts verts', moved)
