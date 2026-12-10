# 잭 미 해병대 옷 그림 (2026-12-10 잭의상3, 사용자 요청 "미해병대"). 계급장·부대 마크·독수리 지구 닻 휘장은 그리지 않음(일반적인 모습만)
# python3 tex_usmc.py <출력폴더> 11|12|13
#   11 정복(드레스 블루): 검남색 윗옷(선 깃, 붉은 테, 금단추 6) + 흰 허리띠·금 버클 + 하늘색 바지(옆 붉은 줄) + 흰 정모(검은 챙) + 검은 구두
#      TUCK=0 NOCOL=1 NECK=6.3 YV=6.2 OFF=0.12 LONG=0.35 RFLARE=0.14 HANG=3.5 BOFF=0.12 PTOP=1.2 PMIR=1 HAT=peak V=11 python3 suit.py base.json usmc_dress.json
#   12 전투복(우드랜드 디지털 위장): 위장 상의(소매 걷어 올림) + 위장 바지 + 코요테색 부츠 + 위장 팔각모
#      TUCK=0 LONG=0.55 RFLARE=0.1 HANG=3.5 SL1=0.95 ANKLE=-5.9 SOCK=-5.5 SKOFF=0.11 HAT=cover V=12 python3 suit.py base.json usmc_util.json
#   13 근무복(서비스 C): 카키 반팔 셔츠(가슴 주머니 2) + 카키 허리띠·놋쇠 버클 + 녹색 바지 + 검은 구두
#      SL1=0.6 PMIR=1 V=13 python3 suit.py base.json usmc_svc.json
# UV: 셔츠 몸판 v .02(목)~.78(끝단) u .5 앞, 소매 v .80~.98, 깃 v .985~; 바지 u 0 앞 가운데·.25 바깥 옆선(PMIR=1이면 두 다리 모두) v .02 허리~.98; 벨트 u .5 앞; 모자 u 0~.66 둘레(v 0 아래~1 위), u .7~ 챙
import sys, os
import numpy as np
from PIL import Image
O, VN = sys.argv[1], sys.argv[2]
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
rng = np.random.default_rng(11)
def save(A, name): Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)[::-1]).save(os.path.join(O, name), quality=88)
def flat(c, n, s=2.0): return c * np.ones((n, n, 1)) + rng.normal(0, s, (n, n, 1))
N = 512; v, u = np.mgrid[0:N, 0:N] / N
body = (v > 0.015) & (v < 0.79); sl = (v >= 0.79) & (v < 0.982); col = v >= 0.982
n2 = 256; v2, u2 = np.mgrid[0:n2, 0:n2] / n2
SH = np.asarray(Image.open(os.path.join(O, 'shoes.jpg')).convert('L'), float); sy, sx = np.mgrid[0:512, 0:512] / 512
sock = (sx > 0.83) & (sy < 0.28); med = np.median(SH[SH > 25])
def shoes(c, sockcol, k=0.6):
    g = c[None, None] * (1 + (SH[..., None] - med) / 255 * k * 2)
    g[sock] = sockcol; Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).save(os.path.join(O, 'shoes_%s.jpg' % VN), quality=88)
