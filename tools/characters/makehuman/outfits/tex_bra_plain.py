# 레이스 없는 브래지어 그림(2026-12-06, 끈 없는 모양): python3 tex_bra_plain.py 출력.jpg 종류 '#바탕' ['#둘째색'] [크기]
# 종류: cotton(면 밴도) · satin(새틴, 가운데 솔기) · rib(골지 니트) · sport(스포츠, 밑단 굵은 밴드) · bustier(세로 심 뷔스티에)
# 자리: slip.py NAME=bra 몸판 v 0.02~0.88(위→아래), u 0.5가 앞 가운데. 투명 없음(jpg)
import sys
import numpy as np
from PIL import Image, ImageFilter
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
out, kind = sys.argv[1], sys.argv[2]; base = hx(sys.argv[3])
c2 = hx(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[4].startswith('#') else base * 0.8
S = int(sys.argv[-1]) if sys.argv[-1].isdigit() else 512
rng = np.random.default_rng(4); u = np.linspace(0, 1, S, endpoint=False)[None, :]; v = np.linspace(0, 1, S)[:, None]
t = np.clip((v - 0.02) / 0.86, 0, 1)                      # 0=윗선, 1=밑단
nz = lambda sd, bl: (np.array(Image.fromarray(rng.normal(128, sd, (S, S)).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(bl)), float) - 128) / 128
g = lambda x, c, w: np.exp(-((x - c) / w) ** 2)           # 가는 선
sh = np.ones((S, S)); mix = np.zeros((S, S))              # 밝기, 둘째색 섞는 양
if kind == 'cotton':    # 고운 면 결 + 위·아래 접어 박은 단
    sh += 0.05 * nz(40, 0.7) + 0.02 * np.sin(2 * np.pi * 150 * v) * np.sin(2 * np.pi * 150 * u)
    sh -= 0.10 * (g(t, 0.07, 0.012) + g(t, 0.93, 0.012))
elif kind == 'satin':   # 매끈한 새틴: 세로로 흐르는 윤기 + 가운데·컵 아래 솔기 + 가는 테두리
    f = sum(a * np.sin(2 * np.pi * k * u + p + 1.2 * np.sin(4 * v + p)) for k, a, p in ((5, .5, 1.0), (9, .3, 2.2), (17, .15, 4.0)))
    sh += 0.10 * f + 0.02 * nz(30, 1.5)
    sh -= 0.16 * g(u, 0.5, 0.004) + 0.10 * (g(t, 0.05, 0.010) + g(t, 0.95, 0.010))
elif kind == 'rib':     # 골지: 세로 골 + 멜란지 얼룩
    sh += 0.08 * np.sin(2 * np.pi * 72 * u) + 0.07 * nz(50, 0.6) + 0.04 * nz(40, 3)
    sh -= 0.08 * (g(t, 0.06, 0.01) + g(t, 0.94, 0.01))
elif kind == 'sport':   # 스포츠: 매끈한 몸판 + 밑단 굵은 밴드(둘째색) + 밴드 안 가는 줄 둘
    sh += 0.03 * nz(40, 0.8) - 0.10 * g(t, 0.06, 0.012)
    band = (t > 0.70).astype(float); mix = band
    sh -= band * 0.16 * (g(t, 0.78, 0.012) + g(t, 0.92, 0.012)) + 0.25 * g(t, 0.70, 0.008)
elif kind == 'bustier': # 뷔스티에: 새틴 + 세로 심 솔기 여러 줄 + 윗단 테두리
    f = sum(a * np.sin(2 * np.pi * k * u + p) for k, a, p in ((6, .5, 0.5), (13, .3, 2.0)))
    sh += 0.07 * f + 0.02 * nz(30, 1.5)
    for uc in (0.5, 0.435, 0.565, 0.37, 0.63, 0.29, 0.71, 0.18, 0.82, 0.0, 1.0):
        sh -= 0.20 * g(u, uc, 0.0035); sh += 0.07 * g(u, uc + 0.008, 0.004)
    sh -= 0.12 * (g(t, 0.035, 0.008) + g(t, 0.97, 0.008))
col = base[None, None, :] * (1 - mix)[:, :, None] + c2[None, None, :] * mix[:, :, None]
img = np.clip(col * sh[:, :, None], 0, 255).astype(np.uint8)[::-1]
Image.fromarray(img, 'RGB').save(out, quality=88); print(out)
