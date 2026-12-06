# 잠옷 그림: python3 tex_pajama.py 출력.jpg '#바탕' '#테두리' [크기]
# 자리: 윗도리 v 0.02~0.40 · 소매 0.42~0.55 · 깃 0.56~0.60 · 바지 0.62~0.98 (pajama.py). 새틴 결 + 흰 테두리 선 + 앞단추 + 가슴 주머니
import sys
import numpy as np
from PIL import Image, ImageDraw
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
base = hx(sys.argv[2] if len(sys.argv) > 2 else '#f3c6d6'); pip = hx(sys.argv[3] if len(sys.argv) > 3 else '#fff6fa')
S = int(sys.argv[4]) if len(sys.argv) > 4 else 1024; rng = np.random.default_rng(9)
u = np.linspace(0, 1, S, endpoint=False)[None, :]; v = np.linspace(0, 1, S)[:, None]
f = np.zeros((S, S))
for k, a in ((6, .5), (11, .3), (19, .15)):
    ph = rng.uniform(0, 2 * np.pi); f += a * np.sin(2 * np.pi * k * u + ph + 1.4 * np.sin(5 * v + ph))
COTTON = __import__('os').environ.get('COTTON', '0') == '1'   # 2026-12-06 사용자: 번쩍이지 않는 면 — 새틴 물결 대신 잔결(실 짜임 + 잔 얼룩)
if COTTON:
    gr = rng.normal(0, 1, (S, S)); gr = (gr + np.roll(gr, 1, 0) + np.roll(gr, 1, 1)) / 3
    wv = 0.5 * np.sin(2 * np.pi * u * S / 3) * np.sin(2 * np.pi * v * S / 3)
    blot = sum(a * np.sin(2 * np.pi * k * u + rng.uniform(0, 6.3)) * np.sin(2 * np.pi * k * v + rng.uniform(0, 6.3)) for k, a in ((3, .5), (7, .3)))
    f = 0.5 * gr + 0.35 * wv + 0.4 * blot
    img = base[None, None, :] * (1 + 0.045 * f)[:, :, None]
else:
    img = base[None, None, :] * (1 + 0.07 * f)[:, :, None]
def band(m): global img; img = np.where(m[:, :, None], pip, img)
if int(__import__('os').environ.get('BN', 0)) > 0:   # 단추 푼 잠옷: V 끝 아래 위를 향한 천이 빛을 받아 하얗게 떠 보여 그 자리(가운데 줄 v<0.31)만 어둡게
    dk = np.exp(-(np.abs(u - 0.5) / 0.03) ** 2) * np.clip((0.31 - v) / 0.1, 0, 1) * (v > 0.02)
    img = img * (1 - float(__import__('os').environ.get('VDK', 0)) * dk)[:, :, None]
w = 0.006
NOEDGE = __import__('os').environ.get('NOEDGE', '0') == '1'   # 2026-12-06 사용자: 앞판 가장자리(목선·열린 앞) 흰 선도 빼기
NOEND = __import__('os').environ.get('NOEND', '0') == '1'   # 2026-12-06 사용자: 끝부분(윗도리 밑단·소매 끝·바지 밑단) 흰 띠 빼기
BN = int(__import__('os').environ.get('BN', 0))   # 2026-12-06 단추 푼 잠옷: 남은 단추 수(0이면 예전 5개 자리)
if not NOEDGE: band((v >= 0.02) & (v < 0.02 + w) & ((BN == 0) | (np.abs(u - 0.5) > 0.05)))   # 윗도리 V·목 둘레(단추 푼 잠옷은 V 끝 가운데 빼기: 늘어나 흰 조각이 됨)
if not NOEND: band((v > 0.40 - w) & (v <= 0.40))                        # 윗도리 밑단
BN0 = int(__import__('os').environ.get('BN', 0))
if BN0 >= 0: band((v >= (0.02 if BN0 == 0 else 0.31)) & (v <= 0.40) & (np.abs(np.abs(u - 0.5) - 0.016) < 0.0025))   # 단추 푼 잠옷은 V 끝에서 떼어 흰 덩어리가 안 생기게   # 앞여밈 양쪽 선
if not NOEND: band((v > 0.55 - w) & (v <= 0.55))                        # 소매 끝
EDGEU = __import__('os').environ.get('EDGEU')   # 2026-12-06 하드1: 윤곽선 방식(pajama_cut.py OPENSPEC) 열린 앞 가장자리 흰 선 — 'u왼,u오,v끝,폭'(가장자리 열의 u, 목에서 v끝까지)
if EDGEU and not NOEDGE:
    ul, ur, ve, wu = [float(t) for t in EDGEU.split(',')]
    wt = wu * np.clip((ve - v) / 0.06, 0, 1)   # 끝은 가늘어지며 사라지게(뚝 끊기면 계단처럼 보임)
    band((v >= 0.02) & (v < ve) & (((u >= ur) & (u < ur + wt)) | ((u <= ul) & (u > ul - wt))))
if not NOEDGE: band((v > 0.592) & (v <= 0.60))                           # 깃 가장자리
if not NOEND: band((v > 0.98 - w) & (v <= 0.98))                        # 바지 밑단
im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
P = tuple(int(x) for x in pip)
if BN == 0: d.rectangle([0.555 * S, 0.10 * S, 0.605 * S, 0.155 * S], outline=P, width=max(2, S // 300))   # 가슴 주머니(K 왼쪽). 단추 푼 잠옷(BN)은 V 끝 근처로 늘어나 흰 조각이 되어 뺌
for vb in (np.arange(0.06, 0.39, 0.07) if BN == 0 else np.linspace(0.375, 0.375 - 0.04 * (BN - 1), BN) if BN > 0 else []):   # BN=-1: 단추·앞여밈 선 없음(2026-12-06 사용자 선택)
    r = S * 0.004; d.ellipse([0.5 * S - r, vb * S - r, 0.5 * S + r, vb * S + r], fill=P)
ALPHA = __import__('os').environ.get('ALPHA')   # 2026-12-06 사용자: 살짝 비치는 얇은 천 — 불투명도(0~1), png(RGBA)로 저장, 옷 json에 alpha:true
if ALPHA:
    a = float(ALPHA) * (1 + 0.04 * np.clip(f, -1.5, 1.5))   # 천 결 따라 아주 조금 고르지 않게
    a = np.where(v >= 0.61, 1.0, a)   # 바지(v 0.62~)는 비치지 않게
    im = Image.fromarray(np.dstack([np.asarray(im), np.clip(a * 255, 0, 255).astype(np.uint8)]), 'RGBA')
im.transpose(Image.FLIP_TOP_BOTTOM).save(sys.argv[1], **({} if ALPHA else {'quality': 82})); print(sys.argv[1])
