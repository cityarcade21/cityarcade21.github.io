# 시스루뱅 만들기 2 (2026-12-05, bangs_new.py 대신): 원래 앞머리 면을 그대로 쓰고, 길이만 늘린 뒤 머리 그림의 투명도를 가닥 모양으로 파낸다
# python3 bangs_carve.py 입력.json 출력.json
# 왜: 띠를 새로 붙이는 방식(bangs_new.py)은 띠가 울퉁불퉁한 기존 머리 겉면에서 이마로 꺾이고 서로 겹쳐, 면마다 빛 방향·깊이가 달라 얼룩지고
#     자른 자리에 살이 비쳤다. 원래 앞머리 면은 색·결·윤기(노멀맵)·그늘 값이 이미 나머지 머리와 이어져 있다
# 1) 앞머리 점(앞쪽, YS 아래)을 아래로 늘려 끝이 Y_END(눈썹 아래)까지 오게 하고, 얼굴(이마·눈썹·속눈썹)에서 OFF만큼 띄운다
# 2) 앞머리 면이 쓰는 그림 칸마다 그 자리의 실제 위치(x, y)를 구해, 가닥 묶음 모양(가운데 살짝 가르고 끝이 가늘게 갈라짐)으로 투명도를 곱한다
# 그림은 <이름>_b.png로 따로 저장(원본 그대로), 노멀맵은 그대로 쓴다. 단위는 모델 그대로(0.1m)
import json, os, sys
import numpy as np
from PIL import Image

SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, v: float(os.environ.get(k, v))
Y0 = E('Y0', 7.14)          # 이 높이부터 가닥 사이가 벌어지기 시작
Y_END = E('Y_END', 6.71)    # 가닥 끝(눈썹 아래)
YS = E('YS', 7.05)          # 이 높이 아래를 늘린다
XW = E('XW', 0.47)          # 앞머리 양 끝
NCL = int(E('N', 26))       # 가닥 묶음 수
PART = E('PART', 0.05)      # 가운데 가르마: 가운데 묶음 끝이 옆으로 벌어지는 만큼
THIN = E('THIN', 0.62)      # 끝으로 갈수록 가늘어지는 정도(클수록 더 비침)
OFF = E('OFF', 0.045)       # 얼굴에서 띄우는 거리
FEA = E('FEA', 0.004)       # 가닥 가장자리 부드럽게
rng = np.random.default_rng(int(E('SEED', 11)))

M = json.load(open(SRC)); d = {m['name']: m for m in M['meshes']}
h = d['hair']; P = np.array(h['pos']); I = np.array(h['idx']).reshape(-1, 3); UV = np.array(h['uv'])
eyes = np.array(d['eyes']['pos']); eye_y, eye_z = eyes[:, 1].mean(), eyes[:, 2].max()
B = np.array(d['body']['pos']); HB = B[(B[:, 1] > eye_y - 0.3) & (np.abs(B[:, 0]) < 0.8)]
FR = np.vstack([HB, np.array(d['brows']['pos']), np.array(d['lashes']['pos'])])
FR = np.vstack([FR, B[(B[:, 1] > eye_y - 0.9) & (B[:, 1] <= eye_y - 0.3) & (np.abs(B[:, 0]) < 0.8) & (B[:, 2] > 0.3)]])   # 광대·볼(드리운 옆 가닥용)
def front_z(x, y, r=0.05):
    s = FR[(np.abs(FR[:, 0] - x) < r) & (np.abs(FR[:, 1] - y) < r)]
    return s[:, 2].max() if len(s) else None

