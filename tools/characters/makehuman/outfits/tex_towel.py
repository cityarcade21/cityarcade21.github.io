# 수건 옷 그림(2026-12-06): python3 tex_towel.py 출력.jpg '#바탕' [크기]
# 자리(slip.py NAME=towel): 몸판 v 0.02~0.88(위→아래, u 0.5 = 앞 가운데). 3D에서는 그림 아래쪽이 v=0이라 위아래를 뒤집어 저장
# 타월 올(잔 고리 결) + 위·아래 가장자리 단 + 아래쪽 직조 띠 + 가슴 앞에 끼워 넣은 끝자락(세로 겹침 선과 그늘)
import os, sys
import numpy as np
from PIL import Image, ImageFilter
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
base = hx(sys.argv[2] if len(sys.argv) > 2 else '#d8dcd0'); S = int(sys.argv[3]) if len(sys.argv) > 3 else 1024
rng = np.random.default_rng(4)
u = np.linspace(0, 1, S, endpoint=False)[None, :]; v = np.linspace(0, 1, S)[:, None]
# 타월 올: 잘게 뭉친 점 결(고리)
n1 = np.array(Image.fromarray(rng.normal(128, 50, (S, S)).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.9)), float)
n2 = np.array(Image.fromarray(rng.normal(128, 50, (S // 8, S // 8)).clip(0, 255).astype(np.uint8)).resize((S, S), Image.BICUBIC), float)
shade = 1 + 0.07 * (n1 - 128) / 50 + 0.03 * (n2 - 128) / 50
# 감은 주름: 아래로 갈수록 살짝 진한 세로 결
f = np.zeros((S, S))
for k, a in ((5, .5), (9, .3)):
    ph = rng.uniform(0, 2 * np.pi); f += a * np.sin(2 * np.pi * k * u + ph + 0.8 * np.sin(3 * v + ph))
shade += 0.05 * f * np.clip((v - 0.1) / 0.7, 0, 1)
img = base[None, None, :] * shade[:, :, None]
# 위·아래 가장자리 단(접어 박은 단, 살짝 밝고 매끈)
for a0, a1 in ((0.02, 0.04), (0.855, 0.88)):
    m = (v >= a0) & (v < a1)
    img = np.where(m[:, :, None], base * (1.04 + 0.02 * (n1 - 128) / 50)[:, :, None], img)
# 아래쪽 직조 띠(가로 줄 두 개 사이 매끈한 띠)
band = (v > 0.79) & (v < 0.83)
img = np.where(band[:, :, None], base * 0.93 * (1 + 0.01 * (n1 - 128) / 50)[:, :, None], img)
for vl in (0.788, 0.832):
    img *= (1 - 0.12 * np.exp(-((v - vl) / 0.0018) ** 2))[:, :, None]
# 끼워 넣은 끝자락: 앞 가운데에서 K 왼쪽(u 0.56) 세로 겹침 선, 위로 갈수록 살짝 비스듬히, 한쪽에 그늘
TU = float(os.environ.get('TU', 0.56))
edge = TU + 0.02 * np.clip(0.3 - v, 0, 0.3) / 0.3
d = u - edge
tuck = (v > 0.02) & (v < 0.5) & (os.environ.get('NOTUCK', '0') != '1')   # 끝자락을 모양으로 만들면(slip.py FLAP) 그림 선은 끔
fadev = np.clip((0.5 - v) / 0.15, 0, 1)
img *= (1 - (0.22 * np.exp(-(d / 0.0025) ** 2) + 0.10 * np.exp(-(np.clip(d, 0, None) / 0.012) ** 2) * (d > 0)) * tuck * fadev)[:, :, None]
img *= (1 + 0.05 * np.exp(-(np.clip(-d, 0, None) / 0.01) ** 2) * (d < 0) * tuck * fadev)[:, :, None]   # 겹친 끝자락 가장자리 살짝 도톰
# 2026-12-06 모양으로 만든 끝자락(slip.py FLAP)의 뜬 가장자리 아래에 그늘: 흰 수건에서 겹친 자락이 보이게. FLSH=세기, FLD·FLV는 slip.py와 같은 값
FLSH = float(os.environ.get('FLSH', 0))
if FLSH > 0:
    FLD = float(os.environ.get('FLD', 0.05)); FLV = float(os.environ.get('FLV', 0.30))
    d2 = u - (TU + FLD * np.clip((v - 0.02) / (FLV - 0.02), 0, 1)); m2 = (v > 0.02) & (v < FLV + 0.01)
    img *= (1 - FLSH * (np.exp(-(np.clip(d2, 0, None) / 0.014) ** 2) * (d2 > 0) + 0.8 * np.exp(-(d2 / 0.002) ** 2)) * m2)[:, :, None]
    img *= (1 + 0.04 * np.exp(-(np.clip(-d2, 0, None) / 0.012) ** 2) * (d2 < 0) * m2)[:, :, None]
im = Image.fromarray(np.clip(img[::-1], 0, 255).astype(np.uint8))
im.filter(ImageFilter.GaussianBlur(0.4 * S / 512)).save(sys.argv[1], quality=82)
print(sys.argv[1], os.path.getsize(sys.argv[1]))
