# 잭 미 해병대 완전군장 그림 (2026-12-11 잭의상4, 사용자 요청 "미해병대 완전군장"). 계급장·부대 마크·휘장은 그리지 않음(일반적인 모습만)
# python3 tex_usmc_full.py <출력폴더> 17|18|19   (출력폴더에 shoes.jpg 필요)
#   17 우드랜드 위장복 + 코요테색 조끼·주머니·배낭 + 우드랜드 헬멧 덮개
#   18 사막 위장복 + 코요테색 조끼·주머니·배낭 + 사막 헬멧 덮개
#   19 우드랜드 위장복 + 올리브색 조끼·주머니·배낭 + 우드랜드 헬멧 덮개
#   모양(세 벌 같음, V만 바꿈):
#      TUCK=0 LONG=0.55 RFLARE=0.1 HANG=3.5 ANKLE=-5.9 SOCK=-5.5 SKOFF=0.11 HAT=lwh HELMY=7.8 HDROP=0.55 HGAP=0.2 VEST=0.22 PACK=1 KNEE=1 GOGGLE=2 GUN=11 CARRY=11 V=17 python3 suit.py base.json usmc_full.json  (총 그림: python3 gun.py <폴더> real)
# 무릎 보호대 u .40~.48, 고글은 모자 그림 u .7~; 장갑은 출력폴더에 base.json이 있으면 body_XX.jpg(손 자리만 칠함, 게임에선 base body 그림 바꾸기)
# 배낭: 둥근 네모 단면(u .52~.98 둘레, 바깥면 u .75)
# UV: 조끼 몸통 v .02(위)~.78(아래) u 둘레, 어깨 끈 u .9~.96 v .8~.98; 장비 u .02~.48 탄창 주머니, u .52~.98 배낭(면마다 v 0 아래~1 위)
import sys, os
import numpy as np
from PIL import Image
O, VN = sys.argv[1], sys.argv[2]
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
rng = np.random.default_rng(11)
def save(A, name): Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)[::-1]).save(os.path.join(O, name), quality=88)
def flat(c, n, s=2.0): return c * np.ones((n, n, 1)) + rng.normal(0, s, (n, n, 1))
N = 512; v, u = np.mgrid[0:N, 0:N] / N
body = (v > 0.015) & (v < 0.79); sl = (v >= 0.79) & (v < 0.982)
n2 = 256; v2, u2 = np.mgrid[0:n2, 0:n2] / n2
SH = np.asarray(Image.open(os.path.join(O, 'shoes.jpg')).convert('L'), float); sy, sx = np.mgrid[0:512, 0:512] / 512
sock = (sx > 0.83) & (sy < 0.28); med = np.median(SH[SH > 25])
def shoes(c, sockcol, k=0.6):
    g = c[None, None] * (1 + (SH[..., None] - med) / 255 * k * 2)
    g[sock] = sockcol; Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).save(os.path.join(O, 'shoes_%s.jpg' % VN), quality=88)
