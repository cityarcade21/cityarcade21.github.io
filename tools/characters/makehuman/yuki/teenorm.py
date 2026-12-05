# 티셔츠 빛 방향(법선)을 이음매 너머까지 이어서 다시 계산 (2026-12-05, 어려운 일 2 세션. 48차 시안용)
# python3 teenorm.py 입력.json 출력.json   (맨 마지막 단계: 점을 옮기는 teehem.py 뒤에)
# 왜: 티셔츠는 그림 이음매(옆선·소매 둘레·어깨)에서 같은 자리에 점이 둘씩 있다. 보는 쪽이 법선을 점마다 따로 계산하면 이음매에서 명암이 끊겨 줄이 보인다.
#     같은 자리 점을 묶어 계산한 법선을 'n'으로 넣어 준다(gallery.js는 'n'이 있으면 그대로 쓴다). MESH로 다른 옷 이름을 줄 수 있다
import json, os, sys
import numpy as np
M = json.load(open(sys.argv[1])); m = [x for x in M['meshes'] if x['name'] == os.environ.get('MESH', 'tee')][0]
P = np.array(m['pos'], float); I = np.array(m['idx']).reshape(-1, 3)
_, wid = np.unique(P.round(4), axis=0, return_inverse=True); wid = wid.ravel()
fn = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); N = np.zeros((wid.max() + 1, 3))
for j in range(3): np.add.at(N, wid[I[:, j]], fn)
N = N[wid]; N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12
m['n'] = [round(float(v), 4) for v in N.ravel()]
print('teenorm:', len(P), 'pts')
json.dump(M, open(sys.argv[2], 'w'), separators=(',', ':'))
