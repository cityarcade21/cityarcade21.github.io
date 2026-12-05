# 앞머리를 이마 쪽으로 넣기 (2026-12-05, 사용자 요청 "앞머리가 튀어나오지 않게 안으로 조금 넣기")
# python3 bangsin.py 입력.json 출력.json   (입력은 headshort.py까지 한 모델: draft/p7.json)
# 방법: 얼굴 앞쪽 머리 점을 모양 그대로 뒤로(이마 쪽으로) A만큼 민다. 이마 앞면에서 MIN보다 가까워지지는 않게 한다.
#       양옆(|x| 0.4~0.62), 눈 아래(y 6.55~6.65), 정수리 쪽(y 7.15~7.5)으로 갈수록 서서히 약하게 해서 옆머리·윗머리와 이어지게 한다.
#       (떠 있는 거리를 점마다 비율로 줄이는 방식은 이마 기준이 점마다 튀어 겉면이 구겨졌다) 단위 0.1m
import json, os, sys
import numpy as np
SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, v: float(os.environ.get(k, v))
A, MIN = E('A', 0.11), E('MIN', 0.035)
M = json.load(open(SRC)); d = {m['name']: m for m in M['meshes']}
h = d['hair']; P = np.array(h['pos']); eye_z = np.array(d['eyes']['pos'])[:, 2].max()
B = np.array(d['body']['pos']); B = B[(B[:, 1] > 6.3) & (B[:, 2] > 0.3)]
FR = np.vstack([B, np.array(d['brows']['pos']), np.array(d['lashes']['pos'])])
def fz(x, y, r=0.06):
    s = FR[(np.abs(FR[:, 0] - x) < r) & (np.abs(FR[:, 1] - y) < r)]
    return s[:, 2].max() if len(s) else None
n = 0; mx = 0
for i, (x, y, z) in enumerate(P):
    w = np.clip((z - (eye_z - 0.35)) / 0.25, 0, 1) * np.clip((0.62 - abs(x)) / 0.22, 0, 1) * np.clip((7.5 - y) / 0.35, 0, 1) * np.clip((y - 6.55) / 0.1, 0, 1)
    if w <= 0: continue
    w = w * w * (3 - 2 * w); z2 = z - A * w; b = fz(x, y)
    if b is not None: z2 = min(z, max(z2, b + MIN))
    P[i, 2] = z2; n += 1; mx = max(mx, z - z2)
h['pos'] = P.tolist(); json.dump(M, open(DST, 'w')); print('bangsin: moved', n, 'pts, max', round(float(mx), 3))
