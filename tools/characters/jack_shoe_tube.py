#!/usr/bin/env python3
"""잭 신발 목 통(양말처럼 정강이까지 솟은 회색 통)이 긴 바지를 뚫고 회색 얼룩으로 보이는 것 고치기(2026-12-21 잭개선1).
통을 위로 갈수록 다리 축 쪽으로 가늘게 줄인다(지우지 않음: 테니스 반바지에서는 양말로 보임).
python3 tools/characters/jack_shoe_tube.py [k=0.72] [y0=-6.95] [y1=-6.45]   y0 아래는 그대로, y1 위는 k배, 사이는 부드럽게
고치는 파일: chars/jack/jack_game.json(고르기 카드), chars/jack/outfits/base.json(게임·카지노). 원본 신발 점은 tools/characters/jack_shoes_pos0.json(처음 한 번 저장)에서 읽어 다시 돌려도 같은 결과"""
import json, sys, os, numpy as np
O = 'tools/characters/jack_shoes_pos0.json'
if not os.path.exists(O):
    json.dump({f: [m for m in json.load(open(f))['meshes'] if m['name'] == 'shoes'][0]['pos'] for f in ('chars/jack/jack_game.json', 'chars/jack/outfits/base.json')}, open(O, 'w'), separators=(',', ':'))
ORIG = json.load(open(O))
k = float(sys.argv[1]) if len(sys.argv) > 1 else .72
y0 = float(sys.argv[2]) if len(sys.argv) > 2 else -6.95
y1 = float(sys.argv[3]) if len(sys.argv) > 3 else -6.45
for f in ('chars/jack/jack_game.json', 'chars/jack/outfits/base.json'):
    d = json.load(open(f)); m = [m for m in d['meshes'] if m['name'] == 'shoes'][0]
    P = np.array(ORIG[f], float); Q = P.copy()
    for sd in (1, -1):
        top = (P[:, 1] > y1) & (np.sign(P[:, 0]) == sd); c = P[top][:, [0, 2]].mean(0)   # 통 축(위쪽 점들 가운데)
        s = np.sign(P[:, 0]) == sd
        t = np.clip((P[:, 1] - y0) / (y1 - y0), 0, 1); t = t * t * (3 - 2 * t); f_ = 1 - (1 - k) * t
        Q[s, 0] = c[0] + (P[s, 0] - c[0]) * f_[s]; Q[s, 2] = c[1] + (P[s, 2] - c[1]) * f_[s]
    m['pos'] = np.round(Q, 5).tolist()
    json.dump(d, open(f, 'w'), separators=(',', ':'))
    print(f, '바뀐 점', int((np.abs(Q - P).sum(1) > 1e-6).sum()))
