# 기본 몸(face_morph.py 결과)의 머리카락을 다른 머리 모양으로 바꾼다 (2026-12-11 사용자 "헤어스타일 10종")
# python3 hair_swap.py <기본 몸 폴더> <HAIR=... ONLYF=1 make_base_p.sh가 만든 f.json> <머리 그림 파일> <출력폴더>
import json, os, sys
from PIL import Image
D, FJ, TEX, OUT = sys.argv[1:5]; os.makedirs(OUT, exist_ok=True)
M = json.load(open(D + '/base.json')); N = json.load(open(FJ)); h = next(m for m in N['meshes'] if m['name'] == 'hair')
old = next(m for m in M['meshes'] if m['name'] == 'hair')
for k in ('morph', 'col', 'n'): h.pop(k, None)
h['tex'] = 'hair_src.png'; h['alpha'] = True; h['order'] = old.get('order', 3); h['double'] = True
M['meshes'] = [h if m['name'] == 'hair' else m for m in M['meshes']]
json.dump(M, open(OUT + '/base.json', 'w'), separators=(',', ':'))
im = Image.open(TEX).convert('RGBA'); im.thumbnail((1024, 1024)); im.save(OUT + '/hair_src.png')
for f in os.listdir(D):
    if f.endswith(('.jpg', '.png')) and not os.path.lexists(OUT + '/' + f): os.symlink(os.path.realpath(D + '/' + f), OUT + '/' + f)
print('hair', len(h['idx']) // 3, 'tris')
