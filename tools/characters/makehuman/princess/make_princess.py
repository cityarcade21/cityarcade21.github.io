# 공주 캐릭터 만들기 2판 (2026-12-11 공주2 세션: "전반적으로 잘 다듬기"). 1판은 make_princess_v1.py(시안 v1~v4 그림을 다시 만들 때만)
# python3 make_princess.py <기본 몸 폴더> <출력폴더> <looks/이름.json>     → <출력>/princess.json + 그림 (scipy·PIL 필요)
# 1판과 다른 점: 드레스 격자를 촘촘하게 다시 짬(주름·목선 매끈) / 그림 2048·가장자리 흐림 처리 / 윗판 장식(가운데 판·금 단추·목선 금테·뾰족 허리띠)
#   장갑·두피를 삼각형 채우기 대신 점 값 보간으로 칠함(톱니·계단 없음) / 티아라를 금 줄 세공 + 보석 + 진주 입체로 / 구두(납작 새틴) 추가 / 눈썹 진하게
import json, os, subprocess, sys, colorsys
import numpy as np
from PIL import Image, ImageFilter
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter, maximum_filter
from scipy.spatial import cKDTree
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '../outfits'))
from garment import Body, vnormals, mesh_json, top_weights, grid_mesh

D, OUT, LOOKF = sys.argv[1:4]; os.makedirs(OUT, exist_ok=True)
L = dict(nk=3, hem=-7.7, rh=4.6, bell=2.2, fold=0.24, nf=13, puff=0.7, glove=0.55, C2=208, R2=110,
         gown=[255, 143, 192], bodice=[232, 71, 143], panel=[255, 226, 238], trim=[244, 190, 80],
         hair=[122, 74, 42], eye=[120, 78, 40], tiara=[250, 200, 84], gem=[255, 79, 163], bun=0, tiara_h=0.6,
         scalp=0.14, tiara_on='skull', tiara_off=0.1, shoes=1, brow=0.5, morph=1, makeup=1.0, head=1.0, feat=1.0, lowpoly=0, tex=2048)
L.update(json.load(open(LOOKF)))
sm = lambda x: (lambda u: u * u * (3 - 2 * u))(np.clip(x, 0, 1))
YW = 2.8; NK = L['nk']; HEM = L['hem']; NF = L['nf']
env = dict(os.environ, HEM=str(HEM), NK=str(NK), SLEEVE='1' if NK >= 3 else '0', FL='0.3', FLF='1.15', FOLD='0.0',
           HEMFOLLOW='0.1', PELM='0.7', TOPC='5.0', TOPS='5.0')
subprocess.run([sys.executable, os.path.join(H, '../outfits/cocktail.py'), D + '/base.json', OUT + '/gown_raw.json'], env=env, check=True, stdout=subprocess.DEVNULL)
B = json.load(open(D + '/base.json')); G = json.load(open(OUT + '/gown_raw.json')); bd = Body(B); g = G['meshes'][0]
P0 = np.array(g['pos'], float); F0 = np.array(g['idx']).reshape(-1, 3)
SI = np.array(g['skinIndex']).reshape(-1, 4); SW = np.array(g['skinWeight'], float).reshape(-1, 4)
WD0 = np.zeros((len(P0), bd.NB)); np.add.at(WD0, (np.arange(len(P0))[:, None], SI), SW)
C, R = 64, (52 if NK < 3 else 64); nb = R * (C + 1); YMAX = {0: 5.15, 2: 5.3}.get(NK, 6.9)

def resample(X, W, R2, C2):
    """격자 X[R][C](둘레로 닫힘)를 R2×C2로 매끈하게 다시 뽑는다(위치는 3차 곡선, 뼈 묶음은 직선 보간)"""
    R_, C_ = X.shape[:2]; uq = np.arange(C2) * C_ / C2; rq = np.linspace(0, R_ - 1, R2)
    Xc = CubicSpline(np.arange(C_ + 1), np.concatenate([X, X[:, :1]], 1), axis=1, bc_type='periodic')(uq)
    Xr = CubicSpline(np.arange(R_), Xc, axis=0)(rq)
    i0 = np.floor(uq).astype(int); fu = (uq - i0)[None, :, None]; Wc = W[:, i0 % C_] * (1 - fu) + W[:, (i0 + 1) % C_] * fu
    j0 = np.minimum(np.floor(rq).astype(int), R_ - 2); fr = (rq - j0)[:, None, None]
    return Xr, Wc[j0] * (1 - fr) + Wc[j0 + 1] * fr

# 1) 몸판: 촘촘한 격자로 다시 뽑고, 치마를 종 모양 + 허리에서 잡힌 큰 주름으로
C2, R2 = L['C2'], L['R2']
X, WB = resample(P0[:nb].reshape(R, C + 1, 3)[:, :C], WD0[:nb].reshape(R, C + 1, -1)[:, :C], R2, C2)
for _ in range(3): X[:3] = 0.5 * X[:3] + 0.25 * (np.roll(X[:3], 1, 1) + np.roll(X[:3], -1, 1))      # 목선을 둥글게
foldf = lambda th: (lambda a: 0.8 * np.sin(a) + 0.3 * np.sin(2 * a + 0.5) + 0.12 * np.sin(3 * a + 1.1))(NF * th + 0.7 + 0.9 * np.sin(3 * th + 1.3) + 0.5 * np.sin(5 * th + 0.4))
Pb = X.reshape(-1, 3); sk = Pb[:, 1] < YW
zc = Pb[Pb[:, 1] < HEM + 0.2][:, 2].mean()
x, z = Pb[sk, 0], Pb[sk, 2] - zc; r = np.hypot(x, z); th = np.arctan2(x, z)
t = np.clip((YW - Pb[sk, 1]) / (YW - HEM), 0, 1)
rw = np.percentile(r[t < 0.03], 50)
bellr = lambda t: rw + (L['rh'] - rw) * (1 - (1 - t) ** L['bell'])
famp = lambda t: L['fold'] * (0.16 + 0.84 * t ** 0.8) * sm(t / 0.05)                                   # 주름은 허리 바로 아래부터 잡히고 밑단에서 가장 깊다
rn = np.maximum(r, bellr(t)) + famp(t) * foldf(th)
Pb[sk, 0] = np.sin(th) * rn; Pb[sk, 2] = zc + np.cos(th) * rn
Pb[sk, 1] -= 0.10 * sm((t - 0.9) / 0.1) * (0.5 - 0.5 * foldf(th) / 1.2)                                 # 밑단: 주름 골은 조금 처지게
X = Pb.reshape(R2, C2, 3)
tt_ = np.zeros(R2 * C2); tt_[sk] = t; m_ = sm(tt_ / 0.2).reshape(R2, C2, 1)                             # 치마는 골반에만 묶는다(다리 따라 갈라지지 않게)
PW = np.zeros_like(WB); PW[..., bd.bn.index('pelvis')] = 1; WB = (1 - m_) * WB + m_ * PW
V = 0.02 + 0.86 * np.clip((YMAX - X[..., 1]) / (YMAX - HEM), 0, 1); V = np.where(X[..., 1] < HEM, 0.88, V)
pos, uv, F = grid_mesh(X, np.tile(np.arange(C2) / C2, (R2, 1)), V)
WD = np.concatenate([WB, WB[:, :1]], 1).reshape(-1, bd.NB)

