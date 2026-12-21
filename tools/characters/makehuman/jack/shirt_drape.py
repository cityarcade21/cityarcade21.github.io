#!/usr/bin/env python3
"""잭 셔츠 가슴을 곧게 떨어지게(2026-12-21 잭개선1, 사용자 "옷 튀어나오는 부분 수정"·"전부 다 하기").
까닭: 셔츠가 몸을 따라 가슴 아래로 다시 들어가서 옆에서 보면 가슴이 둥글게 나와 보였다(근육 0이어도 같음).
고침: 앞판을 세로줄(x 띠)마다 가슴 꼭대기(Y 5.2~6.9 가장 앞)를 찾고, 그 아래는 꼭대기에서 SL 기울기로 곧게 떨어지는 선보다
  안쪽에 있으면 그 선까지 내민다(몸에서 멀어지기만 하므로 몸이 뚫고 나오지 않음). 허리(YW0~YW1)에서 원래 자리로 섞어 바지에 넣어 입은 모양은 그대로.
python3 tools/characters/makehuman/jack/shirt_drape.py <옷.json…>   (suit.py → hide_armpit.py → shirt_shoulder.py 뒤에 한 번만. 허리 섞기 때문에 다시 돌리면 조금 더 나옴)
환경값: SL(.10) YW0(3.2) YW1(4.2) XW(1.9) BX(.25 x 띠 폭)"""
import json, sys, os, numpy as np
E = lambda k, v: float(os.environ.get(k, v))
SL, YW0, YW1, XW, BX = E('SL', .10), E('YW0', 3.2), E('YW1', 4.2), E('XW', 1.9), E('BX', .25)
for f in sys.argv[1:]:
    O = json.load(open(f)); n = 0
    for m in O['meshes']:
        if m['name'] != 'shirt': continue
        P = np.array(m['pos'], float); fr = (P[:, 2] > 0.3) & (np.abs(P[:, 0]) < XW) & (P[:, 1] < 7.0)
        for x0 in np.arange(-XW, XW, BX):
            band = fr & (np.abs(P[:, 0] - x0) < BX / 2); pk = band & (P[:, 1] > 5.2) & (P[:, 1] < 6.9)
            if not pk.any(): continue
            j = np.where(pk)[0][np.argmax(P[pk, 2])]; py, pz = P[j, 1], P[j, 2]
            for i in np.where(band & (P[:, 1] < py))[0]:
                t = pz - SL * (py - P[i, 1]); w = np.clip((P[i, 1] - YW0) / (YW1 - YW0), 0, 1); w = w * w * (3 - 2 * w)
                if P[i, 2] < t: P[i, 2] += (t - P[i, 2]) * w; n += 1
        m['pos'] = np.round(P, 5).tolist()
    json.dump(O, open(f, 'w'), separators=(',', ':')); print(f, '내민 점', n)