# 앞머리 면: 얼굴 앞쪽, 눈 위, Y0보다 조금 위까지
C = P[I].mean(1)
bang = (C[:, 2] > eye_z - 0.15) & (C[:, 1] > eye_y) & (C[:, 1] < Y0 + 0.1) & (np.abs(C[:, 0]) < XW + 0.05)
bv = np.unique(I[bang]); y_old = P[bv][np.abs(P[bv][:, 0]) < 0.3][:, 1].min()   # 가운데 쪽 앞머리 끝(양옆 머리는 더 길어서 빼고 잰다)
# 1) 늘리기(양 끝은 옆머리와 이어지게 덜 늘린다)
k = (YS - Y_END) / (YS - y_old)
P2 = P.copy()
# 양옆 드리우기(2026-12-05, 사용자 참고 사진: 양옆 가닥이 눈꼬리 바깥·관자놀이를 덮으며 광대 높이까지 내려와 옆머리와 이어진다)
# SIDE_DROP > 0이면 |x| > DRAPE_X 인 앞머리 점을 옆으로 갈수록 더 길게(끝 높이 Y_END - SIDE_DROP*s^1.3) 늘리고, 내려가며 바깥으로 흐르게(SIDE_FAN) 한다.
# 예전 SIDE_L은 늘리는 비율이 작고 얼굴에서 띄우는 처리가 양 끝에서 0이라 길게 내려오지 못했다. PU: 흐르기 전 자리(가닥 무늬는 이 자리로 계산해 면과 함께 흐른다)
DROP, DFAN, DX0, DOFF = E('SIDE_DROP', 0), E('SIDE_FAN', 0.14), E('DRAPE_X', 0.27), E('DRAPE_OFF', 0.04)
sside = lambda ax: np.clip((ax - DX0) / (XW + 0.05 - DX0), 0, 1)
ybot = lambda ax: Y_END - DROP * sside(ax) ** 1.3
PU = P.copy()
# 앞머리 면은 양 끝으로 갈수록 원래 짧다(끝이 높다). 자리(|x|)마다 원래 끝 높이를 재서, 그 끝이 목표 높이에 닿게 늘린다
_gx = np.arange(0, XW + 0.12, 0.03); _YO = {}
for _sg in (1, -1):   # 머리 메시가 좌우 똑같지 않아 쪽마다 따로 잰다(한꺼번에 재면 한쪽만 덜 내려온다)
    _q = P[bv][P[bv][:, 0] * _sg >= -0.02]; _ax = np.abs(_q[:, 0])
    _lo = np.array([_q[np.abs(_ax - g) < 0.04][:, 1].min() if (np.abs(_ax - g) < 0.04).any() else np.nan for g in _gx]); _ok = ~np.isnan(_lo); _YO[_sg] = (_gx[_ok], _lo[_ok])
yold_at = lambda x: np.interp(abs(x), *_YO[1 if x >= 0 else -1])
for v in bv:
    x, y, z = P[v]
    if y >= YS: continue
    ax = abs(x); w = 1 - np.clip((ax - 0.28) / (XW - 0.28), 0, 1) ** 1.5   # 양 끝으로 갈수록 덜 늘린다(관자놀이 쪽 옆머리와 턱지지 않게)
    sl = np.clip((ax - E('SIDE_LX', 0.3)) / (XW - E('SIDE_LX', 0.3)), 0, 1) ** 1.5 * E('SIDE_L', 0)   # 양옆은 더 길게(옆머리 쪽으로 늘어지게)
    wl = 1.0 if E('SIDE_L', 0) else w                                   # 옆을 길게 할 때는 양 끝도 끝까지 늘린다
    y2 = YS - (YS - y) * (1 + (k - 1) * wl) * (1 + sl / (YS - Y_END))
    fz = front_z(x, y2); z2 = z + w * (max(z, fz + OFF) - z) if fz is not None else z
    if DROP and ax > DX0:
        s_ = sside(ax); y2d = YS - (YS - y) * (YS - ybot(ax)) / max(0.05, YS - yold_at(x)); t_ = np.clip((YS - y2d) / (YS - ybot(ax)), 0, 1)
        x2 = x + np.sign(x) * DFAN * s_ * t_ ** 1.5
        fz = front_z(x2, y2d, 0.07); b_ = min(1.0, s_ * 4)                      # DRAPE_X 바로 바깥에서는 예전 값과 서서히 섞는다
        zd = max(z if t_ < 0.3 else -9, fz + OFF + (DOFF - OFF) * t_) if fz is not None else z   # 얼굴(광대·눈꼬리)과 옆머리 위에 얹히게 조금 더 띄운다
        PU[v] = [x, y2 + (y2d - y2) * b_, z]; P2[v] = [x + (x2 - x) * b_, y2 + (y2d - y2) * b_, z2 + (zd - z2) * b_]; continue
    PU[v] = [x, y2, z2]; P2[v] = [x, y2, z2]
