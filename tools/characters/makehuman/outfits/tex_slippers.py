# 호텔 슬리퍼 그림: python3 tex_slippers.py 출력.jpg   (흰 타월 천, 띠 가장자리 금색 선, 밑바닥 회색 고무)
import sys
import numpy as np
from PIL import Image, ImageFilter
S = 512; rng = np.random.default_rng(3)
n = rng.normal(0, 1, (S, S)); im = Image.fromarray(((n * 40) + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
t = (np.array(im, float) - 128) / 128
img = np.stack([243 + 14 * t, 239 + 14 * t, 233 + 14 * t], -1)
u = np.linspace(0, 1, S)[None, :]; v = np.linspace(0, 1, S)[:, None]
gold = np.array([206, 165, 92.0])
edge = (v < 0.5) & ((np.abs(v - 0.05) < 0.012) | (np.abs(v - 0.45) < 0.012))
img = np.where(edge[:, :, None] & np.ones((1, S, 1), bool), gold, img)
rub = (u > 0.72) & (v > 0.5)
img = np.where(rub[:, :, None], np.array([222, 216, 208.0]) + 8 * t[:, :, None], img)
Image.fromarray(img[::-1].clip(0, 255).astype(np.uint8)).save(sys.argv[1], quality=80); print(sys.argv[1])