# 2) 퍼프 소매: 캡 소매를 촘촘히 다시 뽑아 가운데를 부풀리고 잔주름, 끝에는 팔에 붙는 단
if NK >= 3:
    CS, RS = 28, 8; ns = RS * (CS + 1)
    for k_, sd in enumerate('lr'):
        s0 = nb + k_ * ns; Xs, Ws = resample(P0[s0:s0 + ns].reshape(RS, CS + 1, 3)[:, :CS], WD0[s0:s0 + ns].reshape(RS, CS + 1, -1)[:, :CS], 18, 56)
        b = bd.bone('upperarm_' + sd); h0 = np.array(b['head']); ax = np.array(b['tail']) - h0; ax /= np.linalg.norm(ax)
        q = Xs - h0; ta = q @ ax; rad = q - ta[..., None] * ax; u = np.linspace(0, 1, 18)[:, None]; ang = 2 * np.pi * np.arange(56)[None, :] / 56
        ow = np.array([1.0 if sd == 'l' else -1.0, 0.7, 0]); ow -= (ow @ ax) * ax; ow /= np.linalg.norm(ow)                 # 몸 바깥·위쪽(겨드랑이 쪽은 부풀리지 않는다: 몸판을 뚫고 뿔처럼 나옴)
        dw = sm(((rad / (np.linalg.norm(rad, axis=-1, keepdims=True) + 1e-9)) @ ow + 0.75) / 1.1)
        k = 1 + L['puff'] * np.sin(np.pi * u ** 0.85) ** 0.7 * (1 + 0.07 * np.sin(11 * ang)) * (0.12 + 0.88 * dw)
        k *= 1 - 0.45 * (1 - dw) * (1 - sm(u / 0.5))                                                    # 겨드랑이 쪽 시작 고리는 몸 안으로 숨긴다
        ta = ta + 0.10 * np.sin(np.pi * u) * L['puff']                                                  # 볼록한 곳이 살짝 아래로 처지게
        k = k * (1 - 0.1 * sm((u - 0.8) / 0.2))                                                         # 끝은 팔에 붙게 조인다
        Xs = h0 + ta[..., None] * ax + rad * k[..., None]
        cuff = [Xs[-1] + ax * d_ + rad[-1] / np.linalg.norm(rad[-1], axis=1)[:, None] * 0.012 for d_ in (0.0, 0.07, 0.14)]
        Xs = np.concatenate([Xs, np.array(cuff)]); Ws = np.concatenate([Ws, Ws[-1:], Ws[-1:], Ws[-1:]])
        vs = np.r_[np.linspace(0.92, 0.966, 18), 0.972, 0.978, 0.984]
        p_, u_, f_ = grid_mesh(Xs, np.tile(np.arange(56) / 56, (21, 1)), np.tile(vs[:, None], (1, 56)))
        F = np.concatenate([F, f_ + len(pos)]); pos = np.concatenate([pos, p_]); uv = np.concatenate([uv, u_]); WD = np.concatenate([WD, np.concatenate([Ws, Ws[:, :1]], 1).reshape(-1, bd.NB)])
PIPE = (X[0].copy(), WB[0].copy())
gm = mesh_json('gown', pos, uv, F, WD, bd.NB, 'gown.jpg', {'mat': {'roughness': 0.5, 'double': 1}}, nsmooth=2)

