# 옆머리를 귀에 건 것처럼: 귀를 덮는 머리 면에 귀 모양 창을 내어 귀가 보이게 한다 (2026-12-05, 사용자 "귀에다 걸고 전체적으로 동그랗게")
# python3 eartuck.py 입력.json 출력.json   (입력은 hairfine.py까지 한 모델. 그다음에 bangs_carve.py)
# 방법: 머리 그림의 투명도를, 그 칸의 실제 위치(옆에서 본 z, y)가 "귀 뒤 가장자리 ~ 얼굴 옆 가닥 사이, 귀 위 둥근 선 아래"이면 0으로 판다(|x|가 XMIN보다 큰 옆면만, 겹 전부).
#       (처음에는 귀 둘레 타원만 팠더니 머리에 구멍을 낸 것처럼 보였다)
#       가장자리는 가닥 방향(세로)으로 들쭉날쭉하게 해서 잘라 낸 구멍처럼 보이지 않게 한다. 귀 앞 구레나룻 쪽 머리와 귀 뒤 머리는 남는다.
#       그림은 <이름><TEXSUF>.png로 따로 저장. 단위 0.1m
import json, os, sys
import numpy as np
from PIL import Image
SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, v: float(os.environ.get(k, v))
XMIN, RZ, RY, FEA = E('XMIN', 0.3), E('RZ', 0.2), E('RY', 0.3), E('EFEA', 0.012)
SW, WISP, TAPER = E('SW', 0.018), E('WISP', 0.07), E('TAPER', 0.4)   # 가닥 폭, 가닥 끝이 선 아래로 삐져나오는 길이, 얼굴 옆 가닥이 가늘어지는 구간 길이
M = json.load(open(SRC)); d = {m['name']: m for m in M['meshes']}
h = d['hair']; P = np.array(h['pos']); I = np.array(h['idx']).reshape(-1, 3); UV = np.array(h['uv'])
B = np.array(d['body']['pos']); ear = B[(np.abs(B[:, 0]) > 0.7) & (B[:, 1] > 6.0) & (B[:, 1] < 7.1)]
zc, yc = (ear[:, 2].min() + ear[:, 2].max()) / 2 + E('DZ', 0.0), (ear[:, 1].min() + ear[:, 1].max()) / 2 + E('DY', 0.0)
ZF = E('ZF', 0.98)       # 이보다 앞쪽(얼굴 옆 가닥)은 남긴다
def pattern(x, y, z):
    # 귀 앞 옆머리를 귀 뒤로 넘긴 모양: 귀 뒤 가장자리(zb)부터 얼굴 옆 가닥(ZF) 사이, 귀 위 둥근 선(ytop) 아래를 머리끝까지 비운다
    # 가장자리를 가닥 끝처럼(2026-12-05 Fable: 고른 사인 톱니는 귀 위 머리 선이 계단으로 보였다): 앞뒤(z)로 폭 SW짜리 가닥마다 길이가 제각각이고 끝이 뾰족하게.
    # 머리 결이 세로라, 가로로 지나는 선(귀 위 선, 얼굴 옆 가닥 끝)에서 가닥이 삐죽삐죽 내려온 모양이 된다
    cidx = np.floor(z / SW).astype(int); u = z / SW - cidx; ln = (np.sin(cidx * 12.9898) * 43758.5453) % 1.0
    j = -WISP * (0.25 + 0.75 * ln) * (1 - np.abs(2 * u - 1)) ** 0.8
    zb = zc - RZ + 0.05 * np.clip((yc - y) / 0.5, 0, 1)                       # 귀 아래로는 조금 앞으로(귀 뒤 머리가 목선을 따라 내려오게)
    u = np.clip((z - zc) / RZ, -1, 1); arc = yc + RY * np.sqrt(1 - np.minimum(u, 0) ** 2)   # 귀 위쪽 둥근 선
    ytop = np.where(z < zc, arc, yc + RY - E('SLOPE', 0.25) * (z - zc) / (ZF - zc))      # 귀 앞으로는 관자놀이 쪽으로 비스듬히 내려간다
    yl = E('YLOCK', 6.45); tp = np.clip((yl + TAPER - y) / TAPER, 0, 1) ** 1.4
    zf = ZF + 2.0 * np.clip((yl - 0.04 - y) / 0.2, 0, 1)   # 얼굴 옆 가닥: 광대 높이(YLOCK)로 내려가며 뒤쪽부터 가늘어져 앞쪽 끝이 뾰족하게 끝난다(예전엔 가로로 반듯하게 잘렸다)
    ins = np.minimum(np.minimum(z - zb, zf - z), ytop - y + j)                # 가닥 끝 모양은 가로로 지나는 선(귀 위)에만. 세로 가장자리에 넣으면 가는 세로줄이 남는다
    a = 1 - np.clip(ins / FEA, 0, 1)
    # 얼굴 옆 가닥(z > ZF)은 앞을 보는 면이라 폭이 좌우(|x|)로 나 있다: 내려가며 귀 쪽(바깥)부터 좁혀 얼굴 쪽 가장자리에서 뾰족하게 끝낸다
    xlim = E('LOCKX', 0.50) + E('LOCKW', 0.22) * (1 - tp)
    a = np.minimum(a, 1 - np.clip((np.abs(x) - xlim + j * 0.4) / FEA, 0, 1) * (z > ZF - 0.03) * (y < yl + TAPER))
    xm = np.where(y > 6.5, XMIN, 0.1)                                        # 턱 아래로 말려 들어온 끝도 비운다(앞머리 높이에서는 옆면만)
    return np.maximum(a, np.clip((xm + 0.05 - np.abs(x)) / 0.05, 0, 1))
