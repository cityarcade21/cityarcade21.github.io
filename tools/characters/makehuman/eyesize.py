# 눈 크기 바꾸기 (2026-12-04 사용자: 눈 크기를 지금의 90%로)
# python3 eyesize.py 입력.json 출력.json   (환경 변수 EYE)
# 눈알(eyes)은 눈 가운데를 중심으로 통째로 EYE배. 눈꺼풀·눈가 살(body)과 속눈썹(lashes)은 눈 가운데에서 가까울수록 같은 배율로,
# 멀어질수록(0.2→0.32) 원래대로 돌아가게 줄여서 눈 둘레가 자연스럽게 이어지게 한다. 눈썹은 그대로
import json, os, sys
import numpy as np

SRC, DST = sys.argv[1], sys.argv[2]
EYE = float(os.environ.get('EYE', '0.9'))
M = json.load(open(SRC)); g = lambda n: next(m for m in M['meshes'] if m['name'] == n)
E = np.array(g('eyes')['pos'], float)
C = [(E[s] .min(0) + E[s].max(0)) / 2 for s in (E[:, 0] > 0, E[:, 0] < 0)]  # 양쪽 눈알 가운데


def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


for name in ('eyes', 'body', 'lashes'):
    m = g(name); P = np.array(m['pos'], float)
    for c in C:
        side = np.sign(c[0]) * P[:, 0] > 0
        d = np.linalg.norm(P - c, axis=1)
        w = side * (1.0 if name == 'eyes' else 1 - ss(0.2, 0.32, d))
        P += (P - c) * ((EYE - 1) * w)[:, None]
    m['pos'] = P.tolist(); m.pop('n', None)
json.dump(M, open(DST, 'w'), separators=(',', ':'))
print('eye', EYE, 'centers', [c.round(3).tolist() for c in C])
