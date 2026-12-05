# ⑨ 크롭 니트 + 와이드 팬츠 그림: python3 tex_cropwide.py 출력.jpg '#니트색' '#바지색'
# 자리(cropwide.py): 니트 몸판 v 0.02~0.30 · 소매 0.32~0.48 · 바지 0.52~0.98(u 0 = 다리 앞)
# 니트: 세로 골 + 코 무늬, 목둘레·밑단·소매끝 골지 단 / 바지: 울 크레이프 결 + 앞 가운데 주름선 + 허리 밴드
import sys
import numpy as np
from PIL import Image, ImageFilter
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
kc = hx(sys.argv[2] if len(sys.argv) > 2 else '#d8cfb8'); pc = hx(sys.argv[3] if len(sys.argv) > 3 else '#2c2a3a')
S = 1024; rng = np.random.default_rng(4)
u = np.linspace(0, 1, S, endpoint=False)[None, :]; v = np.linspace(0, 1, S)[:, None]
n = np.array(Image.fromarray(rng.normal(128, 40, (S, S)).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), float)
grain = 1 + 0.02 * (n - 128) / 40
# 니트
rib = np.abs(np.sin(np.pi * u * 72))
stitch = np.abs(np.sin(np.pi * (v * 600 + 0.5 * np.sign(np.sin(np.pi * u * 72)) * (u * 72 % 1))))
ks = 0.9 + 0.06 * rib ** 0.6 + 0.04 * stitch * rib
bandm = ((v > 0.02) & (v < 0.032)) | ((v > 0.272) & (v < 0.302)) | ((v > 0.462) & (v < 0.482))
rib2 = np.abs(np.sin(np.pi * u * 150))
ks = np.where(bandm, 0.86 + 0.1 * rib2 ** 0.5, ks)
knit = kc[None, None, :] * ks[:, :, None]
# 바지
f = np.zeros((S, S))
for k, a in ((5, .5), (9, .3)):
    ph = rng.uniform(0, 2 * np.pi); f += a * np.sin(2 * np.pi * k * u + ph + 0.5 * np.sin(3 * v + ph))
psh = (1 + 0.06 * f) * grain
d0 = np.minimum(u, 1 - u)                                          # 다리 앞 가운데(u 0) 주름선
psh = psh * (1 - 0.1 * np.exp(-(d0 / 0.004) ** 2)) + 0.05 * np.exp(-((d0 - 0.01) / 0.006) ** 2)
pb = (v >= 0.52) & (v < 0.545)                                     # 허리 밴드
psh = np.where(pb, 0.93, psh) * (1 - 0.18 * np.exp(-((v - 0.545) / 0.002) ** 2))
psh *= 1 - 0.1 * ((v > 0.968) & (v < 0.971))                       # 밑단
pants = pc[None, None, :] * psh[:, :, None]
img = np.where((v < 0.5)[:, :, None], knit, pants)
Image.fromarray(np.clip(img[::-1], 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(S / 1500)).save(sys.argv[1], quality=82)
print(sys.argv[1])
