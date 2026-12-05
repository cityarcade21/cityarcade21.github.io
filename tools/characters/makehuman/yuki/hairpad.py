# 머리 그림의 테두리 바깥 칸을 바로 안쪽 칸 값으로 채운다 (2026-12-05, 유키6 세션)
# python3 hairpad.py 입력.json 출력.json   (그림은 출력.json 폴더에 <원래 이름>_p.png로 새로 쓴다)
# 왜: 앞머리 그림은 면 안쪽만 가닥 모양대로 투명하고, 면이 덮지 않는 테두리 바깥 칸은 불투명한 머리색이었다.
#     그림을 읽을 때 이웃 칸이 섞이므로 이마 가운데(가르마 자리) 그림 이음매를 따라 아주 가는 세로 줄이 이마에 비쳤다.
#     면이 덮지 않는 칸을 이웃한 덮인 칸의 값으로 한 칸씩 PAD번 넓혀 채우면 이음매 양쪽이 같아져 줄이 사라진다. 불투명한 곳의 이음매는 그대로 불투명
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw
M = json.load(open(sys.argv[1])); D = os.path.dirname(os.path.abspath(sys.argv[2])); S = os.path.dirname(os.path.abspath(sys.argv[1]))
PAD = int(os.environ.get('PAD', 8))
h = [m for m in M['meshes'] if m['name'] == 'hair'][0]
src = os.path.join(S, h['tex']) if os.path.exists(os.path.join(S, h['tex'])) else os.path.join(D, h['tex'])
im = Image.open(src).convert('RGBA'); W, H = im.size
uv = np.array(h['uv']).reshape(-1, 2); F = np.array(h['idx']).reshape(-1, 3)
cov = Image.new('L', (W, H), 0); dr = ImageDraw.Draw(cov)
for f in F: dr.polygon([(uv[i, 0] * W, (1 - uv[i, 1]) * H) for i in f], fill=255)
c = np.array(cov) > 0; a = np.array(im).astype(float); n0 = (~c).sum()
for _ in range(PAD):
    acc = np.zeros_like(a); cnt = np.zeros((H, W))
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        cs = np.roll(c, (dy, dx), (0, 1)); acc += np.roll(a, (dy, dx), (0, 1)) * cs[..., None]; cnt += cs
    new = (~c) & (cnt > 0); a[new] = acc[new] / cnt[new][:, None]; c = c | new
name = os.path.splitext(h['tex'])[0] + '_p.png'; Image.fromarray(np.uint8(np.round(a))).save(os.path.join(D, name)); h['tex'] = name
print('hairpad: filled', int(n0 - (~c).sum()), 'texels ->', name)
json.dump(M, open(sys.argv[2], 'w'), separators=(',', ':'))