print('bang faces', int(bang.sum()), 'verts', len(bv), 'bottom y', round(float(y_old), 3), '->', round(float(P2[bv][:, 1].min()), 3))

# 2) 가닥 묶음 모양(실제 위치 x, y에서의 투명도)
cs = np.linspace(-XW, XW, NCL) + rng.normal(0, 0.011, NCL); sp = 2 * XW / (NCL - 1)
cen = np.exp(-(cs / 0.12) ** 2); side = np.where(cs >= 0, 1, -1)
dxs = side * PART * cen + cs * 0.08 + rng.normal(0, 0.008, NCL)
yend = Y_END + np.abs(rng.normal(0, 0.03, NCL)) + 0.06 * cen + 0.09 * (np.abs(cs) / XW) ** 3   # 가운데·양 끝은 조금 짧게
w0 = sp * rng.uniform(1.5, 1.9, NCL) * E('W0', 1.0)     # 뿌리에서는 서로 겹쳐 틈이 없고(틈이 네모나게 시작하지 않게), 내려가며 벌어진다
thin = np.clip(THIN + rng.normal(0, 0.12, NCL), 0.35, 0.9)   # 묶음마다 가늘어지는 정도를 다르게(빗살처럼 고르면 어색하다)
WISP = os.environ.get('STYLE') == 'wisp'   # 가는 가닥 시스루뱅(2026-12-05 사용자가 보낸 앞머리 사진): 뿌리 바로 아래부터 이마가 비치고, 굵기·길이·휘는 정도가 제각각인 가는 가닥
wt = rng.uniform(E('WT0', 0.005), E('WT1', 0.013), NCL)      # 가닥 반폭
amp = rng.normal(0, 0.012, NCL); ph = rng.uniform(0, 6.28, NCL)   # 살짝 휘는 정도
yendw = Y_END + np.abs(rng.normal(0, E('LVAR', 0.07), NCL)) + 0.05 * cen
# 양옆 가닥(2026-12-05 사용자: "머리카락이 양옆으로 늘어져서 이마 양쪽을 가린다"): 가운데만 비치고, 옆으로 갈수록 굵고(빈틈 없이) 길게, 바깥쪽으로 비스듬히 흘러 옆머리와 이어진다
sidef = np.clip((np.abs(cs) - E('SIDE_X', 0.2)) / (XW - E('SIDE_X', 0.2)), 0, 1)
wt = wt * (1 + E('SIDE_D', 0) * sidef ** 1.5); yendw = yendw - E('SIDE_L', 0) * np.clip((np.abs(cs) - E('SIDE_LX', 0.3)) / (XW - E('SIDE_LX', 0.3)), 0, 1) ** 1.5; dxs = dxs + cs * E('FAN', 0) * (0.3 + sidef) * (0 if E('SIDE_DROP', 0) else 1)   # 드리울 때는 면이 흐르므로 무늬는 흐르지 않는다(둘이 어긋나면 옆 가닥이 지워진다)
if DROP: yendw = np.where(np.abs(cs) > DX0, ybot(np.abs(cs)) + np.abs(rng.normal(0, 0.02, NCL)), yendw)   # 옆 가닥 끝은 고르게(양쪽이 비슷하게 내려오도록)
# NAT=1 (2026-12-05, 사용자 "앞머리가 붙인 것같이 보여서 자연스럽게"): 틈이 모두 같은 높이에서 같은 세모꼴로 벌어져 종이를 톱니로 오린 것처럼 보였다.
#   ① 틈이 벌어지기 시작하는 높이를 가닥마다 다르게 ② 가닥 2~3개가 끝에서 한 다발로 모이게(굵은 다발과 가는 가닥이 섞인다)
#   ③ 뿌리 폭이 줄어드는 빠르기를 가닥마다 다르게 ④ 끝을 뚝 자르지 않고 흐리게 ⑤ 더 휘게 ⑥ 사이사이에 아주 가는 잔머리
NAT = os.environ.get('NAT') == '1'; rn = np.random.default_rng(int(E('SEED2', 5)))
y0s = Y0 + rn.uniform(-2 * E('Y0VAR', 0.08), 0.06, NCL); rootp = rn.uniform(0.6, 1.8, NCL)   # 다듬는 면이 Y0 + 0.1까지라 틈 시작 높이는 그 위로 못 올린다
grp = np.cumsum(rn.random(NCL) < E('CLUMP_P', 0.5)); gc = np.array([cs[grp == g].mean() for g in grp]); pull = E('CLUMP', 0.75) * (sidef < 0.5)
amp2 = rn.normal(0, 0.02, NCL); NF = int(E('NF', 12)); fx = rn.uniform(-XW * 0.8, XW * 0.8, NF); fy = Y_END + rn.uniform(-0.03, 0.2, NF); fa = rn.normal(0, 0.03, NF); fp = rn.uniform(0, 6.28, NF)
def pattern_wisp(x, y):
    a = np.zeros_like(x)
    for i in range(NCL):
        y0i = y0s[i] if NAT else Y0
        t = np.clip((y0i - y) / (y0i - yendw[i]), 0, 1)
        if NAT:
            hw = sp * 0.75 * np.exp(-t / (E('ROOT', 0.15) * rootp[i])) + wt[i] * (1 - t ** 4)
            cx = cs[i] + dxs[i] * t ** 1.5 + (amp[i] + amp2[i]) * np.sin(t * 3.0 + ph[i]) * t + (gc[i] - cs[i]) * pull[i] * t ** 1.3
            tip = np.clip((y - yendw[i]) / E('TIP', 0.07), 0, 1) ** 0.7 if sidef[i] < 0.5 else (y > yendw[i])   # 끝을 흐리게(양옆 드리운 가닥은 그대로)
            a = np.maximum(a, np.clip((hw - np.abs(x - cx)) / FEA, 0, 1) * tip)
        else:
            hw = sp * 0.75 * np.exp(-t / E('ROOT', 0.15)) + wt[i] * (1 - t ** 4)     # 뿌리에서는 붙어 있다가 금방 가늘어진다
            cx = cs[i] + dxs[i] * t ** 1.5 + amp[i] * np.sin(t * 3.0 + ph[i]) * t
            a = np.maximum(a, np.clip((hw - np.abs(x - cx)) / FEA, 0, 1) * (y > yendw[i]))
    if NAT:
        for j in range(NF):   # 잔머리
            t = np.clip((Y0 - y) / (Y0 - fy[j]), 0, 1); cx = fx[j] + fa[j] * np.sin(t * 2.5 + fp[j]) * t
            a = np.maximum(a, E('FALPHA', 0.75) * np.clip((E('FW', 0.0035) - np.abs(x - cx)) / 0.002, 0, 1) * np.clip((y - fy[j]) / 0.05, 0, 1))
    edge = np.clip((np.abs(x) - (XW - 0.03)) / 0.03, 0, 1)
    if DROP: edge = edge * np.clip((y - ybot(np.abs(x)) - 0.01) / 0.08, 0, 1)    # 드리운 바깥 끝도 뭉툭하게 잘리지 않고 가늘게 끝난다
    a = np.maximum(a, edge)
    return np.where(y >= (Y0 + 0.2 if NAT else Y0), 1.0, a)
