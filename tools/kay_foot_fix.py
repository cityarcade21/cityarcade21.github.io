#!/usr/bin/env python3
"""케이 맨발 만들기(2026-12-18 몸표준화2, 사용자 "케이 맨발 모양 고치기").
케이 게임 몸은 발목(y=-7.33)에서 잘려 있고, 옷 파일(bikiniwide 등 9벌 skin의 footN 뒤쪽)의 발은 발가락 없이 뭉툭한 구두용 발임.
→ 같은 골격을 쓰는 세리나의 발(bikini_game.json body, 발가락까지 온전함)을 가져와 맨발 전용 파일 chars/kay/outfits/foot_bare.json(skin만)으로 둠.
python3 tools/kay_foot_fix.py      (다시 돌리면 새로 만듦. 세리나 발을 다시 가져오므로 케이 몸을 고친 뒤에는 돌리지 말 것)
- 쓰는 곳: 표준 치수(body_size.py PEOPLE의 kay)와 표준 맨몸 사진(body_shot/prep.py). 게임 옷 목록에는 없음(맨발 케이가 필요해지면 이 skin을 합쳐 씀).
- 발목에 걸친 면부터 아래를 가져옴(틈이 안 나게 한 줄 겹침). 뼈 번호는 이름으로 다시 맞춤.
- 해 본 것: ① 베스 살(mh140 skin)의 발은 더 촘촘하지만 발가락 면이 비어 깨져 보임 ② 구두 옷 9벌의 발을 이 발로 바꾸면 발가락·뒤꿈치가 하이힐을 뚫음 → 구두 옷은 뭉툭한 발 그대로 둠."""
import json, os, numpy as np
R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'chars')
CUT = -7.33
kb = [b['name'] for b in json.load(open(R + '/kay/hero_game.json'))['bones']]
E = json.load(open(R + '/ember/bikini_game.json'))
bb = [b['name'] for b in E['bones']]
src = next(m for m in E['meshes'] if m['name'] == 'body')
P = np.array(src['pos'], float).reshape(-1, 3); F = np.array(src['idx']).reshape(-1, 3)
U = np.array(src['uv'], float).reshape(-1, 2); SI = np.array(src['skinIndex']).reshape(-1, 4); SW = np.array(src['skinWeight'], float).reshape(-1, 4)
F = F[P[F][:, :, 1].min(1) < CUT + .02]
use = np.unique(F); re = -np.ones(len(P), int); re[use] = np.arange(len(use))
ref = next(m for m in json.load(open(R + '/kay/outfits/mh140.json'))['meshes'] if m['name'] == 'skin')
m = {k: v for k, v in ref.items() if k not in ('pos', 'uv', 'idx', 'skinIndex', 'skinWeight', 'n', 'footN')}
m.update(pos=P[use].round(4).tolist(), uv=U[use].round(5).ravel().tolist() if not isinstance(ref['uv'][0], list) else U[use].round(5).tolist(),
         idx=re[F].ravel().tolist(), skinIndex=[kb.index(bb[i]) for i in SI[use].ravel()], skinWeight=SW[use].round(4).ravel().tolist())
json.dump({'shape': 'foot_bare', 'hide': [], 'meshes': [m]}, open(R + '/kay/outfits/foot_bare.json', 'w'), separators=(',', ':'))
print('foot_bare.json 발 점', len(use), '면', len(F))
