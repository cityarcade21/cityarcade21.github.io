#!/usr/bin/env python3
"""앞 목선 가장자리 고르게 펴기 (2026-12-23 의상 점검, 브라수트 캐미솔 목선 톱니).

옷 조각의 윗 가장자리 고리에서 앞 목선 점(z>Z, YLO<y<Y, |x|<X)을 골라 높이 y와 앞뒤 z를 |x|의 매끈한 곡선(3차)에 맞춘다.
그물을 잘라 만든 옷은 목선 점이 계단처럼 놓여 톱니로 보인다. 끈과 만나는 끝(|x| X0~X)은 원래 자리로 부드럽게 이어 준다.

쓰는 법:  python3 tools/neckline_smooth.py <옷 파일.json> <조각 이름> [--z 1.1] [--ylo 3.5] [--y 5.1] [--x 1.0] [--x0 .8] [--write]
"""
import json, sys, numpy as np
from collections import defaultdict
a = [x for x in sys.argv[1:] if not x.startswith('--')]
opt = {sys.argv[i]: sys.argv[i + 1] for i in range(len(sys.argv) - 1) if sys.argv[i].startswith('--') and not sys.argv[i + 1].startswith('--')}
Z, Y, X, X0 = float(opt.get('--z', 1.1)), float(opt.get('--y', 5.1)), float(opt.get('--x', 1.0)), float(opt.get('--x0', .8))
D = json.load(open(a[0])); m = next(m for m in D['meshes'] if m['name'] == a[1])
nested = isinstance(m['pos'][0], list); P = np.array(m['pos'], float).reshape(-1, 3); I = np.array(m['idx']).reshape(-1, 3)
key = {}; w = np.array([key.setdefault(tuple(np.round(p, 4)), len(key)) for p in P])
W = w[I]; W = W[(W[:, 0] != W[:, 1]) & (W[:, 1] != W[:, 2]) & (W[:, 0] != W[:, 2])]
e = defaultdict(int)
for i, j in ((0, 1), (1, 2), (2, 0)):
    for u, v in zip(W[:, i], W[:, j]): e[(min(u, v), max(u, v))] += 1
bd = np.zeros(len(key), bool)
for (u, v), c in e.items():
    if c == 1: bd[u] = bd[v] = True
sel = bd[w] & (P[:, 2] > Z) & (P[:, 1] > float(opt.get('--ylo', 3.5))) & (P[:, 1] < Y) & (abs(P[:, 0]) < X)
ax = abs(P[sel, 0]); cy = np.polyfit(ax, P[sel, 1], 3); cz = np.polyfit(ax, P[sel, 2], 3)
k = 1 - np.clip((ax - X0) / (X - X0), 0, 1) ** 2 * (3 - 2 * np.clip((ax - X0) / (X - X0), 0, 1))
dy = (np.polyval(cy, ax) - P[sel, 1]) * k; dz = (np.polyval(cz, ax) - P[sel, 2]) * k
print(a[0], a[1], '목선 점', int(sel.sum()), '높이 고침 최대 %.3f 평균 %.3f, 앞뒤 고침 최대 %.3f' % (abs(dy).max(), abs(dy).mean(), abs(dz).max()))
if '--write' in sys.argv:
    P[sel, 1] += dy; P[sel, 2] += dz
    m['pos'] = np.round(P, 4).tolist() if nested else np.round(P, 4).reshape(-1).tolist()
    json.dump(D, open(a[0], 'w'), separators=(',', ':')); print('  저장함')
