# 티셔츠 면 잘게 나누기 (2026-12-05, 사용자 "가슴 부분 다시 다듬기": 면이 성겨 가슴께가 울퉁불퉁 각져 보이던 것)
# python3 teefine.py 입력.json 출력.json   (가슴 손질 size.py·bustpos.py·bustshape.py 앞에서. 이 모델은 옷 밑 몸 면이 없어 티셔츠 면이 곧 몸 모양이다)
# 삼각형 하나를 넷으로 나누고 새 점을 양 끝 점의 접평면 쪽으로 당긴다(Phong tessellation, hairfine.py와 같은 방식). 그림 좌표는 평균, 뼈대 무게는 양 끝을 합쳐 큰 것 4개
# 면 수 4배(2,280 → 9,120). 게임용은 decimate.py가 다시 줄인다(빛 방향 'n'은 줄이기 전 고운 면에서 재므로 매끈하게 보인다). MESH로 다른 옷 이름을 줄 수 있다
import json, os, sys
import numpy as np
PH = float(os.environ.get('PHONG', 0.75)); NAME = os.environ.get('MESH', 'tee')
M = json.load(open(sys.argv[1])); m = [x for x in M['meshes'] if x['name'] == NAME][0]
P = np.array(m['pos'], float); I = np.array(m['idx']).reshape(-1, 3); UV = np.array(m['uv'], float)
SI = np.array(m['skinIndex']).reshape(len(P), -1); SW = np.array(m['skinWeight'], float).reshape(len(P), -1)
_, wid = np.unique(P.round(4), axis=0, return_inverse=True); wid = wid.ravel()   # 같은 자리 점 묶기(그림 이음매)
N = np.zeros((wid.max() + 1, 3)); fn = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]])
for j in range(3): np.add.at(N, wid[I[:, j]], fn)
N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
pos = list(P); uv = list(UV); si = list(SI); sw = list(SW); mid = {}; pm = {}
def midpoint(a, b):
    k = (min(a, b), max(a, b))
    if k in mid: return mid[k]
    wk = (min(wid[a], wid[b]), max(wid[a], wid[b]))
    if wk not in pm:   # 자리는 묶은 점 기준으로 한 번만 계산(이음매 양쪽이 벌어지지 않게)
        c = (P[a] + P[b]) / 2; na, nb = N[wid[a]], N[wid[b]]
        if np.dot(na, nb) > 0.3: c = (1 - PH) * c + PH * ((c - np.dot(c - P[a], na) * na) + (c - np.dot(c - P[b], nb) * nb)) / 2
        pm[wk] = c
    d = {}
    for v in (a, b):
        for j, w in zip(SI[v], SW[v]): d[int(j)] = d.get(int(j), 0) + w / 2
    top = sorted(d.items(), key=lambda t: -t[1])[:SI.shape[1]]; top += [(0, 0.0)] * (SI.shape[1] - len(top)); s = sum(w for _, w in top)
    mid[k] = len(pos); pos.append(pm[wk]); uv.append((UV[a] + UV[b]) / 2); si.append([j for j, _ in top]); sw.append([w / s for _, w in top])
    return mid[k]
F = []
for a, b, c in I:
    ab, bc, ca = midpoint(a, b), midpoint(b, c), midpoint(c, a); F += [a, ab, ca, ab, b, bc, ca, bc, c, ab, bc, ca]
m['pos'] = [list(map(float, p)) for p in pos]; m['uv'] = [list(map(float, u)) for u in uv]; m['idx'] = [int(i) for i in F]
m['skinIndex'] = [int(j) for r in si for j in r]; m['skinWeight'] = [float(w) for r in sw for w in r]; m.pop('n', None)
print('teefine:', NAME, len(I), '->', len(F) // 3, 'tris')
json.dump(M, open(sys.argv[2], 'w'), separators=(',', ':'))