# 3) 드레스 그림(2048): u 0=등 가운데·0.5=앞 가운데, v는 높이(위 0.02 → 밑단 0.88), 소매 v 0.92~0.985. 가장자리는 모두 흐리게 섞는다
S = L['tex']; vw = 0.02 + 0.86 * (YMAX - YW) / (YMAX - HEM)
uu, vv = np.meshgrid((np.arange(S) + .5) / S, (np.arange(S) + .5) / S); AA = 1.2 / S
def lay(img, col, m): return img + (np.array(col, float) - img) * np.clip(m, 0, 1)[..., None]
edge = lambda d, w=AA: np.clip(0.5 - d / w / 2, 0, 1)                                                   # d<0 안쪽 1, d>0 바깥 0
gown = np.array(L['gown'], float); trim = np.array(L['trim'], float); panel = np.array(L['panel'], float); bodice = np.array(L['bodice'], float)
yy = YMAX - (vv - 0.02) / 0.86 * (YMAX - HEM); ts = np.clip((vv - vw) / (0.88 - vw), 0, 1); thp = np.pi + 2 * np.pi * uu; dp = np.abs(uu - 0.5)
rr_ = bellr(ts); cu = 1 / (2 * np.pi * rr_)                                                             # 길이 1이 u로 얼마인지(치마 둘레가 달라도 선 굵기가 같게)
img = np.zeros((S, S, 3)) + gown
ff = foldf(thp) / 1.2; img *= (1 + (0.13 * ff - 0.05) * (0.25 + 0.75 * ts))[..., None]                 # 주름 마루는 밝게, 골은 어둡게
img *= (0.9 + 0.1 * sm(ts / 0.25))[..., None]                                                            # 허리 쪽은 주름이 모여 조금 짙다
pwd = (0.22 + 1.25 * ts ** 1.15) * cu                                                                    # 앞 가운데 밝은 판(아래로 넓어짐)
pm = edge(dp - pwd); pim = np.zeros((S, S, 3)) + panel
pim *= (1 + 0.05 * ff * ts)[..., None]
gx = (uu - 0.5) / cu; gy = (yy - YW)                                                                     # 판 안 작은 금 마름모 무늬
dia = np.abs((gx / 0.42 + 0.5) % 1 - 0.5) + np.abs((gy / 0.62 + 0.5 * np.floor(gx / 0.42 + 0.5)) % 1 - 0.5)
pim = lay(pim, trim * 1.02, edge(dia - 0.075, 0.02) * 0.85 * edge(dp - pwd + 0.16 * cu, 0.03 * cu))
img = lay(img, pim, pm)
img = lay(img, trim, edge(np.abs(dp - pwd) - 0.055 * cu, 0.012 * cu))                                    # 판 가장자리 금선(굵기 일정)
img = lay(img, trim * 0.8, edge(np.abs(dp - pwd - 0.055 * cu) - 0.008 * cu, 0.006 * cu) * 0.5)
# 밑단: 금 물결선 + 흰 레이스
sc = 0.862 - 0.012 * np.abs(np.sin(uu * np.pi * 30))
img = lay(img, [255, 252, 250], edge(sc - vv, 0.0012)); img = lay(img, trim, edge(np.abs(vv - sc + 0.003) - 0.003, 0.0012))
img = lay(img, [226, 214, 224], edge(np.abs(vv - sc - 0.008 - 0.004 * np.abs(np.sin(uu * np.pi * 90))) - 0.0012, 0.001) * 0.7)
# 윗판
bm_ = edge(yy * 0 + vv - vw, 0.0012); bim = np.zeros((S, S, 3)) + bodice
bim *= (1 - 0.16 * sm((dp - 0.16) / 0.12) * (1 - sm((dp - 0.36) / 0.1) * 0.6))[..., None]                # 옆구리 쪽 조금 어둡게
cb = 1 / 8.4                                                                                             # 윗판 둘레(약 8.4)
for sx in (0.105, 0.39):                                                                                 # 세로 이음선(앞 2줄·뒤 2줄)
    bim = lay(bim, bodice * 0.78, edge(np.abs(dp - sx - 0.012 * (yy - YW)) - 0.0022, 0.0015) * 0.8)
sw = (0.26 + 0.2 * np.clip((yy - YW) / 2.6, 0, 1)) * cb                                                  # 가운데 판(위로 갈수록 넓음) + 금테 + 금 단추
bim = lay(bim, panel, edge(dp - sw, 0.002)); bim = lay(bim, trim, edge(np.abs(dp - sw) - 0.004, 0.0015))
for i_ in range(6): bim = lay(bim, trim * 0.92, edge(np.abs((yy - (3.3 + 0.42 * i_)) - 0.9 * np.abs(uu - 0.5) / cb * np.sign(sw - dp)) - 0.022, 0.012) * edge(dp - sw + 0.006, 0.002) * 0.9)   # 가운데 판 금실 엮음(V자 줄)
for yb_ in (3.25, 3.85, 4.45, 5.05): bim = lay(bim, trim, edge(np.hypot((uu - 0.5) / cb, yy - yb_) - 0.075, 0.02))
xb = np.where(uu < 0.5, uu, uu - 1) / cb                                                               # 뒤판 가운데: 어두운 띠 + 금 끈 엮음(코르셋) + 금테
bim = lay(bim, bodice * 0.8, edge(np.abs(xb) - 0.2, 0.02)); bim = lay(bim, trim, edge(np.abs(np.abs(xb) - 0.2) - 0.022, 0.012))
for sg_ in (1, -1): bim = lay(bim, trim, edge(np.abs((yy / 0.36 + sg_ * xb / 0.36) % 1 - 0.5) - 0.045, 0.03) * edge(np.abs(xb) - 0.19, 0.01) * 0.95)
phi = np.abs(2 * np.pi * (uu - 0.5)); ytop = 5.95 - 0.2 * np.exp(-(phi / 0.8) ** 2) - 0.15 * np.exp(-((np.pi - phi) / 0.8) ** 2) + 0.12 * np.sin(phi) ** 2
img = lay(img, bim, bm_)
ybl = YW - 0.42 * np.clip(1 - dp / (0.5 * cb), 0, 1)                                                     # 금 허리띠: 앞 가운데가 아래로 뾰족
img = lay(img, bodice, edge(ybl - yy, 0.01) * edge(vw - 0.003 - vv, 0.001)); img = lay(img, bim, edge(ybl - yy, 0.01) * edge(vv - vw + 0.004, 0.001) * (vv > vw - 0.01) * (dp < 0.5 * cb))
img = lay(img, bodice, edge(ybl - yy, 0.01) * (vv >= vw) * (dp < 0.5 * cb))
img = lay(img, trim, edge(np.abs(yy - ybl) - 0.085, 0.015)); img = lay(img, trim * 0.78, edge(np.abs(np.abs(yy - ybl) - 0.085) - 0.012, 0.01) * 0.5)
# 소매
sl = vv > 0.9; simg = np.zeros((S, S, 3)) + gown * 1.03; simg *= (1 + 0.07 * np.sin(11 * 2 * np.pi * uu))[..., None]
simg = lay(simg, [255, 252, 250], edge(0.971 - vv, 0.0012)); simg = lay(simg, trim, edge(np.abs(vv - 0.9735) - 0.0022, 0.001))
img = np.where(sl[..., None], simg, img); img = np.where(((vv > 0.885) & (vv < 0.905))[..., None], trim, img)   # 입체 금테가 쓰는 금색 자리
Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)[::-1]).save(OUT + '/gown.jpg', quality=92)        # 그림 줄은 아래가 v=0