def pattern(x, y):
    a = np.zeros_like(x)
    for i in range(NCL):
        t = np.clip((Y0 - y) / (Y0 - yend[i]), 0, 1)
        hw = w0[i] / 2 * (1 - thin[i] * t ** 0.6) * (1 - t ** 5)
        cx = cs[i] + dxs[i] * t ** 1.6
        a = np.maximum(a, np.clip((hw - np.abs(x - cx)) / FEA, 0, 1) * (y > yend[i]))
    a = a * (1 - E('SHEER', 0) * np.clip((Y0 - y) / (Y0 - Y_END), 0, 1) ** 1.5)   # SHEER: 끝으로 갈수록 반투명하게(사진에서는 부드러운 겹으로만 그려져 비친다)
    a = np.maximum(a, np.clip((np.abs(x) - (XW - 0.03)) / 0.03, 0, 1))   # 앞머리 바깥(옆머리)은 파지 않는다
    return np.where(y >= Y0, 1.0, a)

d_ = os.path.dirname(SRC)
tex = Image.open(os.path.join(d_, h['tex'])).convert('RGBA'); W, H = tex.size
arr = np.array(tex).astype(float); mul = np.ones((H, W)); done = np.zeros((H, W), bool); solid = np.zeros((H, W), bool)
for f in I[bang]:
    t = UV[f] * [W, H]; t[:, 1] = H - t[:, 1]                     # 그림 줄은 위가 0
    x0, y0 = np.floor(t.min(0)).astype(int) - 1; x1, y1 = np.ceil(t.max(0)).astype(int) + 1
    xs, ys = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5)
    a, b, c = t; den = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
    if abs(den) < 1e-9: continue
    l1 = ((b[1] - c[1]) * (xs - c[0]) + (c[0] - b[0]) * (ys - c[1])) / den
    l2 = ((c[1] - a[1]) * (xs - c[0]) + (a[0] - c[0]) * (ys - c[1])) / den; l3 = 1 - l1 - l2
    ins = (l1 >= -0.02) & (l2 >= -0.02) & (l3 >= -0.02)             # 면 가장자리 한 칸 더(이음매가 비치지 않게)
    wx = l1 * PU[f[0], 0] + l2 * PU[f[1], 0] + l3 * PU[f[2], 0]; wy = l1 * P2[f[0], 1] + l2 * P2[f[1], 1] + l3 * P2[f[2], 1]   # x는 바깥으로 흐르기 전 자리
    pa = pattern_wisp(wx, wy) if WISP else pattern(wx, wy)
    yy = np.clip(np.arange(y0, y1 + 1), 0, H - 1); xx = np.clip(np.arange(x0, x1 + 1), 0, W - 1)
    ix = np.ix_(yy, xx); m_ = mul[ix]; dn = done[ix]
    m_[ins] = np.where(dn[ins], np.minimum(m_[ins], pa[ins]), pa[ins]); dn |= ins; mul[ix] = m_; done[ix] = dn
    if DROP: sd = solid[ix]; sd |= ins & (np.abs(wx) > DX0) & (wy < YS); solid[ix] = sd
