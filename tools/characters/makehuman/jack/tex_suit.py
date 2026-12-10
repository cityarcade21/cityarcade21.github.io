# 잭 옷 ① 그림 (2026-12-10): 흰 셔츠(앞여밈 단·단추), 검은 슬랙스(앞 주름선), 검은 가죽 벨트(은색 네모 버클)
# python3 tex_suit.py <출력폴더> [SHIRT=#f4f3ef PANTS=#1d1d20 BELT=#1b1817 BUCKLE=#c4c6cc]
# 3D에서는 그림 아래쪽이 v=0이라 위아래를 뒤집어 저장한다(행 = (1-v)*H)
import sys, os
import numpy as np
from PIL import Image

O = sys.argv[1]; OPT = dict(a.split('=', 1) for a in sys.argv[2:])
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
rng = np.random.default_rng(7)


def save(A, name, q=88):
    Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)[::-1]).save(os.path.join(O, name), quality=q)


# 셔츠 512: 몸판 v .02~.78(u .5 = 앞 가운데), 소매 v .80~.98, 깃 v .985~.995
N = 512; v, u = np.mgrid[0:N, 0:N] / N
A = np.ones((N, N, 3)) * hx(OPT.get('SHIRT', '#f4f3ef'))
A *= (1 + 0.012 * np.sin(u * N * 2.6) * np.sin(v * N * 2.6))[..., None]      # 고운 결
A += rng.normal(0, 1.2, (N, N, 1))
body = (v > 0.015) & (v < 0.79)
du = np.abs(u - 0.5)
A[body & (du < 0.016)] *= 0.985                                              # 앞여밈 단
A[body & (np.abs(du - 0.016) < 0.0018)] *= 0.9                                # 단 가장자리 박음선
for vb in np.arange(0.11, 0.70, 0.095):                                       # 단추(맨 위는 풀려서 그리지 않음)
    d = np.hypot((u - 0.5) * 1.0, (v - vb) * 0.55) * N
    A[body & (d < 3.2)] = hx('#e6e4de'); A[body & (d < 1.0)] *= 0.75
sl = v >= 0.79
A[sl & (v > 0.93)] *= 0.97                                                    # 커프스
A[sl & (np.abs(v - 0.93) < 0.003)] *= 0.88
save(A, 'shirt_01.jpg')

# 바지 256: 다리마다 u 0 = 앞 가운데(주름선), v .02 허리 ~ .98 밑단
N = 256; v, u = np.mgrid[0:N, 0:N] / N
P = np.ones((N, N, 3)) * hx(OPT.get('PANTS', '#1d1d20'))
P += rng.normal(0, 1.5, (N, N, 1))
cr = np.minimum(u, 1 - u)
P[cr < 0.006] += 14                                                           # 앞 주름선(빛 받는 선)
P[(np.abs(cr - 0.009) < 0.003)] -= 6
P[(np.abs(u - 0.5) < 0.004)] -= 5                                             # 뒤 솔기
P[v > 0.965] -= 6                                                             # 밑단 접힘
save(P, 'pants_01.jpg')

# 벨트 256x64: u .5 = 앞 가운데 버클, v 0 아래 ~ 1 위
W_, H_ = 512, 32; v, u = np.mgrid[0:H_, 0:W_] / np.array([H_, W_])[:, None, None]
L = np.ones((H_, W_, 3)) * hx(OPT.get('BELT', '#1b1817'))
L += rng.normal(0, 2, (H_, W_, 1))
L[(v < 0.12) | (v > 0.88)] += 10                                              # 가장자리 박음선
bx = np.abs(u - 0.5) * W_; by = np.abs(v - 0.5) * H_
ring = (bx < 13) & (by < 14) & ~((bx < 9) & (by < 10))
L[ring] = hx(OPT.get('BUCKLE', '#c4c6cc')); L[ring & (v > 0.5)] += 18
L[(np.abs(u - 0.5) * W_ < 9) & (by < 10)] = hx(OPT.get('BELT', '#1b1817')) + 4   # 버클 안 가죽
L[(np.abs(u - 0.5) * W_ < 1.2) & (by < 10)] = hx(OPT.get('BUCKLE', '#c4c6cc'))   # 버클 침
save(L, 'belt_01.jpg')
print('ok')
