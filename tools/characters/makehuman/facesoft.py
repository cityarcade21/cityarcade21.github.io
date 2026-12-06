# 얼굴 굴곡 부드럽게(성숙해 보이는 꺼짐·주름 굴곡 줄이기) + 눈썹 모양 + 화장 옅게. 시안용.
# python3 soften.py 입력폴더 출력폴더   SM=굴곡 줄이기 횟수 CORNER=입꼬리 살짝 올림 FILL=볼·눈 밑 채우기 BROW=눈썹(0~1) LIP=입술 옅게(0~1) LIDC=눈두덩 색 빼기(0~1)
import json, os, sys, shutil
import numpy as np
from PIL import Image, ImageFilter
SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, d: float(os.environ.get(k, d))
SM, FILL, BROW, LIP, LIDC, CORNER = int(E('SM', 5)), E('FILL', 0.06), E('BROW', 1), E('LIP', 0.45), E('LIDC', 0.7), E('CORNER', 0.1)
if os.path.abspath(SRC) != os.path.abspath(DST): shutil.copytree(SRC, DST, dirs_exist_ok=True)
M = json.load(open(SRC + '/hero_game.json')); g = lambda n: next(m for m in M['meshes'] if m['name'] == n)
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
EP = np.array(g('eyes')['pos'], float)
EC = [(EP[s].min(0) + EP[s].max(0)) / 2 for s in (EP[:, 0] > 0, EP[:, 0] < 0)]; ey = EC[0][1]
b = g('body'); P = np.array(b['pos'], float); P0 = P.copy()
c = P[(np.abs(P[:, 0]) < 0.05) & (P[:, 1] > ey - 0.6) & (P[:, 1] < ey)]; NT = c[np.argmax(c[:, 2])]
YC = ey - 0.95; MOUTH = np.array([0, NT[1] - 0.33, NT[2] - 0.15])
# 같은 자리 점 묶기(이음매)
key = np.round(P, 3); _, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.ravel(); nW = inv.max() + 1
W = np.zeros((nW, 3)); W[inv] = P
F = inv[np.array(b['idx']).reshape(-1, 3)]
ed = np.unique(np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), axis=1), axis=0)
deg = np.bincount(ed.ravel(), minlength=nW).astype(float)
def mask(Q):
    x, y, z = Q[:, 0], Q[:, 1], Q[:, 2]
    m = ss(YC - 0.15, YC + 0.15, y) * ss(0.45, 0.9, z) * (1 - ss(ey + 0.75, ey + 1.0, y))
    for cc in EC: m *= ss(0.2, 0.36, np.linalg.norm((Q - cc) * [1, 1.3, 1], axis=1))        # 눈꺼풀 가장자리는 그대로
    m *= ss(0.3, 0.55, np.linalg.norm((Q - MOUTH) / [1.6, 1, 1.5], axis=1))    # 입술은 조금만
    m *= ss(0.25, 0.45, np.linalg.norm((Q - NT - [0, 0.05, -0.1]) / [1.5, 1.6, 1.5], axis=1))           # 코끝·콧방울 조금만
    return m
mk = mask(W)
for _ in range(SM):
    A = np.zeros((nW, 3)); np.add.at(A, ed[:, 0], W[ed[:, 1]]); np.add.at(A, ed[:, 1], W[ed[:, 0]])
    W += 0.5 * mk[:, None] * (A / np.maximum(deg, 1)[:, None] - W)
# 채우기: 눈 밑·앞볼·팔자 자리 살을 앞으로(젊은 얼굴의 살 도톰함)
for sx in (1, -1):
    for cen, rad, amt in (([sx * 0.33, ey - 0.3, 1.05], [0.3, 0.2, 0.5], 1.0), ([sx * 0.5, ey - 0.62, 0.95], [0.38, 0.36, 0.6], 1.0), ([sx * 0.3, NT[1] - 0.15, 1.1], [0.2, 0.3, 0.4], 0.6)):
        w = np.exp(-np.sum(((W - cen) / rad) ** 2, axis=1)) * mk
        W[:, 2] += FILL * amt * w; W[:, 0] += sx * FILL * 0.35 * amt * w
