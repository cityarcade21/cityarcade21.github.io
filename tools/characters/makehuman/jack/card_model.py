#!/usr/bin/env python3
"""잭 고르기 카드 모델(chars/jack/jack_game.json) = 게임 몸(outfits/base.json) + 옷 한 벌(기본 suit_01), 2026-12-21 잭개선1.
예전 카드 모델은 셔츠 그림(suit.jpg)에 주름·얼룩이 그려져 있었다(사용자 "상의주름제거"). 이제 게임과 같은 몸·옷을 쓴다.
옷이 가리는 몸 면(hide)은 빼고, 셔츠·바지는 이름을 suit로(chars/idle.js가 suit를 양면으로 그림). 그림은 outfits/ 것을 가리킨다.
python3 tools/characters/makehuman/jack/card_model.py [옷 id=suit_01] [저장소 뿌리=.]"""
import json, sys, os
FIT = sys.argv[1] if len(sys.argv) > 1 else 'suit_01'; R = os.path.join(sys.argv[2] if len(sys.argv) > 2 else '.', 'chars/jack/')
L = next(o for o in json.load(open(R + 'outfits/list.json')) if o['id'] == FIT)
B = json.load(open(R + 'outfits/base.json')); S = json.load(open(R + 'outfits/' + L['shape'] + '.json'))
hid = set()
for s, n in zip(S['hide'][0::2], S['hide'][1::2]): hid.update(range(s, s + n))
out = []
for m in B['meshes']:
    m = dict(m); m['tex'] = 'outfits/' + (L.get('base', {}).get(m['name']) or m['tex'])
    if m['name'] == 'body':
        I = m['idx']; m['idx'] = [x for f in range(len(I) // 3) if f not in hid for x in I[3 * f:3 * f + 3]]
        m.pop('feetIdx', None); m.pop('feet0', None)
    out.append(m)
for m in S['meshes']:
    m = dict(m); m['tex'] = 'outfits/' + L['tex'][m['name']]
    if m['name'] in ('shirt', 'pants'): m['name'] = 'suit'
    out.insert(len(out) - 1, m)
json.dump({'bones': B['bones'], 'meshes': out}, open(R + 'jack_game.json', 'w'), separators=(',', ':'))
print(R + 'jack_game.json', [(m['name'], len(m['idx']) // 3) for m in out])
