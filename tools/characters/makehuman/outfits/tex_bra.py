# 브래지어 그림(2026-12-06): python3 tex_bra.py 출력.png '#바탕' [크기] — slip.py NAME=bra 자리(몸판 v 0.02~0.88, 끈 0.92~0.98)
# 레이스(사용자 요청): 꽃무늬·그물 결을 옅은 회색 선으로, 위·아래 가장자리는 물결(스캘럽) 모양으로 오려 내고(투명) 작은 구멍을 냄. png(투명)로 저장
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
base = hx(sys.argv[2] if len(sys.argv) > 2 else '#e4e8e0'); S = int(sys.argv[3]) if len(sys.argv) > 3 else 512
rng = np.random.default_rng(2); u = np.linspace(0, 1, S, endpoint=False)[None, :]; v = np.linspace(0, 1, S)[:, None]
# 무늬 판(1=선): 그물 결 + 꽃
L = Image.new('L', (S, S), 0); d = ImageDraw.Draw(L)
st = S // 40
for k in range(-S, 2 * S, st): d.line([(k, 0), (k + S, S)], fill=70, width=1); d.line([(k, 0), (k - S, S)], fill=70, width=1)
NF = 22; fw = S / NF
for row, vy in enumerate((0.19, 0.30, 0.41, 0.52, 0.63, 0.74)):
    for i in range(NF):
        cx = (i + 0.5 * (row % 2)) * fw; cy = vy * S; r = fw * 0.2
        for a in np.arange(0, 2 * np.pi, 2 * np.pi / 6):
            px, py = cx + np.cos(a) * r * 1.1, cy + np.sin(a) * r * 1.1
            d.ellipse([px - r * 0.75, py - r * 0.75, px + r * 0.75, py + r * 0.75], outline=255, width=max(2, S // 256))
        d.ellipse([cx - r * 0.45, cy - r * 0.45, cx + r * 0.45, cy + r * 0.45], fill=200)
        d.arc([cx - fw * 0.5, cy + r, cx + fw * 0.5, cy + fw * 0.9], 200, 340, fill=180, width=2)   # 덩굴
lace = np.array(L.filter(ImageFilter.GaussianBlur(0.6)), float) / 255
n = np.array(Image.fromarray(rng.normal(128, 40, (S, S)).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)), float)
sh = (1 + 0.03 * (n - 128) / 40) * (1 - 0.30 * lace * (v < 0.9))
img = base[None, None, :] * (sh * np.ones((S, S)))[:, :, None]
# 가장자리 물결 + 구멍
NS = 36; sc = np.abs(np.sin(np.pi * NS * u)) ** 0.7
top = 0.02 + 0.045 * (1 - sc); bot = 0.88 - 0.035 * (1 - sc)
alpha = ((v >= top) & (v <= bot)).astype(float)
hole = np.zeros((S, S))
for vc, off in ((0.075, 0.5), (0.10, 0.0), (0.835, 0.5)):
    hole = np.maximum(hole, ((((u * NS + off) % 1 - 0.5) * (1 / NS) * 3.2) ** 2 + (v - vc) ** 2 < 0.0055 ** 2).astype(float))
alpha *= 1 - hole * ((v < 0.125) | (v > 0.82))
edge = np.exp(-((v - top) / 0.006) ** 2) + np.exp(-((v - bot) / 0.006) ** 2)        # 물결 가장자리 실 선
img *= (1 - 0.12 * np.clip(edge, 0, 1))[:, :, None]
alpha = np.where(v > 0.9, 1.0, alpha)                                                # 끈은 그대로
out = np.dstack([np.clip(img, 0, 255), alpha * 255 * np.ones((S, S))]).astype(np.uint8)[::-1]
Image.fromarray(out, 'RGBA').save(sys.argv[1]); print(sys.argv[1])
