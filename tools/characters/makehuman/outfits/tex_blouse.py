# ⑧ 블라우스+스커트 그림: python3 tex_blouse.py 출력.jpg '#블라우스색' '#스커트색' [리본색]
# 그림 자리(blouse.py): 몸판 v 0.02~0.78(높이로 정함, u 0.5 = 앞 가운데), 블라우스 v < WV, 허리 밴드 WV~WV2, 스커트 아래,
# 소매 v 0.80~0.95, 리본 v 0.96~0.99
import os, sys
import numpy as np
from PIL import Image, ImageFilter

OUT = sys.argv[1]
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
bc = hx(sys.argv[2] if len(sys.argv) > 2 else '#eef0ea')
sc = hx(sys.argv[3] if len(sys.argv) > 3 else '#5b2a45')
rc = hx(sys.argv[4]) if len(sys.argv) > 4 else bc
WV = float(os.environ.get('WV', 0.3201)); WV2 = float(os.environ.get('WV2', 0.3435))
S = int(os.environ.get('TEXS', 1024)); rng = np.random.default_rng(8)
u = np.linspace(0, 1, S, endpoint=False)[None, :]; v = np.linspace(0, 1, S)[:, None]
img = np.zeros((S, S, 3))
n = np.array(Image.fromarray(rng.normal(128, 40, (S, S)).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), float)
grain = 1 + 0.02 * (n - 128) / 40

# 블라우스: 허리에 모여 위로 퍼지는 부드러운 세로 주름 명암(쉬폰), 앞 여밈 단 + 작은 단추
f = np.zeros((S, S))
for k, a in ((13, .5), (23, .3), (37, .2)):
    ph = rng.uniform(0, 2 * np.pi); f += a * np.sin(2 * np.pi * k * u + ph + 0.6 * np.sin(5 * v + ph))
gath = np.clip((v - (WV - 0.12)) / 0.12, 0, 1)                 # 허리 가까이 갈수록 주름 진하게
bsh = 1 + (0.035 + 0.06 * gath) * f
d = np.abs(u - 0.5)
bsh -= 0.07 * np.exp(-((d - 0.012) / 0.0015) ** 2)             # 여밈 단 가장자리 선
bl = bc[None, None, :] * (bsh * grain)[:, :, None]
for vb in np.arange(0.075, WV - 0.02, 0.042):                    # 단추
    m = np.clip((0.0035 - np.hypot((u - 0.5) * 1.0, (v - vb) * 1.3)) / 0.0012, 0, 1)
    bl = bl * (1 - m[:, :, None]) + (bc * 0.78)[None, None, :] * m[:, :, None]

# 스커트: 허리에서 아래로 펼쳐지는 결, 허리 밴드, 밑단 단
sk = np.clip((v - WV2) / (0.78 - WV2), 0, 1)
g = np.zeros((S, S))
for k, a in ((11, .5), (19, .3), (29, .15)):
    ph = rng.uniform(0, 2 * np.pi); g += a * np.sin(2 * np.pi * k * u + ph + 0.8 * np.sin(4 * v + ph))
ssh = 1 + 0.09 * sk ** 0.7 * g
skirt = sc[None, None, :] * (ssh * grain)[:, :, None]
band = (v >= WV) & (v < WV2)
skirt = np.where(band[:, :, None], sc * 0.92 * (1 + 0.03 * np.sin(np.pi * (v - WV) / (WV2 - WV)))[:, :, None], skirt)
skirt *= (1 - 0.2 * np.exp(-((v - WV2) / 0.0022) ** 2) - 0.15 * np.exp(-((v - WV) / 0.0022) ** 2))[:, :, None]
skirt *= (1 - 0.12 * ((v > 0.765) & (v < 0.768)))[:, :, None]