WOOD = ['#857f5a', '#4d5835', '#5a4630', '#23241d']; DES = ['#c8b48e', '#a8916a', '#86704f', '#5f4d38']
def camo(n, px, pal, k=1.0, ay=1.0):   # tex_usmc.py와 같은 디지털 위장(색만 바꿈)
    my, mx = int(n // px * ay), n // px; F = np.zeros((my, mx))
    for sc, w in ((14, 1.0), (30, 0.6), (60, 0.4)):
        sc = max(3, int(sc * k)); g = rng.normal(0, 1, (max(3, int(sc * ay)), sc)); F += w * np.asarray(Image.fromarray(g.astype(np.float32)).resize((mx, my), Image.BICUBIC))
    F += rng.normal(0, 0.18, (my, mx))
    q = np.digitize(F, np.quantile(F, [0.40, 0.70, 0.88]))
    P = np.array([hx(c) for c in pal])[q]
    P = np.kron(P, np.ones((px, px, 1)))
    return np.asarray(Image.fromarray(P.astype(np.uint8)).resize((n, n), Image.NEAREST), float)
pal = DES if VN == '18' else WOOD
gc = hx('#5b5a3e') if VN == '19' else hx('#76603f')          # 장비 색: 올리브 / 코요테
out = {}
A = camo(N, 4, pal) + rng.normal(0, 3, (N, N, 3))
A[body & (np.abs(u - 0.5) < 0.004)] *= 0.75                     # 앞 여밈
S_ = camo(N, 4, pal)[:340, :220]                                   # 소매: 그림이 둘레(u)로 넓고 길이(v)로 좁게 늘어나므로 무늬를 반대로 눌러 붙임(줄무늬 방지)
nsl = sl.sum(0).max(); r0 = np.argmax(sl[:, 0])
A[r0:r0 + nsl] = np.asarray(Image.fromarray(S_.astype(np.uint8)).resize((N, nsl), Image.NEAREST), float) + rng.normal(0, 3, (nsl, N, 3))
A[sl & (v > 0.965)] *= 0.85                                     # 소매 끝(내려 입음)
out['shirt'] = A
out['pants'] = camo(n2, 2, pal, 0.6, 2.5) + rng.normal(0, 3, (n2, n2, 3))
out['belt'] = gc * 0.9 * np.ones((32, 512, 1))
out['socks'] = flat(hx('#9b8159'), n2, 4) * (1 - 0.25 * ((v2 * 20) % 1 < 0.08))[..., None]   # 코요테 부츠 목
H = camo(256, 2, pal, 0.6); hv, hu = np.mgrid[0:256, 0:256] / 256
H[(hu < 0.66) & (np.abs(hv - 0.22) < 0.03)] = hx('#2a2a24')     # 헬멧 둘레 끈
out['hat'] = H
Vt = flat(gc, N, 3)
Vt[body & ((v * 26) % 1 < 0.16)] *= 0.8                         # 몰리 띠(가로 줄)
Vt[body & ((u * 64) % 1 < 0.05) & ((v * 26) % 1 >= 0.16)] *= 0.9   # 띠 박음질
Vt[body & (v < 0.05)] *= 0.8                                     # 윗단 테
Vt[v >= 0.79] = gc * 0.95; Vt[(v >= 0.79) & ((u * 200) % 1 < 0.1)] *= 0.8   # 어깨 끈
out['vest'] = Vt
G = flat(gc, N, 3)
p_ = u < 0.39
G[p_ & (v > 0.72)] *= 0.82                                        # 주머니 덮개
G[p_ & (np.abs(v - 0.72) < 0.012)] *= 0.6
G[p_ & (np.abs(v - 0.40) < 0.05)] *= 0.75                         # 주머니 몰리 띠
k_ = u >= 0.5
G[k_ & (v > 0.82)] *= 0.85                                        # 배낭 뚜껑
G[k_ & (np.abs(v - 0.82) < 0.01)] *= 0.6
for uc in (0.69, 0.81): G[k_ & (np.abs(u - uc) < 0.008)] *= 0.65  # 배낭 바깥면(u .75) 조임 끈 두 줄
G[k_ & ((v * 18) % 1 < 0.12) & (v < 0.6) & (np.abs(u - 0.75) < 0.05)] *= 0.75   # 배낭 바깥면 몰리
kn = (u >= 0.39) & (u < 0.5)                                      # 무릎 보호대: 회색 굳은 판 + 가운데 볼록(2026-12-11 사용자 선택 6번: 고글 2배 + 회색 무릎)
G[kn] = hx('#7d7f7a') * (1 + 0.25 * np.exp(-((v[kn] - 0.5) / 0.25) ** 2))[:, None]
out['gear'] = G
H[(hu >= 0.7) & (hv > 0.3) & (hv < 0.7)] = hx('#15171a')                  # 고글 렌즈(검은 띠)
H[(hu >= 0.7) & ((hv <= 0.3) | (hv >= 0.7))] = hx('#2b2a24')            # 고글 테
H[(hu >= 0.7) & (np.abs(hv - 0.42) < 0.04)] = hx('#5a6470')            # 렌즈 반사
BP = os.path.join(O, 'base.json')
if os.path.exists(BP):   # 장갑: 기본 몸 그림(body.jpg)에서 손·손가락 뼈를 따르는 면의 그림 자리만 코요테색으로 칠함
    import json
    from PIL import ImageDraw, ImageFilter
    M = json.load(open(BP)); bd = M['meshes'][0]; names = [b['name'] for b in M['bones']]
    hb = np.array([n.startswith(('hand', 'index', 'middle', 'pinky', 'ring', 'thumb')) for n in names])
    si = np.array(bd['skinIndex']).reshape(-1, 4); sw = np.array(bd['skinWeight']).reshape(-1, 4); hw_ = (sw * hb[si]).sum(1)
    UV = np.array(bd['uv']).reshape(-1, 2); F3 = np.array(bd['idx']).reshape(-1, 3)
    BI = Image.open(os.path.join(O, 'body.jpg')).convert('RGB'); W_, H_ = BI.size; mk = Image.new('L', (W_, H_), 0); dr = ImageDraw.Draw(mk)
    for f in F3[(hw_[F3] > 0.5).all(1)]: dr.polygon([(UV[i, 0] * W_, (1 - UV[i, 1]) * H_) for i in f], fill=255)
    mk = mk.filter(ImageFilter.MaxFilter(5)); m_ = np.asarray(mk) > 128
    BA = np.asarray(BI, float); L_ = BA.mean(2, keepdims=True); BA[m_] = (hx('#5c4a33')[None] * (0.6 + 0.5 * L_[m_] / max(L_[m_].mean(), 1)))
    Image.fromarray(np.clip(BA, 0, 255).astype(np.uint8)).save(os.path.join(O, 'body_%s.jpg' % VN), quality=90)
shoes(hx('#8f7550'), hx('#8f7550'), 0.5)                         # 코요테 부츠
for k, A in out.items(): save(A, '%s_%s.jpg' % (k, VN))
print('ok', VN, list(out))
