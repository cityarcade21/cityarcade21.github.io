# 잭 옷 그림 더하기 (2026-12-10 잭의상2, 사용자 선택 40·23번). suit 모양(셔츠·바지·벨트)을 그대로 쓰고 그림만 다르다
# python3 tex_extra.py <출력폴더> 04|05
#   04: 줄무늬 잠옷(하늘·흰 세로줄, 남색 테두리), 벨트 자리는 같은 천 허리 고무단
#   05: 정원사(빨강·초록 체크 셔츠 + 올리브색 멜빵바지. 가슴판·멜빵은 셔츠 그림에 그림)
# UV는 tex_suit.py와 같다: 셔츠 몸판 v .02~.78(u .5 앞 가운데, 0/1 뒤), 소매 v .80~.98, 깃 v .985~; 바지 u 0 앞 가운데 v .02 허리~.98 밑단; 벨트 u .5 앞
import sys, os
import numpy as np
from PIL import Image
O, VN = sys.argv[1], sys.argv[2]
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
rng = np.random.default_rng(11)
def save(A, name): Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)[::-1]).save(os.path.join(O, name), quality=88)

N = 512; v, u = np.mgrid[0:N, 0:N] / N
body = (v > 0.015) & (v < 0.79); sl = (v >= 0.79) & (v < 0.982); col = v >= 0.982
n2 = 256; v2, u2 = np.mgrid[0:n2, 0:n2] / n2
vb_, ub_ = np.mgrid[0:32, 0:512] / np.array([32, 512])[:, None, None]

if VN == '04':
    navy = hx('#2a3a66'); lt = hx('#a9c6e6'); wh = hx('#f6f6f2')
    st = lambda uu, k: np.where((np.floor(uu * k) % 2) == 0, 1.0, 0.0)[..., None]
    A = lt * st(u, 64) + wh * (1 - st(u, 64))
    A[sl & (v > 0.95)] = navy; A[col] = navy                                   # 소매 끝·깃 테두리
    A[body & (np.abs(u - 0.5) < 0.018)] = navy                                  # 앞여밈 테두리
    A[body & (np.abs(u - 0.5) > 0.47) == False] = A[body & (np.abs(u - 0.5) > 0.47) == False]
    for vb in np.arange(0.12, 0.70, 0.11):
        d = np.hypot(u - 0.5, (v - vb) * 0.55) * N; A[body & (d < 2.6)] = wh
    A[body & (np.abs(u - 0.38) < 0.05) & (v > 0.52) & (v < 0.62)] *= 0.97      # 가슴 주머니
    A[body & (np.abs(u - 0.38) < 0.05) & (np.abs(v - 0.62) < 0.006)] = navy
    A += rng.normal(0, 1.2, (N, N, 1))
    P = lt * st(u2, 48) + wh * (1 - st(u2, 48)); P[v2 > 0.95] = navy; P += rng.normal(0, 1.2, (n2, n2, 1))
    L = (lt * st(ub_, 96) + wh * (1 - st(ub_, 96))) * 0.97                      # 고무단(주름)
    L *= (1 + 0.05 * np.sin(ub_ * 512 * 0.9))[..., None]
elif VN == '05':
    red = hx('#a8322c'); grn = hx('#2f5a3a'); crm = hx('#e8dcc0'); ol = hx('#6b6a3a')
    def plaid(uu, vv, k):                                                     # 타탄: 빨강 바탕에 초록 띠(가로·세로 겹치면 더 진함), 크림 가는 줄
        fa = ((uu * k) % 4 < 1.4).astype(float); fb = ((vv * k) % 4 < 1.4).astype(float)
        out = red * np.ones(uu.shape + (3,))
        out = out * (1 - 0.45 * fa[..., None]) + grn * 0.45 * fa[..., None]
        out = out * (1 - 0.45 * fb[..., None]) + grn * 0.45 * fb[..., None]
        out[(np.abs((uu * k) % 4 - 2.9) < 0.07) | (np.abs((vv * k) % 4 - 2.9) < 0.07)] = crm
        return out
    A = plaid(u, v, 48)
    A += rng.normal(0, 2, (N, N, 1))
    # 멜빵바지 가슴판(앞)과 멜빵(앞 두 줄, 뒤 X자)
    canvas = ol + rng.normal(0, 4, (N, N, 1))
    bib = body & (np.abs(u - 0.5) < 0.11) & (v < 0.46)
    strapF = body & (v >= 0.40) & (np.abs(np.abs(u - 0.5) - 0.085) < 0.022)
    x = np.abs(u - 0.5); back = x > 0.25
    t = np.clip((v - 0.05) / 0.73, 0, 1)
    strapB = body & back & (np.abs((0.5 - x) - (0.04 + 0.10 * t)) < 0.022) & (v < 0.79)
    backpanel = body & (x > 0.42) & (v < 0.10)
    m = bib | strapF | strapB | backpanel
    A[m] = canvas[m]
    A[bib & (np.abs(u - 0.5) > 0.103)] *= 0.8                                   # 가슴판 박음선
    # 가슴 주머니는 뺌(UV가 휘어 V자 얼룩으로 보였음)
    for s in (-1, 1):                                                          # 멜빵 고리(금속)
        d = np.hypot(u - (0.5 + s * 0.085), (v - 0.43) * 0.55) * N; A[body & (d < 4.5)] = hx('#c8c2a8')
    A[sl & (v > 0.93)] *= 0.92
    P = ol + rng.normal(0, 4, (n2, n2, 1)); iy, ix = np.mgrid[0:n2, 0:n2]; P += (((ix + iy) % 4) < 2)[..., None] * 4 - 2
    P[(np.abs(u2 - 0.5) < 0.004)] -= 10; P[v2 > 0.96] -= 10
    P[(u2 < 0.12) | (u2 > 0.88)] = P[(u2 < 0.12) | (u2 > 0.88)] * np.where(((v2 > 0.35) & (v2 < 0.37))[(u2 < 0.12) | (u2 > 0.88)], 0.85, 1.0)[..., None]  # 무릎 덧댐선
    L = ol + rng.normal(0, 3, (32, 512, 1))
save(A, 'shirt_%s.jpg' % VN); save(P, 'pants_%s.jpg' % VN); save(L, 'belt_%s.jpg' % VN); print('ok', VN)