D = W[inv] - P0; PN = W[inv]
mo = (b.get('morph') or {}).get('mouth-corner-puller')
if CORNER and mo: PN[np.array(mo['i'])] += CORNER * np.array(mo['d'], float).reshape(-1, 3)   # 쉬는 얼굴의 처진 입꼬리를 조금 올림
b['pos'] = np.round(PN, 4).tolist()
# 눈썹·속눈썹은 가까운 살을 따라감
from scipy.spatial import cKDTree
tr = cKDTree(P0)
for n in ('brows', 'lashes'):
    m = g(n); Q = np.array(m['pos'], float); d, i = tr.query(Q, k=4); w = 1 / (d + 1e-3); Q += (D[i] * w[..., None]).sum(1) / w.sum(1)[:, None]
    if n == 'brows' and BROW:
        for sx in (1, -1):
            s = sx * Q[:, 0] > 0; ax = np.abs(Q[s, 0]); y = Q[s, 1]
            co = np.polyfit(ax, y, 2); cur = np.polyval(co, ax); res = y - cur
            flat = cur.mean() + (cur - cur.mean()) * (1 - 0.3 * BROW)      # 아치 낮추기(일자에 가깝게)
            Q[s, 1] = flat + res * (1 + 0.3 * BROW)          # 조금 도톰하게, 눈 쪽으로 조금 내림
    m['pos'] = np.round(Q, 4).tolist()
json.dump(M, open(DST + '/hero_game.json', 'w'), separators=(',', ':'))
# 화장 옅게
im = Image.open(SRC + '/body.jpg').convert('RGB'); a = np.asarray(im).astype(float); H, Wd = a.shape[:2]
uv = np.array(b['uv'], float); px = np.stack([uv[:, 0] * Wd, (1 - uv[:, 1]) * H], 1)
blur = np.asarray(im.filter(ImageFilter.GaussianBlur(14))).astype(float)
yy, xx = np.mgrid[0:H, 0:Wd]
def region(sel, r):
    q = px[sel]; lo = q.min(0) - r; hi = q.max(0) + r; return (xx > lo[0]) & (xx < hi[0]) & (yy > lo[1]) & (yy < hi[1])
if LIP:
    sel = (np.linalg.norm((P0 - MOUTH) / [1.6, 1, 1.5], axis=1) < 0.3) & (P0[:, 2] > 0.8)
    R = region(sel, 4); red = a[..., 0] - (a[..., 1] + a[..., 2]) / 2; base = np.median(red[R])
    w = np.clip((red - base - 6) / 25, 0, 1) * R
    w = np.asarray(Image.fromarray((w * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))).astype(float) / 255 * LIP
    tgt = np.array([224, 118, 122.])   # 연한 코랄 핑크
    lum = a.mean(-1, keepdims=True); t2 = tgt * (0.75 + 0.25 * lum / max(lum[w > 0.3].mean(), 1))
    a = a * (1 - w[..., None]) + t2 * w[..., None]
if LIDC:
    for cc in EC:
        d = np.linalg.norm((P0 - cc) * [1, 1.1, 1], axis=1); sel = (d < 0.34) & (np.sign(cc[0]) * P0[:, 0] > 0)
        q = px[sel]; ce = q.mean(0); rr = np.abs(q - ce).max(0) + 3
        w = np.clip(1.2 - np.sqrt(((xx - ce[0]) / rr[0]) ** 2 + ((yy - ce[1]) / rr[1]) ** 2), 0, 1)
        pink = np.clip(((a[..., 0] - a[..., 1]) - (blur[..., 0] - blur[..., 1]) + 4) / 14, 0, 1); dark = a.mean(-1) < 110   # 속눈썹 선은 남김
        w = w * pink * (~dark) * LIDC
        w = np.asarray(Image.fromarray((w * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))).astype(float) / 255
        skin = blur.copy(); skin[..., 1] = np.maximum(skin[..., 1], skin[..., 0] - 38)
        a = a * (1 - w[..., None]) + skin * w[..., None]
Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(DST + '/body.jpg', quality=93)
print('soften', 'SM', SM, 'FILL', FILL, 'max move', np.abs(D).max().round(3), 'NT', NT.round(2))