# 4) 몸 그림(2048로 키움): 긴 장갑과 두피를 '점 값 → 삼각형 안 보간'으로 칠한다(경계가 삼각형 톱니가 되지 않게)
body = bd.mesh; bt = Image.open(os.path.join(D, body['tex'])).convert('RGB'); bt = bt.resize((2048, 2048), Image.LANCZOS); TS = 2048
ba = np.asarray(bt).astype(float)
if L['makeup']: g_ = ba.mean(2, keepdims=True); ba = np.clip((g_ + (ba - g_) * 1.12) * [1.02, 1.0, 0.985], 0, 255)   # 피부 톤을 조금 화사하게
buv = np.array(body['uv'], float); bpx = np.stack([buv[:, 0] * TS - .5, (1 - buv[:, 1]) * TS - .5], 1)
def raster(val):
    """점마다의 값 val을 몸 그림 좌표에 보간해 그린다(겹치면 큰 값)"""
    M = np.zeros((TS, TS)); Fs = bd.F[(val[bd.F] > 0).any(1)]
    for f in Fs:
        p = bpx[f]; x0, y0 = np.floor(p.min(0)).astype(int) - 1; x1, y1 = np.ceil(p.max(0)).astype(int) + 1
        x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, TS - 1), min(y1, TS - 1)
        if x1 < x0 or y1 < y0: continue
        gx_, gy_ = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1)); d = (p[1, 1] - p[2, 1]) * (p[0, 0] - p[2, 0]) + (p[2, 0] - p[1, 0]) * (p[0, 1] - p[2, 1])
        if abs(d) < 1e-9: continue
        a_ = ((p[1, 1] - p[2, 1]) * (gx_ - p[2, 0]) + (p[2, 0] - p[1, 0]) * (gy_ - p[2, 1])) / d; b_ = ((p[2, 1] - p[0, 1]) * (gx_ - p[2, 0]) + (p[0, 0] - p[2, 0]) * (gy_ - p[2, 1])) / d; c_ = 1 - a_ - b_
        e = 0.6 / max(np.sqrt(abs(d)), 1); ins = (a_ >= -e) & (b_ >= -e) & (c_ >= -e)
        v = np.clip(a_, 0, 1) * val[f[0]] + np.clip(b_, 0, 1) * val[f[1]] + np.clip(c_, 0, 1) * val[f[2]]
        sub = M[y0:y1 + 1, x0:x1 + 1]; sub[ins] = np.maximum(sub[ins], v[ins])
    return M
if L['glove'] < 1:
    gv = (bd.bonew(('lowerarm', 'hand', 'lowertwist', 'index', 'middle', 'pinky', 'ring', 'thumb')) > 0.5).astype(float)
    for sd in 'lr':
        b = bd.bone('upperarm_' + sd); h0 = np.array(b['head']); ax = np.array(b['tail']) - h0; ln = np.linalg.norm(ax)
        tt = (bd.P - h0) @ ax / ln / ln; gv = np.maximum(gv, (bd.bonew(('upperarm_' + sd, 'lowerarm_' + sd)) > 0.6) * np.clip((tt - L['glove']) / 0.12 + 0.5, 0, 1))
    GM = raster(gv); lum = gaussian_filter(ba.mean(2), 3); ref = gaussian_filter(lum, 40) + 1e-3
    sat = np.array([247, 245, 242.]) * np.clip(0.93 + 0.5 * (lum / ref - 1), 0.8, 1.04)[..., None]          # 흰 새틴(살 그림의 주름 음영은 조금 남김)
    al = sm((GM - 0.42) / 0.16); ba = ba + (sat - ba) * al[..., None]
    ba = ba + (np.array(L['trim'], float) - ba) * (sm((GM - 0.42) / 0.1) * (1 - sm((GM - 0.6) / 0.1)))[..., None] * 0.9   # 장갑 윗단 금테
if L.get('scalp'):   # 머리카락 밑 두피를 머리색으로(가닥 사이로 살이 비치지 않게). 이마 앞은 빼고, 경계는 부드럽게
    hp_ = np.array(next(m for m in B['meshes'] if m['name'] == 'hair')['pos'], float); dh, _ = cKDTree(hp_).query(bd.P)
    sv = np.clip(0.5 + (L['scalp'] - dh) / 0.16, 0, 1) * (bd.P[:, 1] > 7.0) * (1 - sm((bd.P[:, 2] - 0.2) / 0.3) * sm((7.94 - 0.55 * np.clip(np.abs(bd.P[:, 0]) / 0.8, 0, 1.3) ** 2.5 - 0.2 * sm((0.8 - bd.P[:, 2]) / 0.35) - bd.P[:, 1]) / 0.12))   # 이마선: 가운데가 높고 관자놀이로 둥글게 내려옴
    SM = gaussian_filter(raster(sv), 7); rng = np.random.default_rng(5)
    al = sm((SM - 0.26 + 0.05 * gaussian_filter(rng.standard_normal((TS, TS)), (1, 4)) * 4) / 0.4)   # 경계를 넓게 풀어 잔머리처럼
    hc_ = np.array(L['hair'], float) * (0.78 + 0.5 * gaussian_filter(rng.standard_normal((TS, TS)), (0.7, 4)))[..., None]
    ba = ba + (np.clip(hc_, 0, 255) - ba) * al[..., None]
