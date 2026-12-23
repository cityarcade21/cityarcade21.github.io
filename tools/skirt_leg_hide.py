#!/usr/bin/env python3
"""긴 치마·통 넓은 바지 속 종아리 살 숨기기 (2026-12-23 의상 점검, mh27 흰 긴 치마 뒤 종아리 찢김).

무릎을 굽히면 종아리가 뒤로 나가는데 천은 따라가지 않아, 천 밖으로 종아리가 삐져나와 찢어진 것처럼 보인다.
옷 밑단보다 MARGIN 위부터 TOP 높이까지의 다리 살 면을 숨긴다(허벅지는 이미 숨겨져 있음).
 - 바탕 모델을 주면 hide 목록(몸 면 [시작,개수] 쌍)에 더함. 몸 면 순서는 바탕 모델에서 읽음(케이 hero_game.json, 나머지는 옷 파일의 base)
 - 바탕 모델을 안 주고 옷 파일에 살 조각(skin)이 있으면 그 면을 지움(원래 면은 skinLeg0에 보관). 케이·세리나의 종아리는 살 조각이 아니라 바탕 몸에서 나옴

쓰는 법:  python3 tools/skirt_leg_hide.py <옷 파일.json> <옷 조각 이름> [바탕 모델.json] [--margin .15] [--top -2.5] [--write]
"""
import json, sys, numpy as np
a = [x for x in sys.argv[1:] if not x.startswith('--')]
opt = {sys.argv[i]: sys.argv[i + 1] for i in range(len(sys.argv) - 1) if sys.argv[i].startswith('--') and not sys.argv[i + 1].startswith('--')}
MG, TOP = float(opt.get('--margin', .15)), float(opt.get('--top', -2.5))
D = json.load(open(a[0])); M = {m['name']: m for m in D['meshes']}
hem = np.array(M[a[1]]['pos'], float).reshape(-1, 3)[:, 1].min(); lo = hem + MG
if 'skin' in M and len(a) < 3:
    s = M['skin']; I0 = s.get('skinLeg0') or s['idx']; P = np.array(s['pos'], float).reshape(-1, 3); F = np.array(I0).reshape(-1, 3); cy = P[F].mean(1)[:, 1]
    kill = (cy > lo) & (cy < TOP); print(a[0], '밑단 %.2f, 살 조각 다리 면 %d개 중 %d개 숨김' % (hem, int((cy < TOP).sum()), int(kill.sum())))
    if '--write' in sys.argv and kill.any():
        s['skinLeg0'] = I0; s['idx'] = F[~kill].reshape(-1).tolist()
else:
    B = json.load(open(a[2])); b = next(m for m in B['meshes'] if m['name'] == 'body'); P = np.array(b['pos'], float).reshape(-1, 3); F = np.array(b['idx']).reshape(-1, 3); cy = P[F].mean(1)[:, 1]
    H = D['hide']; hd = np.zeros(len(F), bool)
    for i in range(0, len(H), 2): hd[H[i]:H[i] + H[i + 1]] = True
    kill = (cy > lo) & (cy < TOP) & ~hd; print(a[0], '밑단 %.2f, 몸 다리 면(높이 %.2f~%.2f) %d개 중 이미 숨김 %d, 새로 숨김 %d' % (hem, lo, TOP, int(((cy > lo) & (cy < TOP)).sum()), int(((cy > lo) & (cy < TOP) & hd).sum()), int(kill.sum())))
    if '--write' in sys.argv and kill.any():
        hd |= kill; R = []; i = 0
        while i < len(hd):
            if hd[i]:
                j = i
                while j < len(hd) and hd[j]: j += 1
                R += [i, j - i]; i = j
            else: i += 1
        D['hide'] = R
if '--write' in sys.argv and kill.any():
    json.dump(D, open(a[0], 'w'), separators=(',', ':')); print('  저장함')
