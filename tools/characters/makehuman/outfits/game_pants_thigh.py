# 게임 옷 바지: 허벅지 둘레를 다리 가운데로 당겨 앉을 때 무릎 위가 불룩하지 않게(2026-12-10 브라 정장·비키니 와이드)
# python3 game_pants_thigh.py 옷.json 메시이름 배율 [Y위 Y아래]   배율 1 = 그대로. Y위(0.6)~Y아래(-3.8) 사이만, 끝은 서서히
import json, sys, numpy as np
p, name, f = sys.argv[1], sys.argv[2], float(sys.argv[3]); YA = float(sys.argv[4]) if len(sys.argv) > 4 else 0.6; YB = float(sys.argv[5]) if len(sys.argv) > 5 else -3.8
d = json.load(open(p)); m = next(x for x in d['meshes'] if x['name'] == name)
P = np.array(m['pos'], float); y = P[:, 1]
k = np.where(y > YA, 1.0, np.where(y < YB, 1.0, 1 - (1 - f) * np.minimum(np.clip((YA - y) / 0.8, 0, 1), np.clip((y - YB) / 1.2, 0, 1))))
side = np.sign(P[:, 0]); side[side == 0] = 1
for sd in (-1, 1):
    q = np.where(side == sd)[0]; yb = np.arange(-5, 1.6, 0.25); cx = []; cz = []; yy = []
    for y0 in yb:
        t = q[np.abs(y[q] - y0) < 0.3]
        if len(t) > 15: yy.append(y0); cx.append((P[t, 0].min() + P[t, 0].max()) / 2); cz.append((P[t, 2].min() + P[t, 2].max()) / 2)
    X = np.interp(y[q], yy, cx); Z = np.interp(y[q], yy, cz)
    P[q, 0] = X + (P[q, 0] - X) * k[q]; P[q, 2] = Z + (P[q, 2] - Z) * k[q]
m['pos'] = np.round(P, 4).tolist(); json.dump(d, open(p, 'w'), separators=(',', ':')); print('moved', (k < 0.999).sum())
