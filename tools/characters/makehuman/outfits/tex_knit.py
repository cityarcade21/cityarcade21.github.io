# 니트 그림: python3 tex_knit.py 출력.jpg '#색' [크기]
# 몸판 v 0.02~0.78(위→아래), 소매 v 0.80~0.98. 세로 골(겉뜨기 줄) + 코 무늬, 목둘레·밑단·소매끝은 촘촘한 골지 단
import sys
import numpy as np
from PIL import Image, ImageFilter
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
base = hx(sys.argv[2] if len(sys.argv) > 2 else '#e7dbe9'); S = int(sys.argv[3]) if len(sys.argv) > 3 else 1024
u = np.linspace(0, 1, S, endpoint=False)[None, :]; v = np.linspace(0, 1, S)[:, None]
rib = np.abs(np.sin(np.pi * u * 72))
stitch = np.abs(np.sin(np.pi * (v * 260 + 0.5 * np.sign(np.sin(np.pi * u * 72)) * (u * 72 % 1))))
shade = 0.9 + 0.06 * rib ** 0.6 + 0.04 * stitch * rib
bandm = ((v > 0.02) & (v < 0.07)) | ((v > 0.735) & (v < 0.785)) | ((v > 0.955) & (v < 0.985))
rib2 = np.abs(np.sin(np.pi * u * 150))
shade = np.where(bandm, 0.86 + 0.1 * rib2 ** 0.5, shade)
img = base[None, None, :] * shade[:, :, None]
Image.fromarray(np.clip(img[::-1], 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(S / 1500)).save(sys.argv[1], quality=82)
print(sys.argv[1])
