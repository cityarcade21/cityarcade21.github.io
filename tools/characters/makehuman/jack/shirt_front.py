#!/usr/bin/env python3
"""잭 셔츠 앞판 위쪽 선반 고치기(2026-12-21 잭개선1, 사용자 "옷 튀어나오는 부분 수정").
까닭: suit.py가 몸 단면을 감싸서 셔츠를 짜므로, 턱 밑·쇄골 사이 오목한 곳(높이 약 7~8.2)을 메우지 못하고 3~5cm 앞에 떠서
  옆에서 보면 가슴 위가 선반처럼 튀어나왔다(근육을 0으로 줄여도 그대로였음, 시안 jack_muscle_cands).
고침: 셔츠 앞쪽(z>0) 점 중 Y0 위는 바로 뒤 몸 표면(같은 x·y 둘레 R 안의 가장 앞 몸 점)에서 G보다 멀면 G까지 당긴다. Y0~Y1 사이는 부드럽게 섞는다.
python3 tools/characters/makehuman/jack/shirt_front.py <옷.json…>   (suit.py → hide_armpit.py → shirt_shoulder.py 뒤. 다시 돌려도 결과 같음)
등(SIDE=-1): 날개뼈 위(높이 6.4~7)가 3~6cm 떠 옆에서 등이 볼록했다 → SIDE=-1 Y0=5.9 Y1=6.3 YM=7.6 G=.15로 같은 방법
환경값: SIDE(1 앞, -1 등) G(.13) Y0(5.0) Y1(5.5) R(.18) XW(1.7, 이 폭 안만) YM(7.55, 이 위 깃은 건드리지 않음: 당기면 깃 끝이 들떴음)
가슴 앞(높이 5~7)도 셔츠가 몸보다 2~4cm 떠서 옆모습이 둥글게 나왔으므로 같이 당긴다"""
import json, sys, os, numpy as np
from scipy.spatial import cKDTree
E = lambda k, v: float(os.environ.get(k, v))
SD = E('SIDE', 1); G, Y0, Y1, R, XW, YM = E('G', .13), E('Y0', 5.0), E('Y1', 5.5), E('R', .18), E('XW', 1.7), E('YM', 7.55)
B = json.load(open('chars/jack/outfits/base.json')); b = np.array(B['meshes'][0]['pos'], float)
b = b[SD * b[:, 2] > 0]; T = cKDTree(b[:, :2])
for f in sys.argv[1:]:
    O = json.load(open(f)); n = 0
    for m in O['meshes']:
        if m['name'] not in ('shirt', 'vest'): continue
        P = np.array(m['pos'], float)
        for i in np.where((SD * P[:, 2] > 0) & (P[:, 1] > Y0) & (P[:, 1] < YM) & (np.abs(P[:, 0]) < XW))[0]:
            nb = T.query_ball_point(P[i, :2], R)
            if not nb: continue
            bz = (b[nb, 2] * SD).max() * SD; w = min(1, (P[i, 1] - Y0) / (Y1 - Y0)); w = w * w * (3 - 2 * w)
            if SD * (P[i, 2] - bz) > G: P[i, 2] -= SD * (SD * (P[i, 2] - bz) - G) * w; n += 1
        m['pos'] = np.round(P, 5).tolist()
    json.dump(O, open(f, 'w'), separators=(',', ':')); print(f, '당긴 점', n)
