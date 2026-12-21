#!/usr/bin/env python3
"""잭 게임 몸을 촘촘한 몸으로(2026-12-21 잭개선1, 사용자 "촘촘한 몸" 1번).
make_jack_base.sh가 만든 고해상도 jack.json의 body(약 2만 2천 면, 뼈 무게 그대로)를 게임 base.json body 자리에 넣는다.
눈·눈썹·속눈썹·신발·머리·뼈는 base.json 것을 그대로 둔다(신발 목 통 줄임 tools/characters/jack_shoe_tube.py 포함).
python3 tools/characters/makehuman/jack/dense_base.py <고해상도 jack.json> [base.json=chars/jack/outfits/base.json]
그 다음 순서(저장소 뿌리에서):
  UNITS=all python3 -I tools/characters/makehuman/expr_game.py chars/jack/outfits/base.json   (표정 34개, 발 채우기보다 먼저)
  python3 tools/body_feet_fill.py chars/jack/outfits/base.json          (신발 속 발 채우기, pyfqmr 필요)
  python3 tools/midori_fit/remap_hide.py <옛 base.json> chars/jack/outfits/base.json chars/jack/outfits/{suit,bare,tennis,seonbi,usmc_svc,usmc_full}.json
     (옷을 suit.py로 새로 만들었으면 remap 대신 suit.py가 새 몸 번호로 hide를 만든다)
  python3 tools/characters/makehuman/jack/card_model.py    (고르기 카드 chars/jack/jack_game.json)"""
import json, sys, numpy as np
H = json.load(open(sys.argv[1])); dst = sys.argv[2] if len(sys.argv) > 2 else 'chars/jack/outfits/base.json'
B = json.load(open(dst)); hb = next(m for m in H['meshes'] if m['name'] == 'body')
hn = {b['name']: b['head'] for b in H['bones']}
d = max(np.abs(np.array(b['head']) - np.array(hn[b['name']])).max() for b in B['bones'])
print('뼈 차이 최대', round(float(d), 5), '(0이 아니면 bones도 고해상도 것으로 바꿈)')
if d > 1e-4: B['bones'] = H['bones']
P = np.array(hb['pos'], float); F = np.array(hb['idx']).reshape(-1, 3); N = np.zeros_like(P)
fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
for k in range(3): np.add.at(N, F[:, k], fn)
N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
for m in B['meshes']:
    if m['name'] == 'body':
        for k in ('morph', 'feetIdx', 'feet0'): m.pop(k, None)
        m.update(pos=np.round(P, 5).tolist(), uv=hb['uv'], idx=hb['idx'], skinIndex=hb['skinIndex'], skinWeight=hb['skinWeight'], n=np.round(N, 3).ravel().tolist())
json.dump(B, open(dst, 'w'), separators=(',', ':')); print(dst, '몸 면', len(F))