# 스커트 무늬(PAT): dots 물방울 · floral 잔꽃 · check 격자(글렌체크 느낌) · hstripe 가로줄 (PCOL 무늬색)
# 그림 1칸 크기(천 위 실제 길이): u 1 = 스커트 둘레 약 10, v 1 = 높이 약 12.8
PAT = os.environ.get('PAT', ''); pc = hx(os.environ.get('PCOL', '#ffffff'))
UX, VY = 10.0, 12.8
skm = ((v > WV2 + 0.002) & (v <= 0.78)) * np.ones_like(u)
if PAT == 'dots':
    sp = float(os.environ.get('SP', 0.4)); nu = round(UX / sp)
    gu = (u * nu) % 1 - 0.5; row = np.floor(v * VY / sp); gv = (v * VY / sp) % 1 - 0.5
    gu = np.where(row % 2 == 1, ((u * nu + 0.5) % 1) - 0.5, gu)
    d = np.hypot(gu * sp, gv * sp); m = np.clip((float(os.environ.get('DR', 0.06)) - d) / 0.012, 0, 1) * skm
    skirt = skirt * (1 - m[:, :, None]) + pc * m[:, :, None]
elif PAT == 'floral':
    from PIL import ImageDraw
    lay = Image.new('L', (S, S), 0); dr = ImageDraw.Draw(lay); r2 = np.random.default_rng(21)
    for _ in range(int(UX * VY * (0.78 - WV2) / 0.16)):
        cu, cv = r2.uniform(0, 1), r2.uniform(WV2, 0.78); rr = 0.1 * r2.uniform(0.8, 1.2); a0 = r2.uniform(0, 6.3)
        for k in range(5):
            a = a0 + k * 1.2566; pu = cu + np.cos(a) * rr * 0.55 / UX; pv = cv + np.sin(a) * rr * 0.55 / VY
            for du_ in (-1, 0, 1):
                x, y = (pu + du_) * S, pv * S; rx, ry = rr * 0.45 / UX * S, rr * 0.45 / VY * S
                dr.ellipse([x - rx, y - ry, x + rx, y + ry], fill=255)
    m = np.array(lay, float) / 255 * skm
    skirt = skirt * (1 - m[:, :, None]) + pc * m[:, :, None]
elif PAT == 'check':   # 굵은 줄 + 가는 줄이 가로세로로 겹치는 격자, 겹친 곳은 더 진하게
    SP = float(os.environ.get('SP', 0.6)); x = (u * round(UX / SP)) % 1 * SP + 0 * v; y = (v * VY) % SP + 0 * u
    band = lambda q, w, c0: np.clip((w / 2 - np.abs(q - c0)) / 0.01 + 0.5, 0, 1)
    mx = 0.55 * band(x, SP * 0.3, SP / 2) + 0.45 * band(x, 0.035, 0.06); my = 0.55 * band(y, SP * 0.3, SP / 2) + 0.45 * band(y, 0.035, 0.06)
    m = np.clip(mx + my - 0.35 * mx * my, 0, 1) * skm * float(os.environ.get('PA', 0.75))
    skirt = skirt * (1 - m[:, :, None]) + pc * (ssh * grain)[:, :, None] * m[:, :, None]
elif PAT == 'hstripe':
    SP = float(os.environ.get('SP', 0.35)); SW = float(os.environ.get('SW', 0.08)); x = (v * VY) % SP + 0 * u
    m = np.clip((SW / 2 - np.abs(x - SP / 2)) / 0.008 + 0.5, 0, 1) * skm
    skirt = skirt * (1 - m[:, :, None]) + pc * m[:, :, None]
img = np.where((v < WV)[:, :, None], bl, skirt)
# 소매: 세로 결(팔 길이 방향 주름) + 손목 단
slv = (v >= 0.795) & (v < 0.955)
h = np.zeros((S, S))
for k, a in ((7, .5), (12, .3)):
    ph = rng.uniform(0, 2 * np.pi); h += a * np.sin(2 * np.pi * k * u + ph)
cuff = v > 0.938
ssv = (1 + 0.06 * h * ~cuff) * grain * np.where(cuff, 0.96, 1)
img = np.where(slv[:, :, None], bc * ssv[:, :, None], img)
# 리본
rib = v >= 0.955
img = np.where(rib[:, :, None], rc * (1 + 0.04 * np.sin(np.pi * (u - 0.3) / 0.4))[:, :, None] * grain[:, :, None], img)
im = Image.fromarray(np.clip(img[::-1], 0, 255).astype(np.uint8))   # 3D에서는 그림 아래쪽이 v=0이라 위아래를 뒤집어 저장
im.filter(ImageFilter.GaussianBlur(0.5 * S / 512)).save(OUT, quality=82)
print(OUT, os.path.getsize(OUT))
