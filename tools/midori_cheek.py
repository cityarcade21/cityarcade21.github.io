# 미도리 볼살 채우기(2026-12-18 미도리13 사용자 "볼살이 너무 패인느낌인데 조금 채워서").
# python3 -I tools/midori_cheek.py <들어갈.json> <나올.json> <양>   (양: 볼 가운데를 밖으로 미는 거리, 모델 단위 0.1m. 예 .05 = 5mm)
# 볼 꺼진 자리(광대 밑 앞볼, |x| .46 · y 6.3 둘레)의 몸 점을 앞·바깥 방향(.7x, z−.55)으로 민다.
# 무게: 가운데에서 타원(가로 .14·세로 .17) 가우스로 줄어들고, 입술 쪽(|x|<.32)과 얼굴 옆·뒤(z<.68)는 0으로 줄인다
#  (첫 시안은 z>.35까지 밀어 귀밑 턱만 커졌음: 사용자 "볼살이 차야 되는데 귀밑부분만 커져버렸다"). 몸(body)만 바꿈(표정 morph 값은 그대로 맞음)
import sys, json, numpy as np
src, dst, amt = sys.argv[1], sys.argv[2], float(sys.argv[3])
CX, CY, SX, SY, ZC = .45, 6.32, .14, .17, .55
ss = lambda e0, e1, v: np.clip((v - e0) / (e1 - e0), 0, 1) ** 2 * (3 - 2 * np.clip((v - e0) / (e1 - e0), 0, 1))
d = json.load(open(src))
for m in d['meshes']:
    if m['name'] != 'body': continue
    P = np.array(m['pos']); ax = np.abs(P[:, 0])
    w = np.exp(-(((ax - CX) / SX) ** 2 + ((P[:, 1] - CY) / SY) ** 2)) * ss(.22, .32, ax) * ss(.68, .92, P[:, 2])
    w[w < 1e-3] = 0
    dirv = np.c_[P[:, 0] * .7, np.zeros(len(P)), P[:, 2] - ZC]; dirv /= np.linalg.norm(dirv, axis=1, keepdims=True) + 1e-9
    P += dirv * (amt * w)[:, None]
    m['pos'] = np.round(P, 5).tolist(); print(m['name'], '움직인 점', int((w > 0).sum()), '가장 크게', round(float(amt * w.max()), 4))
json.dump(d, open(dst, 'w'), separators=(',', ':'))
