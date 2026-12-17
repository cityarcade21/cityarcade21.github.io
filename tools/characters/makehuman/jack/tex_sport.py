# 잭 운동복 그림 (2026-12-10 잭의상3, 사용자 선택 28 축구·32 테니스). 실제 구단·상표가 아닌 지어낸 무늬
# python3 tex_sport.py <출력폴더> 06|07
#   06 축구: 파란 유니폼(어깨~소매 흰 띠, 둥근 목 흰 테, 등번호 10) + 흰 반바지(옆 파란 줄) + 파란 긴 양말(윗단 흰 띠)
#      모양: NOCOL=1 NECK=6.05 YV=5.85 SL1=0.55 SHORTS=-1.3 PFLARE=0.12 SOCK=-3.5 V=06 python3 suit.py base.json soccer.json
#   07 테니스: 흰 폴로(단추 2개, 2026-12-10 사용자 승인·남색 줄 뺌) + 흰 반바지
#      모양: SL1=0.6 SHORTS=-1.1 PFLARE=0.08 V=07 python3 suit.py base.json tennis.json(게임 chars/jack/outfits/tennis.json, list.json tennis_01)
# UV(tex_suit.py와 같음): 셔츠 몸판 v .02~.78(u .5 앞 가운데, 0/1 뒤), 소매 v .80~.98, 깃 v .985~; 바지 u 0 앞 가운데 v .02 허리~.98 밑단; 벨트 u .5 앞
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
O, VN = sys.argv[1], sys.argv[2]
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
rng = np.random.default_rng(7)
def save(A, name): Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)[::-1]).save(os.path.join(O, name), quality=88)
N = 512; v, u = np.mgrid[0:N, 0:N] / N
body = (v > 0.015) & (v < 0.79); sl = (v >= 0.79) & (v < 0.982); col = v >= 0.982
n2 = 256; v2, u2 = np.mgrid[0:n2, 0:n2] / n2
vb, ub = np.mgrid[0:32, 0:512] / np.array([32, 512])[:, None, None]
def number(A, txt, vc, h, color):   # 등 가운데(u 0/1 이음매)에 숫자: 반 바퀴 돌린 그림에 쓰고 되돌림
    im = Image.new('L', (N, N), 0); d = ImageDraw.Draw(im)
    try: f = ImageFont.truetype('DejaVuSans-Bold.ttf', int(h * N))
    except OSError: f = ImageFont.load_default()
    w = d.textlength(txt, font=f); d.text((N / 2 - w / 2, vc * N - h * N * 0.6), txt, font=f, fill=255)
    m = np.roll(np.array(im)[:, ::-1], N // 2, axis=1) / 255.0   # 등에서 보면 u가 거꾸로 가고, v는 위(목)가 작음
    return A * (1 - m[..., None]) + color * m[..., None]
mesh = lambda s: 1 + s * (((np.arange(N)[:, None] + np.arange(N)[None]) % 3 == 0) - 0.33)[..., None]   # 운동복 그물 짜임

if VN == '06':
    blu = hx('#1f4fa8'); wh = hx('#f4f5f7')
    A = blu * np.ones((N, N, 1)) * mesh(0.05)
    A[body & (np.abs(np.abs(u - 0.5) - 0.25) < 0.035) & (v < 0.2)] = wh          # 어깨 위 흰 띠(몸판 옆선 위쪽)
    A[sl & (v < 0.86)] = wh; A[sl & (v > 0.95)] = wh                             # 소매 머리·끝 흰 띠
    A[body & (v < 0.05)] = wh                                                      # 둥근 목 테(몸판 v는 목 .02 → 끝단 .78)
    A = number(A, '10', 0.50, 0.20, wh)
    A += rng.normal(0, 1.5, (N, N, 1))
    P = wh * np.ones((n2, n2, 1)) * 0.98
    P[np.abs(np.abs(u2 - 0.5) - 0.25) < 0.012] = blu                               # 옆선 파란 줄
    P[v2 > 0.93] = blu * 1.0
    P += rng.normal(0, 1.2, (n2, n2, 1))
    L = wh * np.ones((32, 512, 1)) * 0.95 * (1 + 0.04 * np.sin(ub * 512 * 0.9))[..., None]   # 고무 허리단
    K = blu * np.ones((n2, n2, 1)); K[(v2 < 0.12)] = wh; K[(v2 > 0.13) & (v2 < 0.16)] = wh
    K *= (1 + 0.05 * np.sin(u2 * n2 * 1.6))[..., None]                            # 골지
    K += rng.normal(0, 1.5, (n2, n2, 1)); save(K, 'socks_06.jpg')
elif VN == '07':
    wh = hx('#f7f7f4'); nv = hx('#2a3a66')
    A = wh * np.ones((N, N, 1)) * mesh(0.03)
    A[sl & (v > 0.955)] = wh * 0.95                                              # 소매 끝 골지(남색 줄은 사용자 요청으로 뺌)
    A[body & (np.abs(u - 0.5) < 0.012) & (v < 0.17)] = wh * 0.9                    # 앞 단추 여밈(목 쪽, v는 목이 작음)
    for vv in (0.07, 0.13):
        d = np.hypot(u - 0.5, (v - vv) * 0.55) * N; A[body & (d < 2.3)] = hx('#d8d8d0')
    A += rng.normal(0, 1.0, (N, N, 1))
    P = wh * np.ones((n2, n2, 1)) * 0.97; P[np.abs(u2 - 0.5) < 0.004] *= 0.92     # 뒤 가운데 박음선
    P[(u2 < 0.006) | (u2 > 0.994)] *= 0.92; P[v2 > 0.95] *= 0.95
    P += rng.normal(0, 1.0, (n2, n2, 1))
    L = wh * np.ones((32, 512, 1)) * 0.94 * (1 + 0.04 * np.sin(ub * 512 * 0.9))[..., None]
save(A, 'shirt_%s.jpg' % VN); save(P, 'pants_%s.jpg' % VN); save(L, 'belt_%s.jpg' % VN); print('ok', VN)
