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
# 무늬(PAT): dots 물방울 · sequin 스팽글 반짝임 · floral 잔꽃 · velvet 벨벳 명암 (PCOL 무늬색)
PAT = os.environ.get('PAT', ''); pc = hx(os.environ.get('PCOL', '#ffffff'))
body = (v >= 0.02) & (v <= 0.88)
# 그림 1칸 크기(천 위 실제 길이): u 1 = 둘레 약 7.5, v 1 = 높이 약 6.0 → 무늬가 찌그러지지 않게 따로 잰다
UX, VY = 7.5, 6.0
if PAT == 'dots':
    sp = float(os.environ.get('DSP', 0.32)); nu = round(UX / sp)   # 물방울 간격 DSP·반지름 DR(2026-12-07 덜 촘촘한 시안)
    gu = (u * nu) % 1 - 0.5; row = np.floor(v * VY / sp); gv = (v * VY / sp) % 1 - 0.5
    gu = np.where(row % 2 == 1, ((u * nu + 0.5) % 1) - 0.5, gu)
    d = np.hypot(gu * sp, gv * sp)
    m = np.clip((float(os.environ.get('DR', 0.07)) - d) / 0.012, 0, 1) * body
    img = img * (1 - m[:, :, None]) + pc * m[:, :, None]
elif PAT == 'sequin':
    cell = 0.045; nu = round(UX / cell)
    iu = np.floor(u * nu).astype(int) + 0 * v.astype(int); iv = np.floor(v * VY / cell).astype(int) + 0 * u.astype(int)
    h = (np.sin(iu * 12.9898 + iv * 78.233) * 43758.5453) % 1
    du = (u * nu) % 1 - 0.5; dv = (v * VY / cell) % 1 - 0.5; disc = (np.hypot(du, dv) < 0.48)
    sh = (0.75 + 0.5 * h + 0.9 * (h > 0.93)) * np.where(disc, 1, 0.7)
    img = np.where(body[:, :, None], img * sh[:, :, None], img)
elif PAT == 'floral':
    from PIL import ImageDraw
    lay = Image.new('L', (S, S), 0); dr = ImageDraw.Draw(lay); r2 = np.random.default_rng(21)
    n = int(UX * VY * 0.86 / 0.13)
    for _ in range(n):
        cu, cv = r2.uniform(0, 1), r2.uniform(0.02, 0.88); rr = 0.085 * r2.uniform(0.8, 1.2)
        a0 = r2.uniform(0, 6.3)
        for k in range(5):
            a = a0 + k * 1.2566; pu = cu + np.cos(a) * rr * 0.55 / UX; pv = cv + np.sin(a) * rr * 0.55 / VY
            for du_ in (-1, 0, 1):
                x, y = (pu + du_) * S, pv * S; rx, ry = rr * 0.45 / UX * S, rr * 0.45 / VY * S
                dr.ellipse([x - rx, y - ry, x + rx, y + ry], fill=255)
    m = np.array(lay, float) / 255 * body
    img = img * (1 - m[:, :, None]) + pc * m[:, :, None]
elif PAT in ('stripe', 'hstripe'):   # 세로(stripe)·가로(hstripe) 줄무늬, 줄 폭 SW, 간격 SP(천 위 길이)
    SP = float(os.environ.get('SP', 0.3)); SW = float(os.environ.get('SW', 0.1))
    if PAT == 'stripe': x = (u * round(UX / SP)) % 1 * SP + 0 * v
    else: x = (v * VY) % SP + 0 * u
    m = (np.clip((SW / 2 - np.abs(x - SP / 2)) / 0.008 + 0.5, 0, 1)) * body
    if PAT == 'hstripe': m = m * (np.floor(v * VY / SP) >= int(os.environ.get('SKIP', 0)))   # 윗선 바로 아래 줄을 뺄 때 SKIP=1
    img = img * (1 - m[:, :, None]) + pc * m[:, :, None] * (shade[:, :, None] * 0.9 + 0.1)
elif PAT == 'velvet':
    img = img * (0.85 + 0.3 * np.clip(f * sk + 0.3, 0, 1) ** 1.5)[:, :, None]
# 어깨끈
img = np.where((v >= 0.9)[:, :, None], strap * (1 + 0.04 * np.sin(np.pi * (v - 0.92) / 0.06)), img)
im = Image.fromarray(np.clip(img[::-1], 0, 255).astype(np.uint8))   # 3D에서는 그림 아래쪽이 v=0이라 위아래를 뒤집어 저장
im.filter(ImageFilter.GaussianBlur(0.5 * S / 512)).save(OUT, quality=82)
print(OUT, os.path.getsize(OUT))
