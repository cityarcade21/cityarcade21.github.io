# 잭 사무라이 옷 그림 (2026-12-11 잭의상4, 사용자 요청 "사무라이 복장 3종"). 실제 유물·작품·가문 문장을 베끼지 않은 일반적인 모습
# python3 tex_samurai.py <출력폴더> 14|15|16   (출력폴더에 shoes.jpg 필요)
#   14 갑옷 무사: 검은 옻칠 비늘 판 + 붉은 끈 엮음 + 갑옷 치마 + 어깨 가리개 + 검남색 하카마 + 투구(목 가리개·금색 V 장식) + 긴 칼·짧은 칼
#      TUCK=0 NOCOL=1 NECK=6.2 YV=6.0 OFF=0.14 LONG=-2.6 RFLARE=0.45 SLO=0.12 POFF=0.2 LOOSE=0.25 PFLARE=0.5 BOFF=0.2 PTOP=1.2 HAT=kabuto HGAP=0.18 SODE=0.3 SWORD=2 V=14 python3 suit.py base.json samurai_armor.json
#   15 하오리·하카마: 검은 하오리(흰 둥근 무늬, 가슴 끈) 속 흰 기모노 깃 + 회색 줄무늬 하카마 + 흰 버선·짚신 + 긴 칼·짧은 칼
#      TUCK=0 NOCOL=1 NECK=6.25 YV=4.6 VK=0.35 OFF=0.6 LONG=-1.4 RFLARE=0.3 HANG=3.0 SLW=0.8 POFF=0.25 LOOSE=0.3 PFLARE=0.7 BOFF=0.3 SWORD=2 V=15 python3 suit.py base.json samurai_haori.json
#   16 떠돌이 낭인: 바랜 남색 기모노(하카마 속에 넣어 입음) + 갈색 하카마 + 삿갓 + 짚신 + 긴 칼
#      NOCOL=1 NECK=6.25 YV=4.4 VK=0.35 OFF=0.12 SLW=0.5 POFF=0.22 LOOSE=0.25 PFLARE=0.5 BOFF=0.25 HAT=kasa SWORD=1 V=16 python3 suit.py base.json samurai_ronin.json
# UV: 셔츠 몸판 v .02(목)~.78(끝단) u .5 앞; 소매 v .80~.98; 바지 u 0 앞 .25 바깥 v .02 허리~.98; 띠 u .5 앞
#     모자 u 0~.66 둘레(v 0 아래~1 꼭대기), 목 가리개 u .70~.96(v 위→아래), V 장식 u .975~; 칼 v 0~.3 손잡이 .3~.36 날밑 .36~1 칼집
import sys, os
import numpy as np
from PIL import Image
O, VN = sys.argv[1], sys.argv[2]
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
rng = np.random.default_rng(7)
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
def kimono_collar(A, col, under=None, w=0.035):   # 앞에서 V로 겹친 깃(왼쪽 섶이 위). 몸판 앞 u .5
    du = u - 0.5; yy = np.clip(0.30 - v, 0, None)
    for sg in (1, -1):
        m = body & (v < 0.30) & (np.abs(du - sg * yy * 0.55) < w)
        A[m] = col
    if under is not None:   # 깃 안쪽 속옷 깃
        for sg in (1, -1):
            m = body & (v < 0.28) & (np.abs(du - sg * (yy * 0.55 - w * 1.4)) < w * 0.5)
            A[m] = under
    A[body & (np.abs(u - 0.5) > 0.42) & (v < 0.06)] = col   # 목 뒤 깃
def hakama(col, stripe=None):
    P = flat(col, n2, 2.5)
    for k in range(6): P[(np.abs(u2 - (0.04 + k * 0.08)) < 0.006)] *= 0.82   # 큰 주름(앞)
    if stripe is not None: P[((u2 * 40) % 1) < 0.18] = stripe
    return P
def sword(saya, ito=hx('#1b1b22'), same=hx('#e9e4d4'), tsuba=hx('#3b3631')):
    S = np.ones((256, 64, 1)) * saya; sv, su = np.mgrid[0:256, 0:64] / 256.0; su = su * 4
    h = sv < 0.30
    S[h] = same                                                              # 손잡이 흰 상어 가죽 바탕
    dia = (np.abs(((sv * 15) % 1) - 0.5) + np.abs(((su * 2) % 1) - 0.5)) < 0.17   # 끈 사이로 보이는 흰 가죽(작은 마름모)
    S[h] = ito; S[h & dia] = same                                            # 검은 끈으로 감은 손잡이
    S[(sv >= 0.30) & (sv < 0.365)] = tsuba
    S[(sv > 0.365) & (sv < 0.39)] = hx('#b58a3a')                            # 칼집 입구 쇠
    S[sv > 0.965] = hx('#2b2622')
    S[(sv >= 0.39) & (sv < 0.965)] *= (1 + 0.18 * np.cos(su * np.pi * 2))[(sv >= 0.39) & (sv < 0.965)][:, None]   # 옻칠 광택 흉내
    return S
