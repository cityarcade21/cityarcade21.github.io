# 셔츠 그림: python3 tex_shirt.py 출력.jpg '#바탕색' [줄무늬색] [크기]
# 몸판 v 0.02~0.78(위→아래, u 0.5 = 앞 가운데), 소매 v 0.80~0.98, 깃 v 0.985~. 면 직물 결 + 앞여밈 단 + 단추
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
base = hx(sys.argv[2] if len(sys.argv) > 2 else '#f4f2ee'); stripe = hx(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3] != '-' else None
S = int(sys.argv[4]) if len(sys.argv) > 4 else 1024
rng = np.random.default_rng(5)
u = np.linspace(0, 1, S, endpoint=False)[None, :]; v = np.linspace(0, 1, S)[:, None]
weave = 0.97 + 0.03 * np.sin(np.pi * u * 700) * np.sin(np.pi * v * 700)
noise = np.array(Image.fromarray((rng.normal(128, 30, (S, S))).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)), float)
fold = 1 + 0.035 * (noise - 128) / 30
img = base[None, None, :] * (weave * fold)[:, :, None]
if stripe is not None:
    st = (np.abs(np.sin(np.pi * u * 64)) > 0.92)
    img = np.where(st[:, :, None], stripe * fold[:, :, None], img)
# 앞여밈 단(u 0.5 둘레): 가장자리 그림자 선
body = (v >= 0.02) & (v <= 0.78)
pk = body & (np.abs(u - 0.5) < 0.014)
edge = body & (np.abs(np.abs(u - 0.5) - 0.014) < 0.0015)
img = np.where(pk[:, :, None], img * 1.02, img); img = np.where(edge[:, :, None], img * 0.82, img)
im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
for vb in np.arange(0.07, 0.76, 0.085):      # 단추(맨 위 둘은 풀린 V 위쪽이라 그리지 않음)
    cx, cy, r = 0.5 * S, vb * S, S * 0.0045
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=tuple(int(x) for x in base * 0.86), outline=tuple(int(x) for x in base * 0.7))
im = im.transpose(Image.FLIP_TOP_BOTTOM)    # 3D에서는 그림 아래쪽이 v=0
im.save(sys.argv[1], quality=82); print(sys.argv[1])
