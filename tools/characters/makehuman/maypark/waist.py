# 허리 둘레 재기(cm, 2026-12-16 메이파커): python3 maypark/waist.py <king.json>  (몸 그물을 허리뼈 높이에서 잘라 볼록 껍질 둘레)
import json, sys, numpy as np
def hull_len(q):
    q = sorted(map(tuple, q)); cr = lambda o, a, b: (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p_ in q:
        while len(lo) > 1 and cr(lo[-2], lo[-1], p_) <= 0: lo.pop()
        lo.append(p_)
    for p_ in reversed(q):
        while len(up) > 1 and cr(up[-2], up[-1], p_) <= 0: up.pop()
        up.append(p_)
    h = np.array(lo[:-1] + up[:-1]); return float(np.linalg.norm(h - np.roll(h, 1, 0), axis=1).sum())
M = json.load(open(sys.argv[1])); B = {b['name']: np.array(b['head']) for b in M['bones']}
P = np.array([m for m in M['meshes'] if m['name'] == 'body'][0]['pos'])
wy = B['spine_02'][1]; best = 1e9
for dy in np.linspace(-0.6, 0.6, 13):   # 허리뼈 둘레에서 가장 가는 곳
    q = P[(np.abs(P[:, 1] - wy - dy) < 0.03) & (np.abs(P[:, 0]) < 1.6)][:, [0, 2]]
    if len(q) > 10: best = min(best, hull_len(q))
print(round(best * 10, 1))