if L['makeup']:   # 화장: 볼 홍조 + 눈두덩 옅은 색(모양은 안 바꾸고 그림만)
    ax_, y_, z_ = np.abs(bd.P[:, 0]), bd.P[:, 1], bd.P[:, 2]; hd_ = (bd.bonew(('head',)) > 0.5)
    bl = np.exp(-((ax_ - 0.45) / 0.17) ** 2 - ((y_ - 7.2) / 0.14) ** 2) * (z_ > 0.6) * hd_
    ba = ba + (np.array([238, 118, 124.]) - ba) * (gaussian_filter(raster(bl), 6) * 0.30 * L['makeup'])[..., None]
    es = np.exp(-((ax_ - 0.275) / 0.16) ** 2 - ((y_ - 7.625) / 0.05) ** 2) * (z_ > 0.9) * hd_ * (y_ > 7.57)
    ba = ba + (np.array([176, 104, 110.]) - ba) * (gaussian_filter(raster(es), 3) * 0.38 * L['makeup'])[..., None]
Image.fromarray(np.clip(ba, 0, 255).astype(np.uint8)).save(OUT + '/p_body.jpg', quality=92); body['tex'] = 'p_body.jpg'

# 5) 머리: 갈색으로 물들임. 눈동자 갈색, 눈썹은 머리색으로 굵고 진하게
hm = next(m for m in B['meshes'] if m['name'] == 'hair'); hi = Image.open(os.path.join(D, hm['tex'])).convert('RGBA'); a = np.asarray(hi).astype(float)
lum = a[..., :3].mean(2, keepdims=True); mk_ = a[..., 3] > 128; lo_, hi_ = np.percentile(lum[mk_], 5), np.percentile(lum[mk_], 95)
a[..., :3] = np.clip((0.55 + 0.75 * np.clip((lum - lo_) / max(hi_ - lo_, 1), 0, 1)) * np.array(L['hair']), 0, 255)
Image.fromarray(a.astype(np.uint8)).save(OUT + '/p_hair.png'); hm['tex'] = 'p_hair.png'
HP = np.array(hm['pos'], float); extra = []
if L.get('eye'):
    em = next(m for m in B['meshes'] if m['name'] == 'eyes'); ei = Image.open(os.path.join(D, em['tex'])).convert('RGBA'); hsv = np.asarray(ei.convert('RGB').convert('HSV')).astype(float)
    th_, ts_, _ = colorsys.rgb_to_hsv(*[c / 255 for c in L['eye']]); k_ = (hsv[..., 1] > 60) & (hsv[..., 0] > 70) & (hsv[..., 0] < 190)
    hsv[..., 0] = np.where(k_, th_ * 255, hsv[..., 0]); hsv[..., 1] = np.where(k_, np.clip(hsv[..., 1] * ts_ / 0.5, 0, 255), hsv[..., 1]); hsv[..., 2] = np.where(k_, hsv[..., 2] * L.get('eye_v', 0.9), hsv[..., 2])
    e2 = Image.fromarray(hsv.astype(np.uint8), 'HSV').convert('RGBA'); e2.putalpha(ei.getchannel('A')); e2.save(OUT + '/p_eyes.png'); em['tex'] = 'p_eyes.png'
bm = next((m for m in B['meshes'] if m['name'] == 'brows'), None)
if bm:
    bi = Image.open(os.path.join(D, bm['tex'])).convert('RGBA'); bi = np.asarray(bi.resize((bi.width * 4, bi.height * 4), Image.LANCZOS)).astype(float)
    al = bi[..., 3] / 255
    if L['brow'] > 0: al = np.clip(gaussian_filter(maximum_filter(al, size=int(9 * L['brow'])), 2.2) * 1.5 + al * 0.5, 0, 1)   # 가는 털 사이를 메워 굵게
    bi[..., :3] = np.array(L['hair']) * 0.55; bi[..., 3] = al * 255 * 0.85
    Image.fromarray(bi.astype(np.uint8)).save(OUT + '/p_brows.png'); bm['tex'] = 'p_brows.png'
lm = next((m for m in B['meshes'] if m['name'] == 'lashes'), None)
if lm and L['makeup']:   # 속눈썹 진하고 굵게
    li = Image.open(os.path.join(D, lm['tex'])).convert('RGBA'); li = np.asarray(li.resize((li.width * 2, li.height * 2), Image.LANCZOS)).astype(float)
    li[..., 3] = np.clip(maximum_filter(li[..., 3], size=3) * 1.7, 0, 255); li[..., :3] = [38, 25, 20]
    Image.fromarray(li.astype(np.uint8)).save(OUT + '/p_lashes.png'); lm['tex'] = 'p_lashes.png'
hm['mat'] = {'roughness': 0.8}   # 옆머리 흰 얼룩(빛 반사) 줄이기
def ell(c, rad, nu=14, nv=9, uvc=(0.5, 0.5)):
    if L['lowpoly']: nu, nv = 6, 4
    u = np.linspace(0, 2 * np.pi, nu + 1); v = np.linspace(0, np.pi, nv + 1); uu_, vv_ = np.meshgrid(u, v)
    p = np.stack([np.sin(vv_) * np.sin(uu_), np.cos(vv_), np.sin(vv_) * np.cos(uu_)], -1) * rad + c; f = []
    for j in range(nv):
        for i in range(nu):
            a_ = j * (nu + 1) + i; f += [[a_, a_ + nu + 1, a_ + 1], [a_ + 1, a_ + nu + 1, a_ + nu + 2]]
    return p.reshape(-1, 3), np.tile(uvc, (len(p.reshape(-1, 3)), 1)), np.array(f)
def tube(path, nrm, r1, r2, uvc, sides=8, capk=0.35):
    """줄(path)을 따라 타원 단면(반지름 r1 = 바깥 방향, r2 = 그 수직) 관을 만든다. 끝은 오므린다"""
    if L['lowpoly']: sides = 4; ii = np.unique(np.r_[np.arange(0, len(path), 3), len(path) - 1]); path = np.asarray(path)[ii]; nrm = np.asarray(nrm)[ii]
    path = np.asarray(path, float); tg = np.gradient(path, axis=0); tg /= np.linalg.norm(tg, axis=1)[:, None]
    e1 = nrm - (nrm * tg).sum(1)[:, None] * tg; e1 /= np.linalg.norm(e1, axis=1)[:, None]; e2 = np.cross(tg, e1)
    k = 2 * np.pi * np.arange(sides) / sides; n = len(path); cap = np.ones(n); cap[0] = cap[-1] = capk
    p = path[:, None] + (r1 * np.cos(k))[None, :, None] * e1[:, None] * cap[:, None, None] + (r2 * np.sin(k))[None, :, None] * e2[:, None] * cap[:, None, None]; f = []
    for i in range(n - 1):
        for j in range(sides):
            a_, b_ = i * sides + j, i * sides + (j + 1) % sides; f += [[a_, a_ + sides, b_], [b_, a_ + sides, b_ + sides]]
    return p.reshape(-1, 3), np.tile(uvc, (n * sides, 1)), np.array(f)
