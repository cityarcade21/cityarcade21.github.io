# 옆머리 꺾임 고르기(2026-12-05 사용자: 정면 볼 높이에서 옆머리 선이 꺾임)
# 주의(2026-12-05): 이 머리(1689)에서는 아직 실패. 1차는 귀가 뚫고 나오고, 2차(타우빈)는 귀 부분이 불룩해짐. 시안에는 안 씀
# python3 hairsmooth.py 입력.json 출력.json   (환경 변수 IT 반복 횟수, Y_HI 이 높이(0.1m 단위)보다 아래만, MIN 살에서 최소 거리)
# 머리 점을 이웃 점 평균 쪽으로 조금씩 옮겨(라플라스 평활) 울퉁불퉁한 꺾임을 펴고, 살 안으로 들어가지 않게 밀어낸다.
# 앞머리(얼굴 앞쪽)는 건드리지 않는다. 그림 좌표·뼈대 무게는 그대로
import json, os, sys
import numpy as np
SRC, DST = sys.argv[1], sys.argv[2]
IT = int(os.environ.get('IT', '12')); Y_HI = float(os.environ.get('Y_HI', '7.0')); MIN = float(os.environ.get('MIN', '0.04'))
M = json.load(open(SRC)); d = {m['name']: m for m in M['meshes']}
h = d['hair']; P = np.array(h['pos']); I = np.array(h['idx']).reshape(-1, 3)
eyes = np.array(d['eyes']['pos']); eye_z = eyes[:, 2].max()
B = np.array(d['body']['pos']); BI = np.array(d['body']['idx']).reshape(-1, 3)
N = np.zeros_like(B); fn = np.cross(B[BI[:, 1]] - B[BI[:, 0]], B[BI[:, 2]] - B[BI[:, 0]])
for j in range(3): np.add.at(N, BI[:, j], fn)
N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
sel = B[:, 1] > 5.5; BP, BN = B[sel], N[sel]
# 같은 자리의 점(그림 이음매)은 함께 움직이게 위치로 묶는다
key = {tuple(np.round(p, 5)): k for k, p in enumerate(P)}
grp = np.array([key[tuple(np.round(p, 5))] for p in P])
nb = [set() for _ in range(len(P))]
for a, b, c in I:
    for x, y in ((a, b), (b, c), (c, a)):
        nb[grp[x]].add(grp[y]); nb[grp[y]].add(grp[x])
w = np.clip((Y_HI - P[:, 1]) / 0.4, 0, 1) * (P[:, 2] < eye_z - 0.05)   # 아래쪽 옆·뒷머리만, 앞머리 제외
reps = np.unique(grp)
for it in range(IT * 2):   # 타우빈 평활: 줄이는 단계(+0.5)와 부풀리는 단계(-0.53)를 번갈아 해서 부피가 줄지 않게
    lam = 0.5 if it % 2 == 0 else -0.53
    Q = P.copy()
    for r in reps:
        if w[r] == 0 or not nb[r]: continue
        m = P[list(nb[r])].mean(0); Q[r] = P[r] + lam * w[r] * (m - P[r])
    P = Q[grp]
for i in reps:   # 살 밖에 남기기
    if w[i] == 0: continue
    dd = np.sum((BP - P[i]) ** 2, 1)
    for j in np.argsort(dd)[:8]:
        s = np.dot(P[i] - BP[j], BN[j])
        if s < MIN: P[i] += (MIN - s) * BN[j]
P = P[grp]
moved = np.abs(P - np.array(h['pos'])).max()
h['pos'] = P.tolist(); json.dump(M, open(DST, 'w')); print('hair smoothed, max move', round(float(moved), 3))
