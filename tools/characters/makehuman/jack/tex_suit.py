# 잭 옷 그림 (2026-12-10). 모양 파일(suit.json)은 하나, 그림만 벌마다 다르다
# python3 tex_suit.py <출력폴더> <번호>
#   01: 흰 셔츠 + 검은 슬랙스(앞 주름선) + 검은 가죽 벨트(은색 버클)  — 지금 게임 옷
#   02: 하늘색 옥스퍼드 버튼다운 셔츠(깃 끝 단추) + 베이지 면바지 + 갈색 가죽 벨트 (2026-12-10 사용자 선택, 시안 docs/mockups/jack_longshirt.png 2번)
# 3D에서는 그림 아래쪽이 v=0이라 위아래를 뒤집어 저장한다(행 = (1-v)*H)
import sys, os
import numpy as np
from PIL import Image

O, VN = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else '01')
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
SET = {'01': dict(shirt='#f4f3ef', pants='#1d1d20', belt='#1b1817', buckle='#c4c6cc', oxford=0, bd=0, crease=1, button='#e6e4de'),
       '02': dict(shirt='#a6cdea', pants='#cdb98f', belt='#5e3f26', buckle='#c4c6cc', oxford=1, bd=1, crease=0, button='#f2f2ee'),
       '03': dict(shirt='#1e1e22', pants='#1d1d20', belt='#1b1817', buckle='#c4c6cc', oxford=0, bd=0, crease=1, button='#2c2c30')}[VN]   # 03: 검은 셔츠(2026-12-10 사용자 요청, 잭의상2)
rng = np.random.default_rng(7)


def save(A, name, q=88):
    Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)[::-1]).save(os.path.join(O, name), quality=q)


# 셔츠 512: 몸판 v .02~.78(u .5 = 앞 가운데), 소매 v .80~.98, 깃 v .985~.995(u 0~1 = 왼 깃 끝 → 목 뒤 → 오른 깃 끝)
N = 512; v, u = np.mgrid[0:N, 0:N] / N
A = np.ones((N, N, 3)) * hx(SET['shirt'])
if SET['oxford']:   # 옥스퍼드 천: 흰 씨실이 섞인 바구니 짜임
    iy, ix = np.mgrid[0:N, 0:N]
    w = ((ix // 2 + iy // 2) % 2 == 0) * (rng.random((N, N)) < 0.55)
    A += w[..., None] * (255 - A) * 0.12
    A *= 0.94
else:
    A *= (1 + 0.012 * np.sin(u * N * 2.6) * np.sin(v * N * 2.6))[..., None]
A += rng.normal(0, 1.2, (N, N, 1))
body = (v > 0.015) & (v < 0.79)
du = np.abs(u - 0.5)
A[body & (du < 0.016)] *= 0.985                                              # 앞여밈 단
A[body & (np.abs(du - 0.016) < 0.0018)] *= 0.9                                # 단 가장자리 박음선
for vb in np.arange(0.11, 0.70, 0.095):                                       # 단추(맨 위는 풀려서 그리지 않음)
    d = np.hypot((u - 0.5) * 1.0, (v - vb) * 0.55) * N
    A[body & (d < 3.2)] = hx(SET['button']); A[body & (d < 1.0)] *= 0.75
sl = (v >= 0.79) & (v < 0.982)
A[sl & (v > 0.957)] *= 0.98                                                   # 커프스(2026-12-21 잭개선1: v .93은 손목 7cm 위 아래팔 중간이라 회색 띠로 보였음 → 손목 쪽 .957, 줄도 옅게)
A[sl & (np.abs(v - 0.957) < 0.002)] *= 0.95
if SET['bd']:                                                                 # 깃 끝 단추(깃 바깥 끝 줄 v .995 가까이, 양 끝)
    for uc in (0.035, 0.965):
        d = np.hypot((u - uc) * 4.0, (v - 0.9935) * 60) * N / 8
        A[(v > 0.982) & (d < 3.0)] = hx(SET['button']); A[(v > 0.982) & (d < 1.0)] *= 0.78
save(A, 'shirt_%s.jpg' % VN)

# 바지 256: 다리마다 u 0 = 앞 가운데, v .02 허리 ~ .98 밑단
N = 256; v, u = np.mgrid[0:N, 0:N] / N
P = np.ones((N, N, 3)) * hx(SET['pants'])
P += rng.normal(0, 1.5, (N, N, 1))
cr = np.minimum(u, 1 - u)
if SET['crease']:
    P += (5 * np.exp(-(cr / 0.012) ** 2))[..., None]                          # 앞 주름선: 넓고 옅은 빛(2026-12-21 잭개선1: +14 가는 줄은 3D에서 굽은 회색 솔기처럼 보였음)
else:                                                                         # 면바지: 능직 사선 결, 주름선 없음
    iy, ix = np.mgrid[0:N, 0:N]; P += (((ix + iy) % 4) < 2)[..., None] * 5 - 2.5
P[(np.abs(u - 0.5) < 0.004)] -= 8                                             # 뒤 솔기
P[(np.abs(u - 0.25) < 0.003) | (np.abs(u - 0.75) < 0.003)] -= 5               # 옆 솔기
P[v > 0.965] -= 8                                                             # 밑단 접힘
save(P, 'pants_%s.jpg' % VN)

# 벨트 512x32: u .5 = 앞 가운데 버클, v 0 아래 ~ 1 위
W_, H_ = 512, 32; v, u = np.mgrid[0:H_, 0:W_] / np.array([H_, W_])[:, None, None]
L = np.ones((H_, W_, 3)) * hx(SET['belt'])
L += rng.normal(0, 2, (H_, W_, 1))
L[(v < 0.12) | (v > 0.88)] += 10                                              # 가장자리 박음선
bx = np.abs(u - 0.5) * W_; by = np.abs(v - 0.5) * H_
ring = (bx < 13) & (by < 14) & ~((bx < 9) & (by < 10))
L[ring] = hx(SET['buckle']); L[ring & (v > 0.5)] += 18
L[(bx < 9) & (by < 10)] = hx(SET['belt']) + 4                                 # 버클 안 가죽
L[(bx < 1.2) & (by < 10)] = hx(SET['buckle'])                                 # 버클 침
save(L, 'belt_%s.jpg' % VN)
print('ok', VN)