def join(parts):
    P_, U_, F_ = [], [], []; n = 0
    for p, u, f in parts: P_.append(p); U_.append(u); F_.append(f + n); n += len(p)
    return np.concatenate(P_), np.concatenate(U_), np.concatenate(F_)
def bone_w(n, name='head'):
    W = np.zeros((n, bd.NB)); W[:, bd.bn.index(name)] = 1; return W
if L['bun']:
    top = HP[:, 1].max(); p, uv_, f = ell(np.array([0, top - 0.02, -0.42]), np.array([0.46, 0.38, 0.46]), 20, 12); uv_ = np.random.default_rng(1).random((len(p), 2))
    st = np.zeros((64, 256, 3)) + np.array(L['hair']) * 0.95; Image.fromarray(st.astype(np.uint8)).save(OUT + '/bun.jpg')
    extra.append(mesh_json('bun', p, uv_, f, bone_w(len(p)), bd.NB, 'bun.jpg'))

# 목선 금테(입체 줄): 드레스 맨 윗줄을 따라 한 바퀴
pq = PIPE[0].copy()
for _ in range(12): pq = 0.5 * pq + 0.25 * (np.roll(pq, 1, 0) + np.roll(pq, -1, 0))   # 줄을 고르게(울퉁불퉁 없앰)
pp = np.concatenate([pq, pq[:1]]); cen_ = pp.mean(0); nr_ = pp - cen_; nr_[:, 1] = 0; nr_ /= np.linalg.norm(nr_, axis=1)[:, None]
p, uv_, f = tube(pp + nr_ * 0.01, nr_, 0.035, 0.05, (0.5, 0.895), 8, 1.0); wp = np.concatenate([PIPE[1], PIPE[1][:1]])
if L['lowpoly']: wp = wp[np.unique(np.r_[np.arange(0, len(wp), 3), len(wp) - 1])]
extra.append(mesh_json('piping', p, uv_, f, np.repeat(wp, len(p) // len(wp), 0), bd.NB, 'gown.jpg', {'mat': {'roughness': 0.35, 'double': 1}}, nsmooth=1))

# 6) 티아라: 금 줄 세공(밑 띠 + 뾰족 아치 5개 + 속 아치) + 보석 + 봉우리 진주. 판 한 겹이 아니라 모두 입체
if L['tiara_h'] > 0:
    hcz = 0.1; n = 85; ph = np.radians(np.linspace(-80, 80, n)); skull = L.get('tiara_on', 'hair') != 'hair'
    TP_ = bd.P[bd.P[:, 1] > 7.6] if skull else HP; yb0 = (bd.P[:, 1].max() - 0.2) if skull else (HP[:, 1].max() - 0.33)
    hx, hz = TP_[:, 0], TP_[:, 2] - hcz; ha = np.arctan2(hx, hz); hr = np.hypot(hx, hz); ybf = lambda a_: yb0 - 0.27 * (1 - np.cos(a_)); RRt = []
    for a_ in ph:
        band = (np.abs(TP_[:, 1] - ybf(a_)) < 0.12) & (np.abs((ha - a_ + np.pi) % (2 * np.pi) - np.pi) < 0.2); RRt.append(hr[band].max() if band.any() else 0.75)
    RRt = np.convolve(np.pad(RRt, 6, mode='edge'), np.ones(13) / 13, 'valid') + L.get('tiara_off', 0.03) * (1 - 0.65 * (ph / ph[-1]) ** 2)   # 옆으로 갈수록 머리에 붙인다
    def TS_(a_, h):     # 머리 둘레 각도 a_, 띠에서의 높이 h → 자리와 바깥 방향
        a_ = np.asarray(a_, float); h = np.asarray(h, float) + 0 * a_; rr = np.interp(a_, ph, RRt) - 0.13 * h; nr = np.stack([np.sin(a_), 0 * a_, np.cos(a_)], -1)
        return np.stack([np.sin(a_) * rr, ybf(a_) + h, hcz + np.cos(a_) * rr], -1), nr
    GOLD, GEM, PRL = (1 / 6, .5), (.5, .5), (5 / 6, .5); TH = L['tiara_h']; parts = []
    aa = np.radians(np.linspace(-82, 82, 70)); p_, n_ = TS_(aa, 0.0); parts.append(tube(p_, n_, 0.03, 0.055, GOLD))                    # 밑 띠
    aa = np.radians(np.linspace(-76, 76, 60)); p_, n_ = TS_(aa, 0.115); parts.append(tube(p_, n_, 0.017, 0.017, GOLD, 6))               # 윗 가는 줄
    cen = np.radians(np.array([-54, -27, 0, 27, 54.])); hts = TH * np.array([0.52, 0.72, 1.0, 0.72, 0.52]); w = np.radians(16.5); tau = np.linspace(0, 1, 16)
    for ai, Hh in zip(cen, hts):
        for sc_, r_ in ((1.0, 0.021), (0.55, 0.015)):                                                                                   # 바깥 아치 + 속 아치
            for sg in (-1, 1):
                p_, n_ = TS_(ai + sg * w * sc_ * (1 - tau ** 1.9), 0.05 + (Hh * sc_ - 0.05) * tau ** 0.8); parts.append(tube(p_, n_, r_, r_, GOLD, 6))
        p_, n_ = TS_(ai, Hh + 0.035); parts.append(ell(p_ + n_ * 0.0, 0.05 if Hh == hts.max() else 0.04, 10, 7, PRL))                  # 봉우리 진주
        big = Hh == hts.max(); p_, n_ = TS_(ai, Hh * (0.3 if big else 0.27)); gr = np.array([0.062, 0.095, 0.05]) if big else np.array([0.04, 0.052, 0.035])
        pe, ue, fe = ell(np.zeros(3), gr, 10, 7, GEM); ca, sa = np.cos(ai), np.sin(ai); pe = pe @ np.array([[ca, 0, -sa], [0, 1, 0], [sa, 0, ca]]) + p_ + n_ * 0.02; parts.append((pe, ue, fe))
    for am in (cen[:-1] + cen[1:]) / 2:                                                                                                 # 아치 사이 작은 진주
        p_, n_ = TS_(am, 0.135); parts.append(ell(p_, 0.03, 8, 6, PRL))
    p, uv_, f = join(parts); t_ = np.zeros((16, 48, 3)); t_[:, :16] = L['tiara']; t_[:, 16:32] = L['gem']; t_[:, 32:] = [250, 246, 240]
    Image.fromarray(t_.astype(np.uint8)).save(OUT + '/tiara.png')
    extra.append(mesh_json('tiara', p, uv_, f, bone_w(len(p)), bd.NB, 'tiara.png', {'mat': {'roughness': 0.28, 'metalness': 0.25, 'emissive': 0x1c1304, 'double': 1}}))

# 7) 구두: 발 모양을 재서 납작한 새틴 구두(코는 덮고 발등은 트임) + 코 장식
if L['shoes']:
    parts = []; Ws = []
    for sd, sg in (('l', 1), ('r', -1)):
        ft = bd.P[(bd.bonew(('foot_' + sd, 'ball_' + sd)) > 0.5) & (bd.P[:, 1] < -7.3)]; z0, z1 = ft[:, 2].min() - 0.03, ft[:, 2].max() + 0.05; yb_ = ft[:, 1].min() - 0.035
        ss = np.linspace(0, 1, 26); k = 2 * np.pi * np.arange(16) / 16; rings = []
        for s in ss:
            zc_ = z0 + (z1 - z0) * np.clip(s, 0.04, 0.96); q = ft[np.abs(ft[:, 2] - zc_) < 0.12]
            xa, xb, yt = q[:, 0].min() - 0.04, q[:, 0].max() + 0.04, q[:, 1].max() + 0.035
            hc = 0.62 * (1 - sm((s - 0.05) / 0.2)) + 0.27 + 0.6 * sm((s - 0.52) / 0.2)                  # 뒤꿈치는 높게, 가운데는 낮게(발등 트임), 코는 다 덮음
            yt = min(yt, yb_ + hc); e_ = np.sqrt(np.clip(1 - (2 * s - 1) ** 6, 0, 1)) * 0.75 + 0.25       # 앞뒤 끝은 둥글게 오므림
            cx, cy, rx, ry = (xa + xb) / 2, (yb_ + yt) / 2, (xb - xa) / 2 * e_, (yt - yb_) / 2 * (0.5 + 0.5 * e_)
            sq = lambda v: np.sign(v) * np.abs(v) ** 0.7                                                # 모서리 둥근 네모 단면
            rings.append(np.stack([cx + rx * sq(np.cos(k)), cy + ry * sq(np.sin(k)) - (1 - e_) * 0.0, np.full(16, z0 + (z1 - z0) * s)], 1))
        Xs = np.array(rings); p_, u_, f_ = grid_mesh(Xs, np.full((26, 16), 0.25), np.full((26, 16), 0.5)); parts.append((p_, u_, f_))
        for e_i in (0, -1): parts.append((np.array([Xs[e_i].mean(0)] + list(Xs[e_i])), np.full((17, 2), [0.25, 0.5]), np.array([[0, 1 + j, 1 + (j + 1) % 16] for j in range(16)])))
        zt = z0 + (z1 - z0) * 0.80; q = ft[np.abs(ft[:, 2] - zt) < 0.12]; parts.append(ell(np.array([q[:, 0].mean(), q[:, 1].max() + 0.06, zt]), np.array([0.13, 0.05, 0.08]), 10, 6, (0.75, 0.5)))   # 코 금 장식
        zb = bd.bone('ball_' + sd)['head'][2]
        for p_ in parts[-4:]:
            wb = sm((p_[0][:, 2] - zb + 0.15) / 0.3); W_ = np.zeros((len(p_[0]), bd.NB)); W_[:, bd.bn.index('foot_' + sd)] = 1 - wb; W_[:, bd.bn.index('ball_' + sd)] = wb; Ws.append(W_)
    p, uv_, f = join(parts); t_ = np.zeros((16, 32, 3)); t_[:, :16] = np.array(L['bodice']) * 0.96; t_[:, 16:] = L['trim']; Image.fromarray(t_.astype(np.uint8)).save(OUT + '/shoes.png')
    extra.append(mesh_json('shoes', p, uv_, f, np.concatenate(Ws), bd.NB, 'shoes.png', {'mat': {'roughness': 0.38, 'double': 1}}, nsmooth=1))

# 8) 합치기: 드레스에 가려진 몸 면을 지우고 한 파일로
kill = set(); hd = [] if os.environ.get('KEEPBODY') else G.get('hide', [])   # KEEPBODY=1: 몸을 지우지 않음(마네킹 확인용)
for i in range(0, len(hd), 2): kill.update(range(hd[i], hd[i] + hd[i + 1]))
idx = body['idx']; body['idx'] = [v for t_i in range(len(idx) // 3) if t_i not in kill for v in idx[3 * t_i:3 * t_i + 3]]
if L['lowpoly']:   # 게임용: 드레스 격자가 성겨 어깨 위 피부가 윗판을 뚫고 나옴 → 어깨 둘레 피부를 드레스 안쪽으로 넣음(2026-12-11 공주3)
    gp = np.array(gm['pos'], float); gn = vnormals(gp, np.array(gm['idx']).reshape(-1, 3)); bp = np.array(body['pos'], float)
    dd, ii = cKDTree(gp).query(bp); out_ = ((bp - gp[ii]) * gn[ii]).sum(1)
    sel = (dd < 0.2) & (out_ > -0.03) & (bp[:, 1] > 4.6) & (np.abs(bp[:, 0]) > 0.75)
    bp[sel] = gp[ii[sel]] - gn[ii[sel]] * 0.04; body['pos'] = np.round(bp, 4).tolist(); print('tuck', int(sel.sum()))
B['meshes'] = [m for m in B['meshes'] if m['name'] not in ('slippers', 'earrings')] + [gm] + extra
for m in B['meshes']:
    if not L['morph']: m.pop('morph', None)
    s = os.path.join(D, m['tex']); d = os.path.join(OUT, m['tex'])
    if os.path.exists(s) and not os.path.lexists(d): os.symlink(os.path.abspath(s), d)
if L['feat'] != 1:   # 눈·코·입 크기: 얼굴 앞면 가운데(높이 7.25) 둘레를 가운데 쪽으로 모은다. 얼굴 윤곽·머리 크기는 그대로(2026-12-11 사용자: "눈코입 크기도 살짝만 줄이기")
    for m in B['meshes']:
        if m['name'] not in ('body', 'eyes', 'brows', 'lashes', 'teeth', 'tongue'): continue
        P_ = np.array(m['pos'], float); r_ = np.hypot(P_[:, 0] / 0.7, (P_[:, 1] - 7.25) / 0.85)
        f_ = (1 - sm((r_ - 0.65) / 0.35)) * sm((P_[:, 2] - 0.55) / 0.3) * (P_[:, 1] > 6.3)
        P_[:, 0] *= 1 - (1 - L['feat']) * f_; P_[:, 1] = 7.25 + (P_[:, 1] - 7.25) * (1 - (1 - L['feat']) * f_); m['pos'] = np.round(P_, 4).tolist()
if L['head'] != 1:   # 머리 크기: 머리뼈에 묶인 만큼만 목 위 기준점에서 줄인다(목은 자연스럽게 이어짐)
    hi_ = bd.bn.index('head'); piv = np.array(bd.bone('head')['head'], float)
    for m in B['meshes']:
        P_ = np.array(m['pos'], float); si = np.array(m['skinIndex']).reshape(-1, 4); sw = np.array(m['skinWeight'], float).reshape(-1, 4)
        k_ = 1 - (1 - L['head']) * (sw * (si == hi_)).sum(1); m['pos'] = np.round(piv + (P_ - piv) * k_[:, None], 4).tolist()
        for mo in m.get('morph', {}).values(): mo['d'] = np.round(np.array(mo['d'], float).reshape(-1, 3) * k_[np.array(mo['i'], int)][:, None], 4).ravel().tolist()
json.dump(B, open(OUT + '/princess.json', 'w'), separators=(',', ':')); os.remove(OUT + '/gown_raw.json')
print('princess', os.path.basename(LOOKF), {m['name']: len(m['idx']) // 3 for m in B['meshes']})
# 주름 펴기(2026-12-14 배스얼굴개선1, 사용자 선택 C): 감독판 콘크리트 방 조명에서 팔자·입가 골이 주름처럼 보여 모양·피부 그림을 편다.
# 게임 베스(chars/bess/)는 0.409에서 따로 폈으므로 게임용으로 다시 만들 때 두 번 펴지 않으려면 NOWRINKLE=1
if os.environ.get('NOWRINKLE') != '1':
    import subprocess
    NL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'nasolabial.py')
    subprocess.run([sys.executable, NL, OUT + '/princess.json', OUT + '/princess.json', '1.0', '16', '75'], check=True)
    subprocess.run([sys.executable, NL, 'tex', OUT + '/p_body.jpg', OUT + '/p_body.jpg', '1', '90', '3', '26', '86'], check=True)
    # 안어색 다듬기(같은 날 사용자 요청 "안어색개선", 3회): 입꼬리 아래 그늘·아랫입술 밑 골·턱선 윤곽 펴기, 아래 속눈썹 짧게, 눈 밑 다크서클
    BF = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'bess_face.py'); J, BJ = OUT + '/princess.json', OUT + '/p_body.jpg'
    subprocess.run([sys.executable, BF, 'smooth', J, J, '0.9', '0.9', '0.8', '14'], check=True)
    subprocess.run([sys.executable, BF, 'tex2', BJ, BJ, '1', '1', '3', '22'], check=True)
    subprocess.run([sys.executable, BF, 'lowlash', J, J, '0.45'], check=True)
    subprocess.run([sys.executable, BF, 'undereye', BJ, BJ, '0.9'], check=True)
    # 윗니·귀(2026-12-14 배스얼굴2, 사용자 선택 "윗니 C 더 가늘게 / 귀 A + 머리카락 밖으로 나오게"):
    # 이 = 하얗게(그늘 25%만 남김, 살짝 따뜻하게) + 법선 앞으로(입 안에서 회색으로 찍히던 것) + 윗니 위로 0.06·아랫니 아래로 0.012(흰 띠 가늘게).
    #   그림은 p_teeth.jpg로 따로 저장(teeth.jpg는 케이 이 그림 room1009/outfits/teeth.jpg로 가는 바로가기라 덮어쓰지 않음)
    # 귀 = 귀 면의 두피 칠(머리카락 색)을 살색으로(귀가 머리카락 밖으로 나옴) + 뾰족한 위 끝 둥글게
    subprocess.run([sys.executable, BF, 'teeth2', J, J, OUT + '/teeth.jpg', OUT + '/p_teeth.jpg', '250', '.25', '.3', '.85', '.06', '0', '.012'], check=True)
    subprocess.run([sys.executable, BF, 'earskin', J, BJ, BJ, '0.005'], check=True)
    subprocess.run([sys.executable, BF, 'ear', J, J, '1.0', '1.0', '0'], check=True)
