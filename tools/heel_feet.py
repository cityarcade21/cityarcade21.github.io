#!/usr/bin/env python3
"""하이힐 옷에 케이 진짜 발 넣기 (2026-12-18 룸1009호13, 사용자 시안 C 선택).
python3 tools/heel_feet.py            → chars/kay/outfits/ 의 heels 있는 옷 전부
python3 tools/heel_feet.py kal bunny  → 그 옷만

- 몸 발: chars/kay/hero_game.json body.feetIdx(tools/body_feet_fill.py가 채운 발 삼각형) 중
  구두가 덮지 않는 면만 옷 파일 "bodyFeet"(몸 점 번호, 삼각형 3개씩)에 적는다. 화면 코드(index.html·dance/dance.js·casino/kay.js)는
  옷을 입을 때 몸 idx 뒤에 bodyFeet를 붙여 그린다.
- 구두가 덮는 면: 발 점마다 위에서 내려다본 같은 자리(xz 반경 R) 구두 점의 가장 높은 y를 '구두 윗선'으로 보고,
  삼각형 세 점이 모두 그 아래(EPS만큼 안쪽)면 숨김 → 앞코로 발가락이 뚫고 나오지 않고, 숨긴 경계는 구두 속이라 안 보임.
- 옷의 뭉툭한 발(skin 중 몸이 잘린 높이 CUT 아래 면)은 지운다. 다시 돌려도 같은 결과(원래 skin 면은 "skinFeet0"에 보관).
"""
import json, sys, os, glob
import numpy as np
R0 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(R0, 'chars', 'kay')
RAD, EPS = 0.25, -0.02
body = [m for m in json.load(open(os.path.join(D, 'hero_game.json')))['meshes'] if m['name'] == 'body'][0]
P = np.array(body['pos']); FI = np.array(body['feetIdx']).reshape(-1, 3)
CUT = P[:body['feet0'], 1].min() + 1e-3   # 몸이 원래 잘려 있던 높이(채우기 전 가장 낮은 점)
names = sys.argv[1:] or [os.path.basename(f)[:-5] for f in sorted(glob.glob(os.path.join(D, 'outfits', '*.json')))]
for n in names:
    f = os.path.join(D, 'outfits', n + '.json')
    try: O = json.load(open(f))
    except Exception: continue
    if not isinstance(O, dict) or 'meshes' not in O: continue
    hm = [m for m in O['meshes'] if m['name'] == 'heels']
    if not hm: continue
    H = np.array(hm[0]['pos'])
    fv = np.unique(FI)
    top = {}
    for v in fv:
        d = np.hypot(H[:, 0] - P[v, 0], H[:, 2] - P[v, 2]); k = d < RAD
        top[v] = H[k, 1].max() if k.any() else -1e9
    keep = [t for t in FI if not all(P[v, 1] < top[v] + EPS for v in t)]
    O['bodyFeet'] = [int(x) for t in keep for x in t]
    for m in O['meshes']:
        if m['name'] != 'skin': continue
        I0 = m.get('skinFeet0') or m['idx']; m['skinFeet0'] = I0
        S = m['pos']; m['idx'] = [x for t in range(0, len(I0), 3) if max(S[i][1] for i in I0[t:t + 3]) >= CUT for x in I0[t:t + 3]]
    json.dump(O, open(f, 'w'), separators=(',', ':'))
    print(n, '발 면', len(keep), '/', len(FI))