C = P[I].mean(1); sel = (np.abs(C[:, 0]) > 0.05) & (C[:, 1] < yc + RY * 1.5) & (C[:, 2] > zc - RZ * 1.6) & ((C[:, 2] < ZF + 0.15) | (C[:, 1] < 6.6))
dn = os.path.dirname(SRC); tex = Image.open(os.path.join(dn, h['tex'])).convert('RGBA'); W, H = tex.size
arr = np.array(tex).astype(float); mul = np.ones((H, W)); done = np.zeros((H, W), bool)
for f in I[sel]:
    t = UV[f] * [W, H]; t[:, 1] = H - t[:, 1]
    x0, y0 = np.floor(t.min(0)).astype(int) - 1; x1, y1 = np.ceil(t.max(0)).astype(int) + 1
    xs, ys = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5)
    a, b, c = t; den = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
    if abs(den) < 1e-9: continue
    l1 = ((b[1] - c[1]) * (xs - c[0]) + (c[0] - b[0]) * (ys - c[1])) / den
    l2 = ((c[1] - a[1]) * (xs - c[0]) + (a[0] - c[0]) * (ys - c[1])) / den; l3 = 1 - l1 - l2
    ins = (l1 >= -0.02) & (l2 >= -0.02) & (l3 >= -0.02)
    w = [l1 * P[f[0], k] + l2 * P[f[1], k] + l3 * P[f[2], k] for k in range(3)]
    pa = pattern(*w)
    yy = np.clip(np.arange(y0, y1 + 1), 0, H - 1); xx = np.clip(np.arange(x0, x1 + 1), 0, W - 1)
    ix = np.ix_(yy, xx); m_ = mul[ix]; dd = done[ix]
    m_[ins] = np.where(dd[ins], np.minimum(m_[ins], pa[ins]), pa[ins]); dd |= ins; mul[ix] = m_; done[ix] = dd
oth = np.zeros((H, W), bool)
for f in I[~sel]:
    cu = UV[f].mean(0); oth[min(H - 1, int(H - cu[1] * H)), min(W - 1, int(cu[0] * W))] = True
arr[..., 3] *= mul; name = h['tex'].replace('.png', os.environ.get('TEXSUF', '_e') + '.png')
Image.fromarray(arr.clip(0, 255).astype(np.uint8), 'RGBA').save(os.path.join(os.path.dirname(DST) or '.', name)); h['tex'] = name
json.dump(M, open(DST, 'w')); print('eartuck: faces', int(sel.sum()), 'carved texels', int((mul < 0.99).sum()), '| other faces on carved texel', int((oth & (mul < 0.99)).sum()), '| ear centre z y', round(zc, 2), round(yc, 2))
