# 미도리 볼살 채우기(2026-12-18 미도리13 사용자 "볼살이 너무 패인느낌인데 조금 채워서").
# python3 -I tools/midori_cheek.py <들어갈.json> <나올.json> <양>   (양: 볼 가운데를 밖으로 미는 거리, 모델 단위 0.1m. 예 .05 = 5mm)
# 볼 꺼진 자리(입꼬리 옆·광대 밑, |x| .44 · y 6.2 둘레)의 몸 점을 머리 세로축에서 바깥 방향(x, z−.55)으로 민다.
# 무게: 가운데에서 타원(가로 .17·세로 .19) 가우스로 줄어들고, 입술 쪽(|x|<.32)과 얼굴 뒤쪽(z<.35)은 0으로 줄인다. 몸(body)만 바꿈(표정 morph 값은 그대로 맞음)
import sys, json, numpy as np
src, dst, amt = sys.argv[1], sys.argv[2], float(sys.argv[3])
CX, CY, SX, SY, ZC = .44, 6.2, .17, .19, .55
ss = lambda e0, e1, v: np.clip((v - e0) / (e1 - e0), 0, 1) ** 2 * (3 - 2 * np.clip((v - e0) / (e1 - e0), 0, 1))
d = json.load(open(src))
for m in d['meshes']:
    if m['name'] != 'body': continue
    P = np.array(m['pos']); ax = np.abs(P[:, 0])
    w = np.exp(-(((ax - CX) / SX) ** 2 + ((P[:, 1] - CY) / SY) ** 2)) * ss(.22, .32, ax) * ss(.35, .6, P[:, 2])
    w[w < 1e-3] = 0
    dirv = np.c_[P[:, 0], np.zeros(len(P)), P[:, 2] - ZC]; dirv /= np.linalg.norm(dirv, axis=1, keepdims=True) + 1e-9
    P += dirv * (amt * w)[:, None]
    m['pos'] = np.round(P, 5).tolist(); print(m['name'], '움직인 점', int((w > 0).sum()), '가장 크게', round(float(amt * w.max()), 4))
json.dump(d, open(dst, 'w'), separators=(',', ':'))
