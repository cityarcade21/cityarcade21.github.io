# 피부 그림을 밝고 매끈하게 (2026-12-05, 사용자 선택 "피부를 더 밝고 매끈하게")
# python3 skin_y.py 피부.jpg   (그 파일을 고쳐 쓴다. make_yuki.sh에서 SKIN=1일 때)
# 방법: 흐리게 한 그림을 바탕으로, 작은 얼룩·모공(차이가 작은 곳)은 지우고 입술·콧구멍·눈가 같은 뚜렷한 선(차이가 큰 곳)은 남긴다. 그다음 조금 밝게
import os, sys
import numpy as np
from PIL import Image, ImageFilter
E = lambda k, v: float(os.environ.get(k, v))
p = sys.argv[1]; im = Image.open(p).convert('RGB'); a = np.array(im).astype(float)
b = np.array(im.filter(ImageFilter.GaussianBlur(E('SKIN_R', 4)))).astype(float)
d = a - b; m = np.abs(d).max(2, keepdims=True); k = np.clip((m - 5) / 14, 0, 1); k = k * k * (3 - 2 * k)
o = b + d * (E('SKIN_KEEP', 0.25) + (1 - E('SKIN_KEEP', 0.25)) * k)
g = E('SKIN_BRIGHT', 0.10); o = 255 * (o / 255) ** (1 - g * 1.2) ; o = o + (np.array([255, 244, 236]) - o) * g * 0.5   # 밝게 + 살짝 뽀얗게
Image.fromarray(o.clip(0, 255).astype(np.uint8)).save(p, quality=93); print('skin_y: smooth r', E('SKIN_R', 4), 'bright', g)
