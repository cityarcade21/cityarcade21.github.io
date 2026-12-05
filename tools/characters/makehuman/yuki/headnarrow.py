# 머리통 지름(가로·앞뒤) 줄이기 (2026-12-05, 사용자 요청 "머리통 지름 길이 80%로" → "80 말고 90%" → "95%")
# python3 headnarrow.py 입력.json 출력.json   (입력은 bangsin.py까지 한 모델: draft/p8.json)
# 방법: 목 위(Y0~Y1에서 서서히)의 모든 점(살·머리카락·눈·눈썹·속눈썹·이·혀)을 머리 가운데 축(x 0, z ZC) 쪽으로 K배로 모은다.
#       높이(y)는 그대로. 표정 변형(morph) 값도 같은 비율로 줄인다. 목 아래와 옷은 그대로. 단위 0.1m
import json, os, sys
import numpy as np
SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, v: float(os.environ.get(k, v))
K, Y0, Y1, ZC = E('K', 0.95), E('Y0', 5.55), E('Y1', 5.85), E('ZC', 0.35)
KY = E('KY', 1.0)   # 높이 배율(2026-12-05 사용자 "머리통을 전체적으로 102%로": K=1.02 KY=1.02). 1이면 예전과 같다. 목(Y0)을 기준으로 늘린다
M = json.load(open(SRC))
for m in M['meshes']:
    if m['name'] in ('shorts', 'tee', 'shoes'): continue
    P = np.array(m['pos']); t = np.clip((P[:, 1] - Y0) / (Y1 - Y0), 0, 1); f = 1 + (K - 1) * t * t * (3 - 2 * t)
    fy = 1 + (KY - 1) * t * t * (3 - 2 * t)
    P[:, 0] *= f; P[:, 2] = ZC + (P[:, 2] - ZC) * f; P[:, 1] = Y0 + (P[:, 1] - Y0) * fy; m['pos'] = P.tolist()
    for mo in (m.get('morph') or {}).values():
        d = np.array(mo['d']).reshape(-1, 3); fi = f[np.array(mo['i'], int)]; d[:, 0] *= fi; d[:, 2] *= fi; d[:, 1] *= fy[np.array(mo['i'], int)]; mo['d'] = d.ravel().tolist()
json.dump(M, open(DST, 'w')); print('headnarrow: K', K, 'KY', KY)
