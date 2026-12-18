#!/usr/bin/env python3
"""표준 맨몸 사진 준비/정리 (2026-12-18 몸표준화1). 사진은 스크래치에서만 보내고 커밋하지 않는다(CLAUDE.md '알몸 보기').
python3 tools/body_shot/prep.py make   → 임시 파일 생성(chars/*/outfits/_bare.json, chars/kay/_herobare.json, chars/bess/_bodynude.jpg)
python3 tools/body_shot/prep.py clean  → 임시 파일 삭제(찍은 뒤 꼭)
순서: prep.py make → 뿌리에서 python3 -m http.server 8830 --bind 127.0.0.1 → node tools/body_shot/shot.js <스크래치 폴더>
      → python3 tools/body_size.py --json > <폴더>/sizes.jsonl → python3 tools/body_shot/compose.py <폴더> → clean, 서버 끄기
- _bare.json = mh140.json의 skin만(하이힐 자세 heel 뺌). 케이는 맨발 파일 foot_bare.json을 더함
- 베스 body.jpg에는 드레스 흰 장갑이 그려져 있어 사진용으로만 피부색으로 칠함
- shot.js: compose.py가 발바닥을 같은 바닥선에 맞춤
- 6명(케이·세리나·베스·유진·메이·미도리, 2026-12-19 몸표준화5): 유진은 기본 표정이 사나워 사진용 표정(YJ_FACE = 유진 브랜치 faces_pure.json E + 입 다묾)을 점 자리에 더한 _E.json을 만들어 찍음
"""
import json, sys, os, numpy as np
R = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'chars')
TMP = [f'{R}/{c}/outfits/_bare.json' for c in ('kay', 'ember', 'bess')] + [f'{R}/kay/_herobare.json', f'{R}/bess/_bodynude.jpg', f'{R}/yujin/_E.json']
if sys.argv[1:] == ['clean']:
    for f in TMP:
        os.path.exists(f) and os.remove(f)
    sys.exit()
from PIL import Image, ImageFilter
for c in ('kay', 'ember', 'bess'):
    d = json.load(open(f'{R}/{c}/outfits/mh140.json'))
    d['meshes'] = [m for m in d['meshes'] if m['name'] == 'skin']; d['shape'] = '_bare'; d.pop('heel', None)
    if c == 'kay':   # 맨발(foot_bare.json, tools/kay_foot_fix.py)을 더함
        sk = d['meshes'][0]; b = json.load(open(f'{R}/kay/outfits/foot_bare.json'))['meshes'][0]; n = len(sk['pos'])
        sk['pos'] += b['pos']; sk['uv'] += b['uv']; sk['skinIndex'] += b['skinIndex']; sk['skinWeight'] += b['skinWeight']; sk['idx'] += [i + n for i in b['idx']]
    json.dump(d, open(f'{R}/{c}/outfits/_bare.json', 'w'))
d = json.load(open(f'{R}/kay/hero_game.json')); d['meshes'] = [m for m in d['meshes'] if m['name'] not in ('tee', 'shorts', 'shoes')]
json.dump(d, open(f'{R}/kay/_herobare.json', 'w'))
YJ_FACE = {'mouth-corner-puller': .3, 'mouth-compression': .4, 'mouth-elevation': .1, 'eyebrows-left-inner-up': 1, 'eyebrows-right-inner-up': 1, 'eyebrows-left-up': .5, 'eyebrows-right-up': .5, 'eye-left-slit': .1, 'eye-right-slit': .1}
d = json.load(open(f'{R}/yujin/yujin_game.json'))
for m in d['meshes']:
    for k, w in YJ_FACE.items():
        mo = (m.get('morph') or {}).get(k)
        if mo:
            for n, i in enumerate(mo['i']):
                for a in range(3):
                    m['pos'][i][a] += w * mo['d'][3 * n + a]
json.dump(d, open(f'{R}/yujin/_E.json', 'w'))
im = np.array(Image.open(f'{R}/bess/body.jpg').convert('RGB')).astype(float)
mx, mn = im.max(2), im.min(2); mask = (mn > 170) & ((mx - mn) < 45)
skin = im[(~mask) & (im[:, :, 0] > 150) & (im[:, :, 0] < 235) & (mx - mn > 30)].mean(0)
mask = np.array(Image.fromarray((mask * 255).astype('uint8')).filter(ImageFilter.MaxFilter(7))) > 0
im[mask] = skin; Image.fromarray(im.clip(0, 255).astype('uint8')).save(f'{R}/bess/_bodynude.jpg', quality=92)
