#!/usr/bin/env python3
"""잭 셔츠 소매 머리(어깨·위팔 위쪽)가 부풀어 보이는 것 줄이기(2026-12-21 잭개선1).
까닭: 소매 점 일부가 어깨 쪽(높이 6~7.6)에서 몸보다 4~8cm 떠 있었다(다른 곳은 1~2cm).
고침: 소매(uv v ≥ .79) 점 중 Y0 위에서 가장 가까운 몸 점과의 거리가 G보다 멀면 그 방향으로 G까지 당긴다(Y0~Y1 부드럽게).
python3 tools/characters/makehuman/jack/shirt_sleeve.py <옷.json…>   (shirt_shoulder.py 뒤. 다시 돌려도 결과 같음)  환경값 G(.2) Y0(5.6) Y1(6.1)"""
import json, sys, os, numpy as np
from scipy.spatial import cKDTree
E = lambda k, v: float(os.environ.get(k, v)); G, Y0, Y1 = E('G', .2), E('Y0', 5.6), E('Y1', 6.1)
b = np.array(json.load(open('chars/jack/outfits/base.json'))['meshes'][0]['pos'], float); T = cKDTree(b)
for f in sys.argv[1:]:
    O = json.load(open(f)); n = 0
    for m in O['meshes']:
        if m['name'] != 'shirt': continue
        P = np.array(m['pos'], float); U = np.array(m['uv'], float).reshape(-1, 2)
        idx = np.where((U[:, 1] >= .79) & (U[:, 1] < .982) & (P[:, 1] > Y0))[0]
        d, j = T.query(P[idx])
        for i, di, ji in zip(idx, d, j):
            if di <= G: continue
            w = min(1, (P[i, 1] - Y0) / (Y1 - Y0)); w = w * w * (3 - 2 * w)
            P[i] -= (P[i] - b[ji]) / di * (di - G) * w; n += 1
        m['pos'] = np.round(P, 5).tolist()
    json.dump(O, open(f, 'w'), separators=(',', ':')); print(f, '당긴 점', n)
