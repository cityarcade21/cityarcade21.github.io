# 게임용 그림 줄이기: python3 textures_game.py preview_v2/hero_game.json game/
# 그림 크기를 줄이고(피부 1024, 옷·신발·모자 512, 머리 512, 눈·눈썹·속눈썹 256), 투명 그림은 256색 PNG로, 머리 노멀맵은 뺀다.
# 결과 폴더에 hero_game.json(그림 이름을 바꾼 것)과 그림을 쓴다.
import json, os, sys
from PIL import Image
SRC, OUT = sys.argv[1], sys.argv[2]
D = os.path.dirname(os.path.abspath(SRC)); os.makedirs(OUT, exist_ok=True)
SIZE = {'body': 1024, 'eyes': 256, 'brows': 256, 'lashes': 256, 'hair': 512}  # 나머지 512
M = json.load(open(SRC)); tot = 0
for m in M['meshes']:
    m.pop('nrm', None)
    im = Image.open(os.path.join(D, m['tex'])); n = SIZE.get(m['name'], 512)
    im = im.resize((n, n), Image.LANCZOS)
    if im.mode == 'RGBA':
        name = f"{m['name']}.png"; im.quantize(256, method=Image.Quantize.FASTOCTREE).save(os.path.join(OUT, name), optimize=True)
    else:
        name = f"{m['name']}.jpg"; im.convert('RGB').save(os.path.join(OUT, name), quality=82 if m['name'] == 'body' else 78, optimize=True)
    m['tex'] = name; s = os.path.getsize(os.path.join(OUT, name)); tot += s
    print(f"{m['name']:7s} {name:11s} {n}px {s//1024} KB")
json.dump(M, open(os.path.join(OUT, 'hero_game.json'), 'w'), separators=(',', ':'))
print('textures', tot//1024, 'KB, model', os.path.getsize(os.path.join(OUT, 'hero_game.json'))//1024, 'KB')
