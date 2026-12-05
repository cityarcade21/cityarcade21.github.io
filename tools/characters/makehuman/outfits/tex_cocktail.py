# ⑦ 칵테일 드레스 그림: python3 tex_cocktail.py 출력.jpg '#바탕색' [끈색]
# 그림 자리(cocktail.py): 몸판 v 0.02~0.88(높이로 정함, u 0.5 = 앞 가운데), 허리 이음선 v WV, 어깨끈 v 0.92~0.98
# 새틴 크레이프 결 + 윗판 세로 다트(프린세스 선) + 허리 이음선 + 치마 세로 결 명암 + 밑단 단
import os, sys
import numpy as np
from PIL import Image, ImageFilter

OUT = sys.argv[1]
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
base = hx(sys.argv[2] if len(sys.argv) > 2 else '#1f6b5a')
strap = hx(sys.argv[3]) if len(sys.argv) > 3 else base * 0.9
WV = float(os.environ.get('WV', 0.216))
S = int(os.environ.get('TEXS', 1024)); rng = np.random.default_rng(11)
u = np.linspace(0, 1, S, endpoint=False)[None, :]; v = np.linspace(0, 1, S)[:, None]
sk = np.clip((v - WV) / (0.88 - WV), 0, 1)                  # 치마 0(허리)~1(밑단)
# 치마: 허리에서 아래로 펼쳐지는 결(정수 주기라 둘레 이음매에서 안 끊김), 밑으로 갈수록 굵게
f = np.zeros((S, S))
for k, a in ((9, .5), (17, .3), (27, .15)):
    ph = rng.uniform(0, 2 * np.pi); f += a * np.sin(2 * np.pi * k * u + ph + 0.8 * np.sin(4 * v + ph))
shade = 1 + 0.10 * sk ** 0.8 * f * (v > WV)
# 윗판: 앞·뒤 프린세스 선(가는 어두운 선)과 살짝 도톰한 명암
for uc in (0.5 - 0.085, 0.5 + 0.085, 0.085, 1 - 0.085):
    d = np.abs(((u - uc + 0.5) % 1) - 0.5)
    shade -= 0.10 * np.exp(-(d / 0.0035) ** 2) * (v < WV) * (v > 0.03)
    shade += 0.03 * np.exp(-(d / 0.02) ** 2) * (v < WV)
# 크레이프 잔결(가로로 뭉갬)
n = np.array(Image.fromarray(rng.normal(128, 40, (S, S)).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), float)
shade *= 1 + 0.025 * (n - 128) / 40
# 새틴 광택(치마 결 꼭대기 쪽 밝게)
shade += 0.04 * np.clip(f, 0, None) ** 2 * sk * (v > WV)
img = base[None, None, :] * shade[:, :, None]
# 허리 이음선: 가는 이음선 두 줄 + 그 사이 살짝 어두운 띠
wd = np.abs(v - WV)
img *= (1 - 0.18 * np.exp(-(wd / 0.0025) ** 2) - 0.06 * (wd < 0.008))[:, :, None]
# 밑단 단(접어 박은 단)
img *= (1 - 0.12 * ((v > 0.866) & (v < 0.869)) - 0.04 * ((v > 0.869) & (v <= 0.88)))[:, :, None]
# 어깨끈
img = np.where((v >= 0.9)[:, :, None], strap * (1 + 0.04 * np.sin(np.pi * (v - 0.92) / 0.06)), img)
im = Image.fromarray(np.clip(img[::-1], 0, 255).astype(np.uint8))   # 3D에서는 그림 아래쪽이 v=0이라 위아래를 뒤집어 저장
im.filter(ImageFilter.GaussianBlur(0.5 * S / 512)).save(OUT, quality=82)
print(OUT, os.path.getsize(OUT))