# 다른 면이 같은 칸을 쓰면 그 면도 같이 파이므로 얼마나 겹치는지 알려 준다
oth = np.zeros((H, W), bool)
for f in I[~bang]:
    cu = UV[f].mean(0); oth[min(H - 1, int(H - cu[1] * H)), min(W - 1, int(cu[0] * W))] = True
try: print('carved texels', int((mul < 0.99).sum()), '| other faces whose centre sits on a carved texel', int((oth & (mul < 0.99)).sum()))
except BrokenPipeError: pass
arr[..., 3] *= mul
if DROP:   # 머리 그림은 가닥 끝(앞머리 면의 아래쪽)에서 원래 투명해진다. 드리운 옆 가닥은 끝까지 보여야 하므로 그 칸은 무늬 값을 그대로 알파로 쓰고,
    # 색이 비어 있던 칸은 같은 세로줄 위쪽의 머리 색을 내려 채운다(그림에서 세로가 결 방향)
    src = np.array(tex).astype(float); filled = src[..., :3].copy(); last = filled[0].copy(); ok0 = src[..., 3] > 200
    for r in range(H):
        last = np.where(ok0[r][:, None], src[r, :, :3], last); filled[r] = np.where(ok0[r][:, None], src[r, :, :3], last)
    arr[solid, :3] = filled[solid]; arr[solid, 3] = np.maximum(arr[solid, 3], 255 * mul[solid])
name = h['tex'].replace('.png', os.environ.get('TEXSUF', '_b') + '.png')   # TEXSUF: 다른 설정으로 팔 때 그림을 따로 저장
Image.fromarray(arr.clip(0, 255).astype(np.uint8), 'RGBA').save(os.path.join(os.path.dirname(DST) or '.', name))
h['tex'] = name; h['pos'] = P2.tolist()
json.dump(M, open(DST, 'w'))
try: print('saved', DST, name)
except BrokenPipeError: pass
