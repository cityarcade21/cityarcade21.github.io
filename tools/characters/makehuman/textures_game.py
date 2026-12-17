# 게임용 그림 줄이기: python3 textures_game.py preview_v2/hero_game.json game/
# 그림 크기를 줄이고(피부 1024, 옷·신발·모자 512, 머리 512, 눈·눈썹·속눈썹 256), 투명 그림은 256색 PNG로, 머리 노멀맵은 뺀다.
# 얼굴 다듬기(2026-12-04): 피부 그림의 입술을 조금 또렷하게, 얼굴 부분만 살짝 선명하게(피부 품질 88), 눈썹은 조금 진하게.
# 결과 폴더에 hero_game.json(그림 이름을 바꾼 것)과 그림을 쓴다.
import json, os, sys
from PIL import Image, ImageFilter, ImageChops
import numpy as np
SRC, OUT = sys.argv[1], sys.argv[2]
D = os.path.dirname(os.path.abspath(SRC)); os.makedirs(OUT, exist_ok=True)
LIPS = float(os.environ.get('LIPS', '0.6'))      # 입술 진하게 하는 세기(0이면 안 함)
SHARP = int(os.environ.get('SHARP', '70'))       # 얼굴 선명하게 하는 세기(%)
BROW = float(os.environ.get('BROW', '0.8'))      # 눈썹 밝기 배율(작을수록 진함)
# 피부 그림(1024) 안의 자리. 얼굴은 옆으로 누워 있다(입이 오른쪽)
FACE_BOX = (640, 300, 1010, 760); LIP_BOX = (905, 495, 965, 565)


def feather(size, box, r):
    m = Image.new('L', size, 0); m.paste(255, box); return m.filter(ImageFilter.GaussianBlur(r))


def polish_skin(im):
    im = im.convert('RGB')
    if SHARP:
        sh = im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=SHARP, threshold=2))
        im = Image.composite(sh, im, feather(im.size, FACE_BOX, 30))
    if LIPS:
        a = np.asarray(im).astype(float); x0, y0, x1, y1 = LIP_BOX
        r, g = a[y0:y1, x0:x1, 0], a[y0:y1, x0:x1, 1]
        red = r - g; base = np.median(red)
        w = np.clip((red - base - 8) / 30, 0, 1)
        w = np.asarray(Image.fromarray((w*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))).astype(float) / 255 * LIPS
        tgt = a[y0:y1, x0:x1] * np.array([0.93, 0.72, 0.76])  # 짙은 장밋빛 쪽으로
        a[y0:y1, x0:x1] = a[y0:y1, x0:x1] * (1 - w[..., None]) + tgt * w[..., None]
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    return im


def polish_brows(im):
    a = np.asarray(im.convert('RGBA')).astype(float)
    a[..., :3] *= BROW; a[..., 3] = np.minimum(255, a[..., 3] * (1 + (1 - BROW) * 1.5))
    return Image.fromarray(a.astype(np.uint8), 'RGBA')


SIZE = {'body': 1024, 'eyes': 256, 'brows': 256, 'lashes': 256, 'hair': 512}  # 나머지 512
KEEPTEX = set(filter(None, os.environ.get('KEEPTEX', '').split(',')))  # 여러 메시가 함께 쓰는 작은 색 칸 그림(마녀 w_gear.png)은 줄이지 않고 그대로 한 번만 복사
M = json.load(open(SRC)); tot = 0; kept = set()
for m in M['meshes']:
    m.pop('nrm', None)
    if m['tex'] in KEEPTEX:
        if m['tex'] not in kept:
            Image.open(os.path.join(D, m['tex'])).save(os.path.join(OUT, m['tex']), optimize=True); kept.add(m['tex'])
            tot += os.path.getsize(os.path.join(OUT, m['tex']))
        print(f"{m['name']:7s} {m['tex']:11s} 그대로"); continue
    im = Image.open(os.path.join(D, m['tex'])); n = SIZE.get(m['name'], 512)
    im = im.resize((n, n), Image.LANCZOS)
    if m['name'] == 'body': im = polish_skin(im)
    if m['name'] == 'brows': im = polish_brows(im)
    if im.mode == 'RGBA':
        name = f"{m['name']}.png"; im.quantize(256, method=Image.Quantize.FASTOCTREE).save(os.path.join(OUT, name), optimize=True)
    else:
        name = f"{m['name']}.jpg"; im.convert('RGB').save(os.path.join(OUT, name), quality=88 if m['name'] == 'body' else 78, optimize=True)
    m['tex'] = name; s = os.path.getsize(os.path.join(OUT, name)); tot += s
    print(f"{m['name']:7s} {name:11s} {n}px {s//1024} KB")
json.dump(M, open(os.path.join(OUT, 'hero_game.json'), 'w'), separators=(',', ':'))
print('textures', tot//1024, 'KB, model', os.path.getsize(os.path.join(OUT, 'hero_game.json'))//1024, 'KB')
