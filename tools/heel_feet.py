#!/usr/bin/env python3
"""하이힐 옷에 케이 진짜 발 넣기 (2026-12-18 룸1009호13, 사용자 시안 C 선택).
python3 tools/heel_feet.py            → chars/kay/outfits/ 의 heels 있는 옷 전부
python3 tools/heel_feet.py kal bunny  → 그 옷만

- 몸 발: chars/kay/hero_game.json body.feetIdx(tools/body_feet_fill.py가 채운 발 삼각형) 중
  구두가 덮지 않는 면만 옷 파일 "bodyFeet"(몸 점 번호, 삼각형 3개씩)에 적는다. 화면 코드(index.html·dance/dance.js·casino/kay.js)는
  옷을 입을 때 몸 idx 뒤에 bodyFeet를 붙여 그린다.
- 구두가 덮는 면: tools/heel_feet_cover.json(feet 삼각형 번호). 하이힐 자세(게임 그대로, foot·toe 40°) 브라우저에서
  발 점마다 구두를 위·아래로 쏘아 세 점 모두 맞은 삼각형. 다시 만들기: 서버 8830 켜고
  node tools/heel_feet_cover.js cocktail > x.json 의 cocktail 목록을 저장(20벌 구두 모양이 모두 같아 한 벌로 충분).
- 옷의 뭉툭한 발(skin 중 몸이 잘린 높이 CUT 아래 면)은 지운다. 다시 돌려도 같은 결과(원래 skin 면은 "skinFeet0"에 보관).
"""
import json, sys, os, glob
import numpy as np
R0 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(R0, 'chars', 'kay')
body = [m for m in json.load(open(os.path.join(D, 'hero_game.json')))['meshes'] if m['name'] == 'body'][0]
P = np.array(body['pos']); FI = np.array(body['feetIdx']).reshape(-1, 3)
CUT = P[:body['feet0'], 1].min() + 1e-3   # 몸이 원래 잘려 있던 높이(채우기 전 가장 낮은 점)
COV = set(json.load(open(os.path.join(R0, 'tools', 'heel_feet_cover.json'))))  # 하이힐 자세에서 구두가 덮는 feet 삼각형 번호
names = sys.argv[1:] or [os.path.basename(f)[:-5] for f in sorted(glob.glob(os.path.join(D, 'outfits', '*.json')))]
for n in names:
    f = os.path.join(D, 'outfits', n + '.json')
    try: O = json.load(open(f))
    except Exception: continue
    if not isinstance(O, dict) or 'meshes' not in O: continue
    hm = [m for m in O['meshes'] if m['name'] == 'heels']
    if not hm: continue
    keep = [t for i, t in enumerate(FI) if i not in COV]
    O['bodyFeet'] = [int(x) for t in keep for x in t]
    for m in O['meshes']:
        if m['name'] != 'skin': continue
        I0 = m.get('skinFeet0') or m['idx']; m['skinFeet0'] = I0
        S = m['pos']; m['idx'] = [x for t in range(0, len(I0), 3) if max(S[i][1] for i in I0[t:t + 3]) >= CUT for x in I0[t:t + 3]]
    json.dump(O, open(f, 'w'), separators=(',', ':'))
    print(n, '발 면', len(keep), '/', len(FI))
