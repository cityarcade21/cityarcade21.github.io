# ⑨ 니트 + 와이드 팬츠 그림: python3 tex_knitwide.py 출력.jpg '#니트색' '#바지색'
# 자리(knitwide.py): 니트 몸판 v 0.02~0.30 · 소매 0.32~0.48 · 바지 0.52~0.98(u 0 = 다리 앞)
# 니트: 세로 골 + 코 무늬, 목둘레·밑단·소매끝 골지 단 / 바지: 울 크레이프 결 + 앞 가운데 주름선 + 허리 밴드
import sys
import numpy as np
from PIL import Image, ImageFilter
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
kc = hx(sys.argv[2] if len(sys.argv) > 2 else '#d8cfb8'); pc = hx(sys.argv[3] if len(sys.argv) > 3 else '#2c2a3a')
S = 1024; rng = np.random.default_rng(4)
u = np.linspace(0, 1, S, endpoint=False)[None, :]; v = np.linspace(0, 1, S)[:, None]
n = np.array(Image.fromarray(rng.normal(128, 40, (S, S)).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), float)
grain = 1 + 0.02 * (n - 128) / 40
# 니트
rib = np.abs(np.sin(np.pi * u * 72))
stitch = np.abs(np.sin(np.pi * (v * 600 + 0.5 * np.sign(np.sin(np.pi * u * 72)) * (u * 72 % 1))))
ks = 0.9 + 0.06 * rib ** 0.6 + 0.04 * stitch * rib
bandm = ((v > 0.02) & (v < 0.032)) | ((v > 0.272) & (v < 0.302)) | ((v > 0.462) & (v < 0.482))
rib2 = np.abs(np.sin(np.pi * u * 150))
ks = np.where(bandm, 0.86 + 0.1 * rib2 ** 0.5, ks)
knit = kc[None, None, :] * ks[:, :, None]
# 가로 줄무늬(2026-12-05 색 시안): STRIPE='#줄색' 이면 몸판·소매에 가로 줄(SW 줄 간격 v, 골지 단은 바탕색)
import os
if os.environ.get('STRIPE'):
    sc_ = hx(os.environ['STRIPE']); sp_ = float(os.environ.get('SW', '0.018'))
    stm = ((v % sp_) < sp_ * 0.42) & (v < 0.5) & ~bandm
    knit = np.where(stm[:, :, None], sc_[None, None, :] * ks[:, :, None], knit)
# 앞 지퍼(2026-12-05 사용자 "앞부분에 쟈크달기"): 몸판 앞 가운데(u 0.5), 목선(v 0.02)부터 밑단(v 0.30)까지. ZIP=0이면 없음
import os
if os.environ.get('ZIP', '1') != '0':
    zc = hx(os.environ.get('ZIPC', '#c9c6bd')); du = u - 0.5; adu = np.abs(du); body = (v > 0.02) & (v < 0.30)
    tape = body & (adu < 0.0095)
    knit = np.where(tape[:, :, None], knit * 0.82, knit)                                   # 지퍼 천(니트보다 조금 어둡게)
    P_ = 0.005; ph_ = (v / P_) % 1; side = np.where(ph_ < 0.5, -1, 1)                      # 이빨: 왼쪽·오른쪽 번갈아 맞물림
    tooth = body & (v > 0.03) & (adu < 0.0055) & (du * side > -0.0015) & (np.abs(ph_ % 0.5 - 0.25) < 0.17)
    tsh = 0.85 + 0.3 * (1 - np.abs(ph_ % 0.5 - 0.25) / 0.17)
    knit = np.where(tooth[:, :, None], zc[None, None, :] * tsh[:, :, None], knit)
    zw = float(os.environ.get('ZOPEN', '0'))  # 2026-12-05 사용자: 연 V 가장자리 이빨 뺌(늘어져 들쭉날쭉). 예전 모양은 ZOPEN=0.022   # 지퍼를 내려 연 V: 가장자리(맨 윗줄 v 0.02~0.03)를 따라 벌어진 이빨, |u-0.5| < zw
    if zw > 0:
        P2 = 0.0016; ph2 = ((u - 0.5) / P2) % 1
        ot = (v > 0.0205) & (v < 0.0275) & (adu > 0.004) & (adu < zw) & (np.abs(ph2 - 0.5) < 0.3)
        knit = np.where(((v > 0.02) & (v < 0.03) & (adu < zw) & ~ot)[:, :, None], knit * 0.82, knit)
        knit = np.where(ot[:, :, None], zc[None, None, :] * 0.95, knit)
    # 손잡이(목선 바로 아래): 몸통(slider) + 아래로 늘어진 고리(pull tab)
    sl = (v > 0.024) & (v < 0.037) & (adu < 0.0085)
    tab = (v > 0.037) & (v < 0.066) & (adu < 0.0045 + 0.0012 * (v - 0.037) / 0.029)
    hole = (v > 0.05) & (v < 0.058) & (adu < 0.0018)
    knit = np.where((sl | (tab & ~hole))[:, :, None], zc[None, None, :] * (1.05 - 5 * (v - 0.024))[:, :, None], knit)
    knit = np.where(hole[:, :, None], knit * 0.55, knit)
