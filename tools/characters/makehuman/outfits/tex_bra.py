# 브래지어 그림(2026-12-06): python3 tex_bra.py 출력.jpg '#바탕' [크기] — slip.py NAME=bra 자리(몸판 v 0.02~0.88, 끈 0.92~0.98)
import sys
import numpy as np
from PIL import Image, ImageFilter
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
base = hx(sys.argv[2] if len(sys.argv) > 2 else '#e4e8e0'); S = int(sys.argv[3]) if len(sys.argv) > 3 else 256
rng = np.random.default_rng(2); u = np.linspace(0, 1, S, endpoint=False)[None, :]; v = np.linspace(0, 1, S)[:, None]
n = np.array(Image.fromarray(rng.normal(128, 40, (S, S)).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)), float)
sh = 1 + 0.03 * (n - 128) / 40
for a0, a1 in ((0.02, 0.07), (0.80, 0.88)): sh = sh * np.where((v >= a0) & (v < a1), 0.95, 1.0)   # 위·아래 가장자리 단
sh = sh * (1 - 0.10 * np.exp(-((np.abs(u - 0.5)) / 0.012) ** 2) * (v < 0.88))                        # 앞 가운데 이음
img = base[None, None, :] * (sh * np.ones((S, S)))[:, :, None]
Image.fromarray(np.clip(img[::-1], 0, 255).astype(np.uint8)).save(sys.argv[1], quality=85); print(sys.argv[1])
