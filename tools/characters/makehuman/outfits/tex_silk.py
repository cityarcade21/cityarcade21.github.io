# 무늬 없는 실크 그림(가운 등): python3 tex_silk.py 출력.jpg '#색' [크기]
# u 방향으로 이음매 없이 이어지는 세로 주름 명암 + 은은한 광택 결. 3D에서는 그림 아래쪽이 v=0이라 위아래를 뒤집어 저장
import sys
import numpy as np
from PIL import Image, ImageFilter
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
base = hx(sys.argv[2] if len(sys.argv) > 2 else '#7e1f3d'); S = int(sys.argv[3]) if len(sys.argv) > 3 else 1024
rng = np.random.default_rng(11)
u = np.linspace(0, 1, S, endpoint=False)[None, :]; v = np.linspace(0, 1, S)[:, None]
f = np.zeros((S, S))
for k, a in ((6, .5), (11, .32), (17, .2), (29, .1)):
    ph = rng.uniform(0, 2 * np.pi); f += a * np.sin(2 * np.pi * k * u + ph + 1.5 * np.sin(4 * v + ph))
shade = 1 + (0.06 + 0.1 * v) * f / 1.2
img = base[None, None, :] * shade[:, :, None]
Image.fromarray(np.clip(img[::-1], 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(S / 800)).save(sys.argv[1], quality=82)
print(sys.argv[1])
