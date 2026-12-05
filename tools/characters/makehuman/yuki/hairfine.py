# 머리 겉면 다듬기 (2026-12-05, 사용자 선택 "옆 윤곽선과 귀 뒤 접힌 자리 다듬기")
# python3 hairfine.py 입력.json 출력.json   (입력은 hairbob.py까지 한 모델: draft/yuki_d3.json. 그다음에 bangs_carve.py → headshort.py)
# 1) 옆으로 들어간 자리 메우기: 옆머리 점의 옆 거리(|x|)를 이웃 평균으로 고르되 "바깥으로만" 옮긴다(안으로 들어가면 귀가 나오고,
#    살 밖으로 다시 밀면 불룩해지던 hairsmooth.py의 실패를 피한다). 귀에 밀려 생긴 접힌 자리가 메워진다
# 2) 면 나누기: 삼각형 하나를 넷으로 나누고, 새 점을 양 끝 점의 접평면 쪽으로 당겨(Phong tessellation) 각진 윤곽을 둥글게 한다.
#    그림 좌표·그늘 값·뼈대 무게는 양 끝의 평균. 면 수 4배(사진용. 게임용은 decimate.py가 다시 줄인다). 단위 0.1m
import json, os, sys
import numpy as np
SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, v: float(os.environ.get(k, v))
IT, LAM, PH = int(E('IT', 30)), E('LAM', 0.6), E('PHONG', 0.75)
M = json.load(open(SRC)); h = [m for m in M['meshes'] if m['name'] == 'hair'][0]
P = np.array(h['pos']); I = np.array(h['idx']).reshape(-1, 3); UV = np.array(h['uv']); C = np.array(h['col'])
SI = np.array(h['skinIndex']).reshape(-1, 4); SW = np.array(h['skinWeight']).reshape(-1, 4)
_, wid = np.unique(P.round(4), axis=0, return_inverse=True); wid = wid.ravel(); nw = wid.max() + 1   # 같은 자리 점 묶기(그림 이음매)
WP = np.zeros((nw, 3)); np.add.at(WP, wid, P); WP /= np.bincount(wid)[:, None]
WI = wid[I]
# 1) 바깥으로만 고르기
nb = [set() for _ in range(nw)]
for a, b, c in WI: nb[a] |= {b, c}; nb[b] |= {a, c}; nb[c] |= {a, b}
side = np.clip((np.abs(WP[:, 0]) - 0.45) / 0.15, 0, 1) * np.clip((7.1 - WP[:, 1]) / 0.2, 0, 1) * np.clip((WP[:, 1] - E('YLO', 5.55)) / E('YFADE', 0.25), 0, 1)   # 옆머리, 정수리는 빼고 말린 끝으로 갈수록 서서히 약하게(뚝 끊기면 그 높이에 띠가 생긴다)
ax = np.abs(WP[:, 0]); sg = np.sign(WP[:, 0]); ax0 = ax.copy()
for _ in range(IT):
    avg = np.array([np.mean(ax[list(n)]) if n else ax[i] for i, n in enumerate(nb)])
    ax = np.maximum(ax, ax + LAM * side * (avg - ax))
WP[:, 0] = sg * ax
print('hairfine: filled', int((ax - ax0 > 0.005).sum()), 'pts, max', round(float((ax - ax0).max()), 3))
if os.environ.get('NOSUB') == '1':   # 게임용(2026-12-05): 면을 나누지 않고 메우기만. 4배로 나눈 머리를 decimate.py로 9분의 1로 줄이면 뒷머리 그림이 지그재그로 일그러진다
    h['pos'] = WP[wid].tolist(); json.dump(M, open(DST, 'w')); print('hairfine: NOSUB'); sys.exit()
# 2) 면 나누기
N = np.zeros((nw, 3)); fn = np.cross(WP[WI[:, 1]] - WP[WI[:, 0]], WP[WI[:, 2]] - WP[WI[:, 0]])
for j in range(3): np.add.at(N, WI[:, j], fn)
N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
P = WP[wid]; pos = [p for p in P]; uv = [u for u in UV]; col = list(C); si = [s for s in SI]; sw = [w for w in SW]; mid = {}
def midpoint(a, b):
    k = (min(a, b), max(a, b))
    if k in mid: return mid[k]
    m = (P[a] + P[b]) / 2; na, nb_ = N[wid[a]], N[wid[b]]
    pa = m - np.dot(m - P[a], na) * na; pb = m - np.dot(m - P[b], nb_) * nb_
    if np.dot(na, nb_) > 0.3: m = (1 - PH) * m + PH * (pa + pb) / 2            # 겹이 접히는 모서리(법선이 크게 다른 곳)는 그대로
    w = {}
    for v in (a, b):
        for bi, bw in zip(SI[v], SW[v]): w[int(bi)] = w.get(int(bi), 0) + bw / 2
    top = sorted(w.items(), key=lambda t: -t[1])[:4]; top += [(0, 0.0)] * (4 - len(top)); s = sum(t[1] for t in top) or 1
    pos.append(m); uv.append((UV[a] + UV[b]) / 2); col.append((C[a] + C[b]) / 2); si.append([t[0] for t in top]); sw.append([t[1] / s for t in top])
    mid[k] = len(pos) - 1; return mid[k]
idx = []
for a, b, c in I:
    ab, bc, ca = midpoint(a, b), midpoint(b, c), midpoint(c, a)
    idx += [a, ab, ca, ab, b, bc, ca, bc, c, ab, bc, ca]
# 이음매에서 갈라지지 않게: 같은 자리 모서리의 새 점은 같은 위치로
pos = np.array(pos); key = {}
for (a, b), m in mid.items():
    k = (min(wid[a], wid[b]), max(wid[a], wid[b])); key.setdefault(k, []).append(m)
for ms in key.values():
    if len(ms) > 1: pos[ms] = pos[ms].mean(0)
h['pos'] = pos.tolist(); h['uv'] = np.array(uv).tolist(); h['col'] = [float(c) for c in col]; h['idx'] = [int(i) for i in idx]
h['skinIndex'] = [int(v) for s in si for v in s]; h['skinWeight'] = [float(v) for s in sw for v in s]
json.dump(M, open(DST, 'w')); print('verts', len(P), '->', len(pos), 'tris', len(I), '->', len(idx) // 3)