def camo(n, px, k=1.0, ay=1.0):   # 디지털 위장: 여러 크기 얼룩을 4색으로 나누고 네모 점으로. ay: 세로로 늘어나는 그림(바지)은 세로 칸을 더 촘촘히
    my, mx = int(n // px * ay), n // px; F = np.zeros((my, mx))
    for sc, w in ((14, 1.0), (30, 0.6), (60, 0.4)):   # 2026-12-10 사용자 선택 2: 무늬를 더 잘게
        sc = max(3, int(sc * k)); g = rng.normal(0, 1, (max(3, int(sc * ay)), sc)); F += w * np.asarray(Image.fromarray(g.astype(np.float32)).resize((mx, my), Image.BICUBIC))
    F += rng.normal(0, 0.18, (my, mx))
    q = np.digitize(F, np.quantile(F, [0.40, 0.70, 0.88]))
    P = np.array([hx('#857f5a'), hx('#4d5835'), hx('#5a4630'), hx('#23241d')])[q]
    P = np.kron(P, np.ones((px, px, 1)))
    return np.asarray(Image.fromarray(P.astype(np.uint8)).resize((n, n), Image.NEAREST), float)
out = {}
if VN == '11':
    nv = hx('#141a2c'); red = hx('#b3262a'); gold = hx('#d0a74a'); sky = hx('#6f8fc4')
    A = flat(nv, N, 2)
    A[body & (np.abs(u - 0.5) < 0.004)] = red                                        # 앞 여밈 붉은 테
    A[body & (v > 0.765)] = red                                                      # 끝단 붉은 테
    A[sl & (v > 0.955)] = red; A[sl & (v > 0.962)] = nv                               # 소맷부리 테
    A[col] = nv; A[col & (v > 0.992)] = red                                          # 선 깃 + 붉은 테
    for k in range(6):                                                               # 금단추
        vc = 0.07 + k * 0.095; m = body & ((v - vc) ** 2 + ((u - 0.5) * 1.0) ** 2 < 0.011 ** 2)
        A[m] = gold * (1.1 - 0.6 * np.hypot(v[m] - vc, u[m] - 0.5) / 0.011)[:, None]
    out['shirt'] = A
    P = flat(sky, n2, 2.5); P[np.abs(u2 - 0.25) < 0.022] = red                       # 옆 붉은 줄
    out['pants'] = P
    B = hx('#f2f2ee') * np.ones((32, 512, 1)); B[:, 236:276] = gold; B[8:24, 244:268] = gold * 0.8
    out['belt'] = B
    H = flat(hx('#f4f4f0'), 256, 2); hv, hu = np.mgrid[0:256, 0:256] / 256
    H[hv < 0.32] = hx('#16161a'); H[(hv < 0.32) & (np.abs(hv - 0.16) < 0.03)] = gold * 0.9   # 검은 띠 + 금줄
    H[hu > 0.69] = hx('#0c0c0e') + 18 * (1 - hv[hu > 0.69])[:, None]                # 검은 에나멜 챙
    out['hat'] = H
    shoes(hx('#121214'), hx('#121214'), 0.9)
elif VN == '12':
    C = camo(N, 4); A = C + rng.normal(0, 3, C.shape)
    A[sl & (v > 0.93)] = hx('#a59a74') + rng.normal(0, 3, ((sl & (v > 0.93)).sum(), 3))   # 걷어 올린 소매(안감이 밝음)
    A[body & (np.abs(u - 0.5) < 0.004)] *= 0.75                                      # 앞 여밈
    for uc in (0.43, 0.57): A[body & (v > 0.09) & (v < 0.12) & (np.abs(u - uc) < 0.05)] *= 0.8   # 가슴 주머니 덮개(비스듬)
    out['shirt'] = A
    out['pants'] = camo(n2, 2, 0.6, 2.5) + rng.normal(0, 3, (n2, n2, 3))
    out['belt'] = hx('#8d7b55') * np.ones((32, 512, 1))
    out['socks'] = flat(hx('#9b8159'), n2, 4) * (1 - 0.25 * ((v2 * 20) % 1 < 0.08))[..., None]   # 코요테 부츠 목(끈 자리)
    H = camo(256, 2, 0.6); hv, hu = np.mgrid[0:256, 0:256] / 256; out['hat'] = H
    shoes(hx('#8f7550'), hx('#8f7550'), 0.5)
elif VN == '13':
    kh = hx('#a88f5e'); gr = hx('#55573c')   # 2026-12-10 사용자 선택 3: 피부색과 덜 비슷하게 진한 카키
    A = flat(kh, N, 2)
    A[body & (np.abs(u - 0.5) < 0.004)] *= 0.85
    for uc in (0.43, 0.57):                                                          # 가슴 주머니 + 덮개
        A[body & (v > 0.10) & (v < 0.22) & (np.abs(u - uc) < 0.045)] *= 0.94
        A[body & (v > 0.10) & (v < 0.125) & (np.abs(u - uc) < 0.048)] *= 0.86
    A[sl & (v > 0.965)] *= 0.9
    out['shirt'] = A
    out['pants'] = flat(gr, n2, 2.5)
    B = hx('#9c8a5e') * np.ones((32, 512, 1)); B[:, 238:274] = hx('#c9a13c'); out['belt'] = B
    shoes(hx('#121214'), hx('#121214'), 0.9)
for k, A in out.items():
    if k == 'belt': Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)[::-1]).save(os.path.join(O, 'belt_%s.jpg' % VN), quality=88)
    else: save(A, '%s_%s.jpg' % (k, VN))
print('ok', VN, sorted(out))
