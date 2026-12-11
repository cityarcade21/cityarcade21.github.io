# 잭 옛 옷 그림 (2026-12-10 잭의상3, 사용자 선택 36 선비·35 로마 병사·33 중세 기사). 실제 유물·작품을 베끼지 않은 일반적인 모습
# python3 tex_hist.py <출력폴더> 08|09|10
#   08 조선 선비: 미색 도포 + 남색 세조대(가슴 띠·매듭 끈) + 흰 바지 + 검은 갓 + 검은 태사혜·흰 버선
#      GATR=2.175 GATH=0.75 GATB=0.814 GATT=0.814 NOCOL=1 TUCK=0 OFF=0.12 RFLARE=0.12 LONG=-6.3 SLW=0.9 BELTY=1.4 BW=0.08 BOFF=0.16 HAT=gat V=08 python3 suit.py base.json seonbi.json
#   09 로마 병사: 붉은 튜닉 + 가죽 갑옷·가죽 띠 치마 + 붉은 망토 + 청동 투구(붉은 깃) + 맨다리·가죽 샌들
#      NOCOL=1 NECK=6.05 YV=5.85 SL1=0.45 LONG=-1.6 RFLARE=0.2 NOPANTS=1 CAPE=-3.2 HAT=galea V=09 python3 suit.py base.json roman.json
#   10 중세 기사: 강철 판금 갑옷(몸·팔·다리) + 남색 망토 + 강철 투구(코 가리개) + 쇠 신발
#      TUCK=0 NOCOL=1 NECK=6.2 YV=6.0 LONG=-2.4 RFLARE=0.25 CAPE=-4.8 HAT=helm V=10 python3 suit.py base.json knight.json
# UV: 셔츠 몸판 v .02(목)~.78(끝단), u .5 앞; 소매 v .80~.98; 바지 v .02 허리~.98; 망토 u 0~1 좌→우 v .02 목~.98; 모자 u 0~.66 둘레(v 0 아래~1 꼭대기), u .7~ 깃 장식
import sys, os
import numpy as np
from PIL import Image
O, VN = sys.argv[1], sys.argv[2]
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
rng = np.random.default_rng(5)
def save(A, name): Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)[::-1]).save(os.path.join(O, name), quality=88)
def flat(c, n, s=2.0): return c * np.ones((n, n, 1)) + rng.normal(0, s, (n, n, 1))
N = 512; v, u = np.mgrid[0:N, 0:N] / N
body = (v > 0.015) & (v < 0.79); sl = (v >= 0.79) & (v < 0.982)
n2 = 256; v2, u2 = np.mgrid[0:n2, 0:n2] / n2
SH = np.asarray(Image.open(os.path.join(O, 'shoes.jpg')).convert('L'), float); sy, sx = np.mgrid[0:512, 0:512] / 512
sock = (sx > 0.83) & (sy < 0.28); med = np.median(SH[SH > 25])
def shoes(col, sockcol, k=0.6):
    g = col[None, None] * (1 + (SH[..., None] - med) / 255 * k * 2)
    g[sock] = sockcol; Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).save(os.path.join(O, 'shoes_%s.jpg' % VN), quality=88)
out = {}
if VN == '08':   # 2026-12-10 다듬기: 미색, 결 약하게, 동정·깃, 세조대 매듭 끈, 검은 태사혜
    iv = hx('#cfcbb6'); nv = hx('#2b3a6e')
    A = flat(iv, N, 2.0); A *= (1 + 0.010 * np.sin(v * N * 2.1))[..., None]       # 무명 결(약하게)
    A *= (1 - 0.05 * np.clip((v - 0.3) / 0.5, 0, 1))[..., None]                    # 아래로 갈수록 조금 어둡게
    du = u - 0.5
    kit = body & (v < 0.20) & (np.abs(du - (0.20 - v) * 0.6) < 0.04)              # 깃: 왼쪽 위에서 오른쪽 가슴으로 사선
    A[kit] *= 0.86
    dj = body & (v < 0.20) & (np.abs(du - (0.20 - v) * 0.6 + 0.03) < 0.014)       # 동정(흰 깃 덧댐)
    A[dj] = hx('#f4f3ee')
    A[body & (v > 0.20) & (np.abs(u - 0.53) < 0.004)] *= 0.9                        # 앞 여밈(가슴 아래)
    for uc in (0.515, 0.535):                                                       # 세조대 매듭 끈 두 가닥 + 술
        A[body & (v > 0.215) & (v < 0.50) & (np.abs(u - uc) < 0.005)] = nv
        A[body & (v > 0.50) & (v < 0.54) & (np.abs(u - uc) < 0.009)] = nv * 0.85
    A[body & (v > 0.205) & (v < 0.225) & (np.abs(u - 0.525) < 0.016)] = nv * 0.9   # 매듭
    A[sl & (v > 0.965)] *= 0.93
    out['shirt'] = A
    out['pants'] = flat(iv * 0.97, n2, 2)
    out['belt'] = nv * np.ones((32, 512, 1)) * (1 + 0.06 * np.sin(np.arange(512) * 0.8))[None, :, None]
    H = flat(hx('#151515'), 256, 3); hv, hu = np.mgrid[0:256, 0:256] / 256
    H *= (1 + 0.25 * (np.sin(hu * 256 * 2.2) > 0.6))[..., None]                     # 말총 결
    H[(hv > 0.48) & (hv < 0.52)] = hx('#2a2a2a')                                     # 대우 밑 띠
    out['hat'] = H
    shoes(hx('#1d1a19'), 245, 0.4)                                                  # 검은 태사혜 + 흰 버선