out = {}
if VN == '14':     # 갑옷 무사
    lac = hx('#191617'); red = hx('#a8301f'); nv = hx('#1d2440')
    A = flat(lac, N, 2.5)
    lame = (v * 30) % 1; cord = (u * 160) % 1
    lz = body & (v > 0.10)
    A[lz] = (red * (0.82 + 0.18 * (cord[lz] > 0.25))[:, None])                # 붉은 끈 엮음(촘촘한 세로 끈)
    A[lz & (lame < 0.2)] = lac * 1.2                                          # 검은 옻칠 비늘 판 줄(가로)
    A[lz & (lame >= 0.2) & (lame < 0.24)] = lac * 0.6
    A[body & (v < 0.10)] = lac * 1.1                                          # 가슴 위 판(무늬 없음)
    A[body & (np.abs(v - 0.10) < 0.006)] = hx('#b58a3a')                      # 금테
    sk = body & (v > 0.47)                                                    # 갑옷 치마: 앞뒤옆 네 쪽으로 갈라짐
    A[sk & ((np.abs(((u * 4) % 1) - 0.5) > 0.47))] = nv * 0.6
    A[sl] = flat(nv, N, 2)[sl]                                                # 팔: 검남색 천 + 작은 쇠판
    A[sl & ((v * 90) % 1 < 0.35) & ((u * 12) % 1 < 0.5)] = lac * 1.4
    out['shirt'] = A
    out['pants'] = hakama(nv)
    out['belt'] = hx('#e8e1cc') * np.ones((32, 512, 1)); out['belt'][:, (np.arange(512) % 40) < 6] = red   # 흰 띠 + 붉은 땀
    H = flat(lac, 256, 3); hv, hu = np.mgrid[0:256, 0:256] / 256
    H[(hu < 0.66) & ((hu * 64) % 1 < 0.12)] *= 1.7                            # 투구 세로 줄(스지)
    H[(hu < 0.66) & (hv < 0.06)] = hx('#b58a3a')                              # 아랫단 금테
    sh = (hu >= 0.68) & (hu < 0.97); lm = (hv * 5) % 1
    H[sh] = lac; H[sh & (lm < 0.14)] *= 0.5; H[sh & ((hu * 160) % 1 < 0.4) & (lm > 0.14)] = red   # 목 가리개 판 + 붉은 끈
    H[hu >= 0.97] = hx('#d4a640')                                             # 금색 V 장식
    out['hat'] = H
    O_ = np.ones((256, 256, 1)) * red; ov, ou = np.mgrid[0:256, 0:256] / 256      # 어깨 가리개: 판 6줄 + 붉은 끈
    O_ *= (0.82 + 0.18 * ((ou * 60) % 1 > 0.25))[..., None]
    O_[(ov * 6) % 1 < 0.22] = lac * 1.2; O_[ov > 0.95] = hx('#b58a3a')
    out['sode'] = O_
    out['sword'] = sword(hx('#151314'))
    shoes(hx('#1c1a19'), hx('#1c1a19'), 0.4)                                 # 검은 버선·신
elif VN == '15':   # 하오리·하카마
    bk = hx('#17171b'); wh = hx('#efece3')
    A = flat(bk, N, 2)
    kimono_collar(A, bk * 1.3, under=wh, w=0.04)
    inner = body & (v > 0.05) & (v < 0.34) & (np.abs((u - 0.5) - 0) < np.clip(0.30 - v, 0, None) * 0.55)   # 앞 V 안쪽: 흰 기모노
    A[inner] = hx('#9a9aa0')
    for cu, cv in ((0.5 + 0.17, 0.12), (0.5 - 0.17, 0.12), (0.0, 0.06), (0.97, 0.06)):   # 둥근 흰 무늬 다섯 군데 느낌(가슴 둘·등·소매)
        A[body & ((((u - cu) * 2.2) ** 2 + (v - cv) ** 2) < 0.022 ** 2)] = wh
    for sg in (1, -1):                                                        # 하오리 가슴 끈(흰 술)
        A[body & (np.abs(v - 0.30) < 0.008) & (np.abs(u - 0.5 - sg * 0.03) < 0.03)] = wh
    A[body & (np.abs(v - 0.315) < 0.02) & (np.abs(u - 0.5) < 0.012)] = wh
    A[body & (np.abs(u - 0.5) < 0.006) & (v > 0.30)] = bk * 0.6               # 앞 트임
    A[sl & (v > 0.975)] *= 0.8
    out['shirt'] = A
    out['pants'] = hakama(hx('#6f6f72'), stripe=hx('#3a3a3e'))
    out['belt'] = hx('#d9d3c0') * np.ones((32, 512, 1)) * (1 + 0.05 * np.sin(np.arange(512) * 0.6))[None, :, None]
    out['sword'] = sword(hx('#121112'))
    shoes(hx('#bfa36a'), 246, 0.5)                                            # 짚신 + 흰 버선
elif VN == '16':   # 떠돌이 낭인
    ind = hx('#3a4a63'); wh = hx('#cfc8b4')
    A = flat(ind, N, 4)                                                         # 바랜 남색
    kimono_collar(A, ind * 0.75, under=wh, w=0.04)
    inner = body & (v > 0.04) & (v < 0.30) & (np.abs(u - 0.5) < np.clip(0.28 - v, 0, None) * 0.5)
    A[inner] = hx('#d7c7a6') * 0.85                                           # 가슴 살 대신 바랜 속옷
    out['shirt'] = A
    out['pants'] = hakama(hx('#6a5238'))
    out['belt'] = hx('#2a2622') * np.ones((32, 512, 1))
    H = flat(hx('#b89a62'), 256, 6); hv, hu = np.mgrid[0:256, 0:256] / 256
    H[(hu < 0.66) & ((hv * 40) % 1 < 0.25)] *= 0.82                           # 짚 엮은 둥근 줄
    H[(hu < 0.66) & ((hu * 120) % 1 < 0.2)] *= 0.92
    out['hat'] = H
    out['sword'] = sword(hx('#2a1d16'), ito=hx('#3a2b1f'))
    shoes(hx('#a98d58'), hx('#d6cfbd'), 0.5)
for k, A in out.items(): save(A, '%s_%s.jpg' % (k, VN))
print('ok', VN, list(out))