# 바지
f = np.zeros((S, S))
for k, a in ((5, .5), (9, .3)):
    ph = rng.uniform(0, 2 * np.pi); f += a * np.sin(2 * np.pi * k * u + ph + 0.5 * np.sin(3 * v + ph))
psh = (1 + 0.06 * f) * grain
d0 = np.minimum(u, 1 - u)                                          # 다리 앞 가운데(u 0) 주름선
psh = psh * (1 - 0.1 * np.exp(-(d0 / 0.004) ** 2)) + 0.05 * np.exp(-((d0 - 0.01) / 0.006) ** 2)
pb = (v >= 0.52) & (v < 0.545)                                     # 허리 밴드
psh = np.where(pb, 0.93, psh) * (1 - 0.18 * np.exp(-((v - 0.545) / 0.002) ** 2))
psh *= 1 - 0.1 * ((v > 0.968) & (v < 0.971))                       # 밑단
if os.environ.get('DENIM', '0') != '0':   # 2026-12-06 크롭티 스키니진: 청바지 결(다리 길이 방향 실 줄) + 앞쪽 바램, 주름선 없음
    sl_ = np.array(Image.fromarray(rng.normal(128, 50, (S // 16, S)).clip(0, 255).astype(np.uint8)).resize((S, S), Image.BICUBIC), float)
    fade = float(os.environ.get('FADE', '0.22')) * np.exp(-(d0 / 0.16) ** 2) * np.clip((v - 0.56) / 0.1, 0, 1) * (0.6 + 0.4 * np.exp(-((v - 0.66) / 0.08) ** 2))
    psh = grain * (1 + float(os.environ.get('SLUB', '0.035')) * (sl_ - 128) / 50) * (1 + fade)
    psh = np.where(pb, 0.9, psh) * (1 - 0.18 * np.exp(-((v - 0.545) / 0.002) ** 2))
    psh *= 1 - 0.15 * ((v > 0.966) & (v < 0.972))
    ds_ = np.abs(np.minimum(np.abs(u - 0.25), np.abs(u - 0.75)))   # 옆 솔기(실 색 줄)
    sc2 = hx(os.environ.get('STITCH', '#b8875a'))
    pants = pc[None, None, :] * psh[:, :, None]
    pants = np.where(((ds_ < 0.004) & (v > 0.55))[:, :, None], pants * 0.75 + sc2 * 0.25, pants)
else:
    pants = pc[None, None, :] * psh[:, :, None]
img = np.where((v < 0.5)[:, :, None], knit, pants)
Image.fromarray(np.clip(img[::-1], 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(S / 1500)).save(sys.argv[1], quality=82)
print(sys.argv[1])
