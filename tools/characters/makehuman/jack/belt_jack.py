# 잭 벨트(2026-12-08 사용자 요청 "벨트 추가"): 셔츠 끝단 선을 따라 검은 가죽 벨트 + 은색 네모 버클을 옷 그림에 칠한다.
# python3 belt_jack.py <jack.json> <suit.jpg 입력> <출력.jpg> [BW=0.34 COL=#1b1817 BUCKLE=#c4c6cc]
# 셔츠 끝단 높이는 각도마다 재고(앞 3.02, 뒤 3.3쯤, 1 = 10cm), 벨트는 끝단 0.03 아래부터 BW 높이만큼. 셔츠가 바지 위로 덮인 모습이 넣어 입은 듯 보인다
import json, sys
import numpy as np
from PIL import Image

src, tin, tout = sys.argv[1:4]
OPT = dict(a.split('=', 1) for a in sys.argv[4:])
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
BW = float(OPT.get('BW', 0.34)); COL = hx(OPT.get('COL', '#1b1817')); BK = hx(OPT.get('BUCKLE', '#c4c6cc'))
m = [x for x in json.load(open(src))['meshes'] if x['name'] == 'suit'][0]
P = np.array(m['pos'], float).reshape(-1, 3); UV = np.array(m['uv'], float).reshape(-1, 2); F = np.array(m['idx']).reshape(-1, 3)
pants = (UV[:, 0] > 0.36) & (UV[:, 0] < 0.71)
S = P[~pants & (P[:, 1] < 4.5) & (np.abs(P[:, 0]) < 2)]; CZ = np.median(S[:, 2])
AN = np.radians(np.arange(-180, 181, 10)); HEM = []
for th in AN:
    sel = np.abs(np.angle(np.exp(1j * (np.arctan2(S[:, 0], S[:, 2] - CZ) - th)))) < 0.15
    HEM.append(S[sel, 1].min())
HEM = np.convolve(np.r_[HEM[-2:-1], HEM, HEM[1:2]], [0.25, 0.5, 0.25], 'valid')   # 살짝 부드럽게
hem = lambda x, z: np.interp(np.arctan2(x, z - CZ), AN, HEM)
im = np.array(Image.open(tin).convert('RGB'), float); H, W = im.shape[:2]


def paint(Q):
    x, y, z = Q[:, 0], Q[:, 1], Q[:, 2]
    b0 = hem(x, z) - 0.03; b1 = b0 + BW; t = (y - b0) / BW
    band = (y > b0) & (y < b1) & (np.abs(x) < 2.2)
    col = np.zeros((len(Q), 3)); a = np.zeros(len(Q))
    col[band] = COL; a[band] = 1
    st = band & ((np.abs(t - 0.12) < 0.035) | (np.abs(t - 0.88) < 0.035))      # 가장자리 바느질 선
    col[st] = COL * 1.9 + 10
    # 은색 네모 버클(앞 가운데): 가로 0.62, 세로 BW+0.08, 테 두께 0.07
    yc = (b0 + b1) / 2; hw, hh, e = 0.31, BW / 2 + 0.04, 0.07
    ins = (z > CZ) & (np.abs(x) < hw) & (np.abs(y - yc) < hh)
    inner = ins & (np.abs(x) < hw - e) & (np.abs(y - yc) < hh - e)
    ring = ins & ~inner
    col[ring] = BK; a[ring] = 1
    col[ring & ((y - yc) > hh - 0.025)] = BK * 1.08                        # 윗면 반짝임
    col[ring & ((y - yc) < -hh + 0.025)] = BK * 0.6                        # 아랫면 그늘
    col[inner] = COL * 1.15; a[inner] = 1                                  # 버클 안쪽은 벨트
    pin = inner & (np.abs(x + 0.02) < 0.018)
    col[pin] = BK * 0.85
    return col, a


for f in F:
    px = UV[f, 0] * W; py = (1 - UV[f, 1]) * H
    x0, x1 = int(np.floor(px.min())), int(np.ceil(px.max())); y0, y1 = int(np.floor(py.min())), int(np.ceil(py.max()))
    if x1 - x0 > W / 2 or P[f, 1].max() < 2.6 or P[f, 1].min() > 4.0: continue
    gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5); gx, gy = gx.ravel(), gy.ravel()
    d = (py[1] - py[2]) * (px[0] - px[2]) + (px[2] - px[1]) * (py[0] - py[2])
    if abs(d) < 1e-9: continue
    l0 = ((py[1] - py[2]) * (gx - px[2]) + (px[2] - px[1]) * (gy - py[2])) / d
    l1 = ((py[2] - py[0]) * (gx - px[2]) + (px[0] - px[2]) * (gy - py[2])) / d
    l2 = 1 - l0 - l1; ok = (l0 >= -0.02) & (l1 >= -0.02) & (l2 >= -0.02)
    if not ok.any(): continue
    Q = np.stack([l0[ok], l1[ok], l2[ok]], 1) @ P[f]; c, al = paint(Q)
    ix, iy = np.clip(gx[ok].astype(int), 0, W - 1), np.clip(gy[ok].astype(int), 0, H - 1); s = al > 0
    if not s.any(): continue
    shade = im[iy[s], ix[s]].mean(1, keepdims=True) / max(im[iy[s], ix[s]].mean(), 1)
    im[iy[s], ix[s]] = c[s] * np.clip(shade, 0.9, 1.1)
Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(tout, quality=92)
print('belt', tout)
