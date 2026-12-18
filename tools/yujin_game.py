#!/usr/bin/env python3
"""유진 게임 모델(2026-12-18 유진4): 맨몸 모델(make_final.sh <재료> <출력> N) + 옷(garment 도구 출력) → 한 벌 모델.
python3 -I tools/yujin_game.py <맨몸 yujin.json> <옷.json> <저장.json>
옷의 hide(몸 삼각형 [시작,개수]…)로 옷 밑 몸 면을 숨기고 옷 조각을 붙인다. 그림 파일은 저장 폴더에 따로 둔다.
옷(사용자 선택 2026-12-18, 새로 만든 첫 시안 B·C 그대로): 
  yujin_game.json = 끈 없는 짧은 칵테일 드레스: outfits/cocktail.py <맨몸> <옷> + tex_cocktail.py cocktail_01.jpg '#f2e6d8'
  cardi_game.json = 앞 열린 긴 니트 카디건(한쪽 어깨 흘러내림, 안은 맨몸): outfits/cardi.py + tex_knit.py cardi_01.jpg '#efe6d6'
"""
import json, sys
B, O, D = sys.argv[1:4]
M = json.load(open(B)); G = json.load(open(O))
b = next(m for m in M['meshes'] if m['name'] == 'body'); nf = len(b['idx']) // 3; kill = bytearray(nf)
h = G.get('hide', [])
for i in range(0, len(h), 2):
    for j in range(h[i + 1]): kill[h[i] + j] = 1
b['idx'] = [b['idx'][3 * f + k] for f in range(nf) if not kill[f] for k in range(3)]
M['meshes'] += G['meshes']; M['YUJIN'] = G.get('shape', '')
json.dump(M, open(D, 'w'), separators=(',', ':'))
print(D, '숨긴 몸 면', sum(kill), '/', nf)
