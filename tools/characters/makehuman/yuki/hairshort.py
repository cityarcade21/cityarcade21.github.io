# 단발 길이 줄이기 (2026-12-05, 사용자 요청 "머리가 위아래로 너무 김, 70% 정도로")
# python3 hairshort.py 입력.json 출력.json   (입력은 hairbob.py까지 한 모델: draft/yuki_d3.json. 그다음에 bangs_carve.py)
# 방법: YP(앞머리가 시작되는 높이) 아래의 옆·뒷머리 점만 위로 당겨, 머리 전체 높이(정수리~끝)가 K배가 되게 한다. 정수리와 앞머리는 그대로.
#       말린 끝이 귀 높이로 올라오면 귀에 걸려 구겨지므로, 옆 반폭·뒤쪽 끝을 새 높이의 목표 윤곽(귀를 덮고 맨 끝만 살짝 말림)으로 다시 맞춘다(hairbob.py 표 기준).
#       끝으로 살(귀 포함) 밖 MIN까지 밀어낸다. 그림 좌표·뼈대 무게는 그대로. 단위 0.1m
import json, os, sys
import numpy as np
SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, v: float(os.environ.get(k, v))
K = E('K', 0.7)        # 머리 전체 높이 비율
YP = E('YP', 7.15)     # 이 높이 아래만 줄인다
MIN = E('MIN', 0.04)
M = json.load(open(SRC)); d = {m['name']: m for m in M['meshes']}
h = d['hair']; P = np.array(h['pos']); eye_z = np.array(d['eyes']['pos'])[:, 2].max()
top, bot = P[:, 1].max(), P[:, 1].min()
k = (YP - (top - (top - bot) * K)) / (YP - bot)          # YP 아래 구간의 비율
B = np.array(d['body']['pos']); BI = np.array(d['body']['idx']).reshape(-1, 3)
N = np.zeros_like(B); fn = np.cross(B[BI[:, 1]] - B[BI[:, 0]], B[BI[:, 2]] - B[BI[:, 0]])
for j in range(3): np.add.at(N, BI[:, j], fn)
N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
sel = B[:, 1] > 5.3; BP, BN = B[sel], N[sel]
WMAX, BACK, ZC = E('W', 0.82), E('BACK', 0.47), 0.35
T = np.array([[5.55, WMAX - 0.30, -BACK + 0.25], [5.7, WMAX - 0.20, -BACK + 0.13], [5.8, WMAX - 0.13, -BACK + 0.07], [5.9, WMAX - 0.07, -BACK + 0.03], [6.0, WMAX - 0.03, -BACK + 0.01],
              [6.1, WMAX - 0.01, -BACK], [6.2, WMAX, -BACK], [6.6, WMAX, -0.455], [6.8, 0.805, -0.445], [7.0, 0.78, -0.43], [7.15, 0.755, -0.415]])   # hairbob.py가 만든 지금 윤곽
nb = top - (top - bot) * K                                # 새 끝 높이
CW, CZ = E('CURLW', 0.10), E('CURLZ', 0.10)               # 새 끝에서 안으로 말리는 양
def tgt(y2):                                              # 새 높이의 목표 윤곽: 원래 윤곽을 따르되 끝 0.2 구간만 말림
    c = np.clip((nb + 0.2 - y2) / 0.2, 0, 1) ** 2
    yy = max(y2, 6.2)
    return np.interp(yy, T[:, 0], T[:, 1]) - CW * c, np.interp(yy, T[:, 0], T[:, 2]) + CZ * c
P2 = P.copy(); moved = 0
for i, (x, y, z) in enumerate(P):
    if y >= YP: continue
    front = np.clip((z - (eye_z - 0.25)) / 0.2, 0, 1) * np.clip((0.55 - abs(x)) / 0.12, 0, 1)   # 앞머리(hairbob.py와 같은 식)는 그대로
    y2 = YP - (YP - y) * k; w = 1 - front
    tw, tz = tgt(y2); fx = np.clip(tw / np.interp(y, T[:, 0], T[:, 1]), 0.8, 1.7); fz = np.clip((ZC - tz) / (ZC - np.interp(y, T[:, 0], T[:, 2])), 0.8, 1.7)
    P2[i] = [x * (1 + (fx - 1) * w), y + (y2 - y) * w, ZC + (z - ZC) * (1 + (fz - 1) * w) if z < ZC else z]
    if front > 0.5: continue
    dd = np.sum((BP - P2[i]) ** 2, 1)
    for j in np.argsort(dd)[:4]:
        s = np.dot(P2[i] - BP[j], BN[j])
        if s < MIN: P2[i] += (MIN - s) * BN[j]; moved += 1
h['pos'] = P2.tolist(); json.dump(M, open(DST, 'w'))
print('hairshort: y', round(bot, 2), '->', round(float(P2[:, 1].min()), 2), 'k', round(k, 2), '| pushed out of skin', moved)
