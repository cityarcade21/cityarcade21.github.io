# 슬립 원피스 그림: python3 tex_slip.py 출력.jpg '#c9a27a' [레이스색]
# 그림 자리: v 0.02~0.88 = 몸판(u 0=등 가운데, 0.5=앞 가운데), v 0.92~0.98 = 어깨끈
# 실크 결(세로로 흐르는 부드러운 주름 명암)과 윗선 레이스 띠를 직접 그린다.
import sys
import numpy as np
from PIL import Image, ImageFilter

OUT = sys.argv[1]
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
base = hx(sys.argv[2] if len(sys.argv) > 2 else '#c9a27a')
lace = hx(sys.argv[3]) if len(sys.argv) > 3 else base * 0.82
S = int(__import__('os').environ.get('TEXS', 1024)); rng = np.random.default_rng(7)
u = np.linspace(0, 1, S, endpoint=False)[None, :]; v = np.linspace(0, 1, S)[:, None]
# 주름: 위에서 아래로 갈수록 굵고 깊어지는 세로 물결(둘레 이음매에서 끊기지 않게 정수 주기)
f = np.zeros((S, S))
for k, a in ((5, .5), (9, .35), (14, .22), (23, .12)):
    ph = rng.uniform(0, 2 * np.pi); f += a * np.sin(2 * np.pi * k * u + ph + 1.2 * np.sin(3 * v + ph))
depth = 0.05 + 0.12 * np.clip((v - 0.1) / 0.8, 0, 1)
shade = 1 + depth * f / 1.2
# 실크 광택 줄(밝은 결)
shade += 0.025 * np.clip(np.sin(2 * np.pi * 7 * u + 2 * v), 0, 1) ** 6
img = base[None, None, :] * shade[:, :, None]
# 무늬(PAT, 2026-12-06 색·무늬 시안): dots 물방울 · floral 잔꽃 · stripe 세로줄 · leopard 표범 (PCOL 무늬색)
# 그림 1칸 = 천 위 길이: u 1 ≈ 둘레 9, v 1 ≈ 높이 7.6(slip.json에서 잼)
import os
PAT = os.environ.get('PAT', ''); pc = hx(os.environ.get('PCOL', '#ffffff'))
body = (v >= 0.02) & (v <= 0.88); UX, VY = 9.0, 7.6
if PAT == 'dots':
    sp = 0.34; nu = round(UX / sp)
    gu = (u * nu) % 1 - 0.5; row = np.floor(v * VY / sp); gv = (v * VY / sp) % 1 - 0.5
    gu = np.where(row % 2 == 1, ((u * nu + 0.5) % 1) - 0.5, gu)
    m = np.clip((0.07 - np.hypot(gu * sp, gv * sp)) / 0.012, 0, 1) * body
    img = img * (1 - m[:, :, None]) + pc * shade[:, :, None] * m[:, :, None]
elif PAT == 'floral':
    from PIL import ImageDraw
    lay = Image.new('L', (S, S), 0); dr = ImageDraw.Draw(lay); r2 = np.random.default_rng(21)
    for _ in range(int(UX * VY * 0.86 / 0.13)):
        cu, cv = r2.uniform(0, 1), r2.uniform(0.02, 0.88); rr = 0.085 * r2.uniform(0.8, 1.2); a0 = r2.uniform(0, 6.3)
        for k in range(5):
            a = a0 + k * 1.2566; pu = cu + np.cos(a) * rr * 0.55 / UX; pv = cv + np.sin(a) * rr * 0.55 / VY
            for du_ in (-1, 0, 1):
                x, y = (pu + du_) * S, pv * S; rx, ry = rr * 0.45 / UX * S, rr * 0.45 / VY * S
                dr.ellipse([x - rx, y - ry, x + rx, y + ry], fill=255)
    m = np.array(lay, float) / 255 * body
    img = img * (1 - m[:, :, None]) + pc * shade[:, :, None] * m[:, :, None]
elif PAT == 'stripe':
    SP = float(os.environ.get('SP', 0.3)); SW = float(os.environ.get('SW', 0.08))
    x = (u * round(UX / SP)) % 1 * SP + 0 * v
    m = np.clip((SW / 2 - np.abs(x - SP / 2)) / 0.008 + 0.5, 0, 1) * body
    img = img * (1 - m[:, :, None]) + pc * shade[:, :, None] * m[:, :, None]
elif PAT == 'leopard':
    from PIL import ImageDraw
    lay = Image.new('L', (S, S), 0); dr = ImageDraw.Draw(lay); r2 = np.random.default_rng(5)
    for _ in range(int(UX * VY * 0.86 / 0.09)):
        cu, cv = r2.uniform(0, 1), r2.uniform(0.02, 0.88); rr = 0.09 * r2.uniform(0.7, 1.3)
        for k in range(r2.integers(3, 6)):   # 끊긴 고리 조각
            a = r2.uniform(0, 6.3); pu = cu + np.cos(a) * rr / UX; pv = cv + np.sin(a) * rr / VY
            for du_ in (-1, 0, 1):
                x, y = (pu + du_) * S, pv * S; rx, ry = rr * 0.42 / UX * S, rr * 0.42 / VY * S
                dr.ellipse([x - rx, y - ry, x + rx, y + ry], fill=255)
    m = np.array(lay, float) / 255 * body
    img = img * (1 - m[:, :, None]) + pc * shade[:, :, None] * m[:, :, None]
# 윗선 레이스(가리비 모양 띠 + 구멍 무늬)
band = (v >= 0.02) & (v < 0.065)
sc = 0.027 + 0.003 * np.abs(np.sin(np.pi * 60 * u))
lm = (v >= 0.02) & (v < sc)
holes = (np.sin(2 * np.pi * 120 * u) * np.sin(2 * np.pi * 90 * v) > 0.55)
lb = 0.35 * lace + 0.65 * base   # 몸판과 너무 다르면 컵이 따로 붙은 것처럼 보여서 섞는다
lc = np.where(holes[:, :, None], lb * 0.85, lb)
img = np.where(lm[:, :, None], lc, img)
# 밑단 단
img = np.where(((v > 0.86) & (v < 0.88))[:, :, None], base * 0.9, img)
# 어깨끈
img = np.where((v >= 0.9)[:, :, None], lace, img)
im = Image.fromarray(np.clip(img[::-1], 0, 255).astype(np.uint8))   # 3D에서는 그림 아래쪽이 v=0이라 위아래를 뒤집어 저장.filter(ImageFilter.GaussianBlur(0.6 * S / 512))
im.save(OUT, quality=82)
print(OUT)
