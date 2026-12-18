#!/usr/bin/env python3
"""표준 맨몸 사진 준비/정리 (2026-12-18 몸표준화1). 사진은 스크래치에서만 보내고 커밋하지 않는다(CLAUDE.md '알몸 보기').
python3 tools/body_shot/prep.py make   → 임시 파일 생성(chars/*/outfits/_bare.json, chars/kay/_herobare.json, chars/bess/_bodynude.jpg)
python3 tools/body_shot/prep.py clean  → 임시 파일 삭제(찍은 뒤 꼭)
순서: prep.py make → 뿌리에서 python3 -m http.server 8830 --bind 127.0.0.1 → node tools/body_shot/shot.js <스크래치 폴더>
      → python3 tools/body_size.py --json > <폴더>/sizes.jsonl → python3 tools/body_shot/compose.py <폴더> → clean, 서버 끄기
- _bare.json = mh140.json의 skin만(하이힐 자세 heel 뺌). 케이는 bikiniwide skin의 발(y<-6.6)을 더함(케이 발은 단순한 모양)
- 베스 body.jpg에는 드레스 흰 장갑이 그려져 있어 사진용으로만 피부색으로 칠함
- shot.js: 미도리 0.969배. compose.py가 발바닥을 같은 바닥선에 맞춤(게임 댄스 화면의 미도리는 약 8cm 떠 있음 — 게임 반영 때 고칠 것)
"""
import json, sys, os, numpy as np
R = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'chars')
TMP = [f'{R}/{c}/outfits/_bare.json' for c in ('kay', 'ember', 'bess')] + [f'{R}/kay/_herobare.json', f'{R}/bess/_bodynude.jpg']
if sys.argv[1:] == ['clean']:
    for f in TMP:
        os.path.exists(f) and os.remove(f)
    sys.exit()
from PIL import Image, ImageFilter
for c in ('kay', 'ember', 'bess'):
    d = json.load(open(f'{R}/{c}/outfits/mh140.json'))
    d['meshes'] = [m for m in d['meshes'] if m['name'] == 'skin']; d['shape'] = '_bare'; d.pop('heel', None)
    if c == 'kay':
        sk = d['meshes'][0]
        b = [m for m in json.load(open(f'{R}/kay/outfits/bikiniwide.json'))['meshes'] if m['name'] == 'skin'][0]
        P, I, mp = b['pos'], b['idx'], {}
        for i in range(0, len(I), 3):
            t = I[i:i + 3]
            if max(P[v][1] for v in t) < -6.6:
                for v in t:
                    if v not in mp:
                        mp[v] = len(sk['pos']); sk['pos'].append(P[v]); sk['uv'].append(b['uv'][v])
                        sk['skinIndex'] += b['skinIndex'][4 * v:4 * v + 4]; sk['skinWeight'] += b['skinWeight'][4 * v:4 * v + 4]
                sk['idx'] += [mp[v] for v in t]
    json.dump(d, open(f'{R}/{c}/outfits/_bare.json', 'w'))
d = json.load(open(f'{R}/kay/hero_game.json')); d['meshes'] = [m for m in d['meshes'] if m['name'] not in ('tee', 'shorts', 'shoes')]
json.dump(d, open(f'{R}/kay/_herobare.json', 'w'))
im = np.array(Image.open(f'{R}/bess/body.jpg').convert('RGB')).astype(float)
mx, mn = im.max(2), im.min(2); mask = (mn > 170) & ((mx - mn) < 45)
skin = im[(~mask) & (im[:, :, 0] > 150) & (im[:, :, 0] < 235) & (mx - mn > 30)].mean(0)
mask = np.array(Image.fromarray((mask * 255).astype('uint8')).filter(ImageFilter.MaxFilter(7))) > 0
im[mask] = skin; Image.fromarray(im.clip(0, 255).astype('uint8')).save(f'{R}/bess/_bodynude.jpg', quality=92)