elif VN == '09':
    red = hx('#a3261f'); lea = hx('#7a4a26'); dk = hx('#4d2c15'); br = hx('#b08840')
    A = flat(red, N, 2)
    cu = body & (v < 0.50)                                                          # 가죽 갑옷(가슴·등)
    A[cu] = lea + rng.normal(0, 4, (cu.sum(), 3))
    A[cu & ((np.abs(v - 0.30) < 0.004) | (np.abs(v - 0.42) < 0.004) | (np.abs(u - 0.5) < 0.004))] = dk
    A[body & (np.abs(v - 0.50) < 0.012)] = dk
    pt = body & (v > 0.56)                                                          # 가죽 띠 치마(프테루게스)
    strip = (np.floor(u * 28) % 1 == 0) & ((u * 28) % 1 < 0.82)
    A[pt & strip] = lea * 0.95 + rng.normal(0, 3, ((pt & strip).sum(), 3))
    A[pt & strip & (v > 0.75)] = br                                                 # 띠 끝 쇠장식
    A[body & (np.abs(u - 0.5) > 0.44) & (v < 0.06)] = red
    out['shirt'] = A
    out['belt'] = lea * np.ones((32, 512, 1)); B_ = out['belt']; B_[:, (np.arange(512) % 24) < 6] = br
    out['cape'] = flat(red * 0.9, n2, 3) * (1 + 0.06 * np.sin(u2 * n2 * 0.35))[..., None]   # 주름
    H = flat(br, 256, 4); hv, hu = np.mgrid[0:256, 0:256] / 256
    H[(hv < 0.12) & (hu < 0.66)] *= 0.8                                              # 아랫단 테
    H[hu > 0.68] = red * 1.05 + rng.normal(0, 8, ((hu > 0.68).sum(), 3))            # 붉은 깃
    out['hat'] = H
    shoes(hx('#6b4122'), hx('#6b4122') * 1.1)                                       # 가죽 샌들(발목 끈)
elif VN == '10':
    st = hx('#7f878f'); dk = hx('#4a5057'); nv = hx('#22305e')
    A = flat(st, N, 3)
    A *= (1 + 0.10 * np.sin(u * np.pi * 2 + 1.0))[..., None]                         # 금속 광택 흉내
    A[body & ((v * 14) % 1 < 0.06) & (v > 0.45)] = dk                               # 허리 아래 판 이음
    A[body & (np.abs(v - 0.44) < 0.008)] = dk
    A[sl & ((v * 60) % 1 < 0.12)] = dk                                              # 팔 판 이음
    out['shirt'] = A
    P = flat(st, n2, 3); P[(v2 * 18) % 1 < 0.07] = dk * 1.1; P[np.abs(v2 - 0.48) < 0.02] = dk   # 다리 판·무릎
    out['pants'] = P
    out['belt'] = hx('#4a2e18') * np.ones((32, 512, 1)); out['belt'][:, 240:272] = hx('#c0c4c8')
    out['cape'] = flat(nv, n2, 3) * (1 + 0.07 * np.sin(u2 * n2 * 0.35))[..., None]
    H = flat(st * 1.05, 256, 3); hv, hu = np.mgrid[0:256, 0:256] / 256
    H[(hv < 0.08)] = dk; H[(np.abs(hv - 0.55) < 0.015)] = dk
    out['hat'] = H
    shoes(hx('#8e959c'), hx('#7c838a'))                                            # 쇠 신발
for k, A in out.items():
    if k == 'belt': Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)[::-1]).save(os.path.join(O, 'belt_%s.jpg' % VN), quality=88)
    else: save(A, '%s_%s.jpg' % (k, VN))
print('ok', VN, sorted(out))
