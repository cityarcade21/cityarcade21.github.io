# 후드티 그림: python3 tex_hoodie.py 출력.jpg '#바탕' [크기]
# 자리(hoodie.py): 몸판 v 0.02~0.70(밑단 시보리 0.672~) · 모자 0.72~0.84 · 소매 0.86~0.96(끝 시보리 0.945~) · 끈 0.97~0.99
# 기모 멜란지 결 + 시보리 세로 골 + 캥거루 주머니(박음질) + 끈 구멍
import sys
import numpy as np
from PIL import Image, ImageDraw
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
base = hx(sys.argv[2] if len(sys.argv) > 2 else '#bdbac0')
S = int(sys.argv[3]) if len(sys.argv) > 3 else 1024; rng = np.random.default_rng(6)
u = np.linspace(0, 1, S, endpoint=False)[None, :] * np.ones((S, 1)); v = np.linspace(0, 1, S)[:, None] * np.ones((1, S))
mel = rng.normal(0, 1, (S, S)); mel = sum(np.roll(np.roll(mel, a, 0), b, 1) for a in range(3) for b in range(3)) / 4           # 멜란지 잔점
sb = (np.linspace(0, 1, S) >= 0.85) & (np.linspace(0, 1, S) <= 0.965)           # 소매 자리는 팔 길이 방향으로 늘어나니 결을 가로로 길게 뭉갬
k = 25; cs_ = np.cumsum(np.pad(mel[sb], ((0, 0), (k, k)), mode='wrap'), 1); mel[sb] = (cs_[:, 2 * k:] - cs_[:, :-2 * k])[:, :S] / (2 * k) * 4
img = base[None, None, :] * (1 + 0.035 * mel)[:, :, None]
def rib(m, k=180):                                                      # 시보리: 세로 골 + 조금 어둡게
    global img; g = 0.93 + 0.07 * np.sign(np.sin(2 * np.pi * k * u)); img = np.where(m[:, :, None], img * g[:, :, None], img)
rib((v >= 0.672) & (v <= 0.70)); rib((v >= 0.945) & (v <= 0.96), 120)
img = np.where(((v > 0.835) & (v <= 0.84))[:, :, None], img * 0.82, img)   # 모자 끝 둘레 박음질 그늘
img = np.where(((v >= 0.97) & (v <= 0.99))[:, :, None], np.minimum(base * 1.08 + 20, 255), img)   # 끈(조금 밝게)
im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
dk = tuple(int(x) for x in base * 0.6); lt = tuple(int(x) for x in np.minimum(base * 1.1, 255))
# 캥거루 주머니: 앞 가운데, 위 0.505 · 아래 0.664, 옆은 비스듬한 손 넣는 입구
P = [(0.44, 0.49), (0.56, 0.49), (0.595, 0.56), (0.6, 0.662), (0.4, 0.662), (0.405, 0.56)]
P = [(x * S, y * S) for x, y in P]
sh = Image.new('L', im.size, 0); ImageDraw.Draw(sh).polygon(P, fill=255)
im = Image.composite(Image.fromarray(np.clip(np.asarray(im) * 0.95, 0, 255).astype(np.uint8)), im, sh); d = ImageDraw.Draw(im)
lw = max(2, S // 350)
d.line([P[1], P[2]], fill=dk, width=lw * 2); d.line([P[5], P[0]], fill=dk, width=lw * 2)      # 입구(진한 선)
for a, b in ((P[0], P[1]), (P[2], P[3]), (P[4], P[5])): d.line([a, b], fill=dk, width=lw)
for a, b in ((P[1], P[2]), (P[5], P[0])):                                                     # 입구 옆 박음질
    d.line([(a[0] + (8 if a[0] > S / 2 else -8) * S / 1024, a[1]), (b[0] + (8 if a[0] > S / 2 else -8) * S / 1024, b[1])], fill=lt, width=1)
for x in (0.455, 0.545):                                                                        # 끈 구멍
    r = S * 0.006; d.ellipse([x * S - r, 0.03 * S - r, x * S + r, 0.03 * S + r], fill=dk)
im.transpose(Image.FLIP_TOP_BOTTOM).save(sys.argv[1], quality=82); print(sys.argv[1])
