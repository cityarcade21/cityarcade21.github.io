# 카리나 색조 화장: 몸 그림에 볼 홍조·눈두덩(버건디)·고양이 아이라인·빨간 입술을 칠한다(모양은 그대로)
# python3 makeup_k.py <폴더(base.json)> [세기=1]   → 폴더의 body 그림을 k_body.jpg로 바꿔 저장(다시 돌리면 화장 전 그림 body.jpg에서 새로 칠함)
# HAIRLINE=이마 가운데 머리선 높이(눈 위 몇, 예 0.58): 그 위 이마를 머리색으로 둥글게 칠해 머리선을 매끈하게(가닥 판 사이 틈·계단 가림)
# 환경값(화장 후보용): LIDC·LIPC·BLUSHC='r,g,b' 색, LIDK·LINEK·LIPK·BLUSHK 세기 배수
import json, os, sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
sys.dont_write_bytecode=True; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../outfits'))
from garment import Body
D = sys.argv[1]; K = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
B = json.load(open(D + '/base.json')); bd = Body(B); body = next(m for m in B['meshes'] if m['name'] == 'body')
if body['tex'] == 'k_body.jpg': body['tex'] = 'body.jpg'
EV = lambda k, d: float(os.environ.get(k) or d); EC = lambda k, d: [float(v) for v in os.environ[k].split(',')] if os.environ.get(k) else d
mm = {m['name']: np.array(m['pos'], float).reshape(-1, 3) for m in B['meshes'] if m['name'] in ('eyes',)}
E = mm['eyes']; er = E[E[:, 0] > 0]; ex = np.abs(er[:, 0]).mean(); ey = er[:, 1].mean(); ez = er[:, 2].max(); erad = (er[:, 1].max() - er[:, 1].min()) / 2
_c = bd.P[(np.abs(bd.P[:, 0]) < 0.04) & (bd.bonew(('head',)) > 0.5) & (bd.P[:, 2] > ez - 0.6)]
_n = _c[(_c[:, 1] < ey) & (_c[:, 1] > ey - 0.7)]; ny = _n[np.argmax(_n[:, 2]), 1]
_m = _c[(_c[:, 1] < ny - 0.12) & (_c[:, 1] > ny - 0.5)]; _i = np.argmax(_m[:, 2]); my = _m[_i, 1] - 0.03; mz = _m[_i, 2]
TS = 2048; bt = Image.open(os.path.join(D, body['tex'])).convert('RGB').resize((TS, TS), Image.LANCZOS); ba = np.asarray(bt).astype(float)
uv = np.array(body['uv'], float); px = np.stack([uv[:, 0] * TS - .5, (1 - uv[:, 1]) * TS - .5], 1)
def raster(val):
    M = np.zeros((TS, TS))
    for f in bd.F[(val[bd.F] > 1e-3).any(1)]:
        p = px[f]; x0, y0 = np.maximum(np.floor(p.min(0)).astype(int) - 1, 0); x1, y1 = np.minimum(np.ceil(p.max(0)).astype(int) + 1, TS - 1)
        if x1 < x0 or y1 < y0: continue
        gx, gy = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1)); d = (p[1, 1] - p[2, 1]) * (p[0, 0] - p[2, 0]) + (p[2, 0] - p[1, 0]) * (p[0, 1] - p[2, 1])
        if abs(d) < 1e-9: continue
        a = ((p[1, 1] - p[2, 1]) * (gx - p[2, 0]) + (p[2, 0] - p[1, 0]) * (gy - p[2, 1])) / d; b = ((p[2, 1] - p[0, 1]) * (gx - p[2, 0]) + (p[0, 0] - p[2, 0]) * (gy - p[2, 1])) / d; c = 1 - a - b
        e = 0.6 / max(np.sqrt(abs(d)), 1); ins = (a >= -e) & (b >= -e) & (c >= -e)
        v = np.clip(a, 0, 1) * val[f[0]] + np.clip(b, 0, 1) * val[f[1]] + np.clip(c, 0, 1) * val[f[2]]
        s = M[y0:y1 + 1, x0:x1 + 1]; s[ins] = np.maximum(s[ins], v[ins])
    return M
def paint(val, col, a, blur):
    global ba; m = gaussian_filter(raster(val), blur) * a * K; ba = ba + (np.array(col, float) - ba) * np.clip(m, 0, 1)[..., None]
P = bd.P; ax, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; front = (z > ez - 0.35) * (bd.bonew(('head',)) > 0.5)
g = lambda v, c, s: np.exp(-((v - c) / s) ** 2)
# 피부 조금 맑게
gr = ba.mean(2, keepdims=True); ba = np.clip((gr + (ba - gr) * 1.08) * [1.02, 1.0, 0.99] + 4, 0, 255)
# 볼 홍조(광대 위, 바깥으로 비스듬히)
paint(g(ax, ex + 0.14, 0.16) * g(y, ey - 0.42, 0.15) * front, EC('BLUSHC', [232, 112, 118]), 0.32 * EV('BLUSHK', 1), 6)
# 속눈썹 메시로 윗눈꺼풀 선 찾기(눈마다 x에 따른 선 높이)
LS = np.array(next(m for m in B['meshes'] if m['name'] == 'lashes')['pos'], float).reshape(-1, 3); LS = LS[LS[:, 0] > 0]
up = LS[LS[:, 1] > ey]; xs = np.linspace(up[:, 0].min(), up[:, 0].max(), 24)
ly = np.array([up[np.abs(up[:, 0] - x) < 0.02, 1].min() if (np.abs(up[:, 0] - x) < 0.02).any() else np.nan for x in xs]); ok = ~np.isnan(ly); xs, ly = xs[ok], ly[ok]
x_in, x_out = xs.min(), xs.max(); lidy = lambda u: np.interp(u, xs, ly)
ln = lidy(ax); t = (ax - x_in) / (x_out - x_in)
# 눈두덩: 버건디, 속눈썹 선 바로 위에서 위로 옅어지고 눈꼬리 쪽 진하게
lid = (t > -0.1) * (t < 1.25) * np.clip((y - ln + 0.005) / 0.01, 0, 1) * g(y, ln + 0.02, 0.06) * front * (0.55 + 0.6 * np.clip(t, 0, 1))
paint(lid, EC('LIDC', [140, 42, 58]), 0.6 * EV('LIDK', 1), 2)
# 고양이 아이라인: 속눈썹 선을 따라 + 눈꼬리 밖으로 위로 빠지는 꼬리
wy = np.where(t > 1, lidy(x_out) + (ax - x_out) * 0.55, ln)
liner = g(y, wy + 0.004, 0.011) * (t > 0.05) * (t < 1.0 + 0.06 / (x_out - x_in)) * front * np.clip((1.0 + 0.06 / (x_out - x_in) - t) * 8, 0, 1)
paint(liner, [14, 8, 10], min(0.95 * EV('LINEK', 1), 1 / max(K, .01)), 0.8)
# 입술: 원래 입술 색이 있는 곳만 빨강으로(모양 그대로)
zone = g(ax, 0, 0.16) * g(y, my, 0.07) * (z > mz - 0.08) * front
ZM = gaussian_filter(raster(zone), 2); sk = gaussian_filter(ba, (25, 25, 0)); red = np.clip(((ba[..., 0] - ba[..., 2]) - (sk[..., 0] - sk[..., 2])) / 25, 0, 1)
ba = ba + (np.array(EC('LIPC', [176, 20, 42.])) - ba) * np.clip(ZM * gaussian_filter(red, 1.2) * 1.1 * K * EV('LIPK', 1), 0, 0.9)[..., None]
# 두피: 머리카락 바로 밑 살을 머리색으로(이마선 위 밝은 틈 없애기)
from scipy.spatial import cKDTree
HP = np.array(next(m for m in B['meshes'] if m['name'] == 'hair')['pos'], float).reshape(-1, 3); dh, _ = cKDTree(HP).query(P)
paint(np.clip((0.1 - dh) / 0.04, 0, 1) * (y > ey + 0.3) * ((z < ez - 0.25) | (y > ey + 0.95)), [22, 18, 20], 1.0 / max(K, .01), 3)
if os.path.islink(D + '/k_body.jpg'): os.remove(D + '/k_body.jpg')
HL = EV('HAIRLINE', 0)
if HL: paint(np.clip((y - (ey + HL - EV('HLCURVE', 0.3) * (ax / 0.55) ** 2)) / 0.03, 0, 1) * (y > ey + 0.2) * (ax < 0.8) * front * np.clip((0.3 - dh) / 0.1, 0, 1), [22, 18, 20], 1.0 / max(K, .01), 1.5)
Image.fromarray(np.clip(ba, 0, 255).astype(np.uint8)).save(D + '/k_body.jpg', quality=92); body['tex'] = 'k_body.jpg'
json.dump(B, open(D + '/base.json', 'w'), separators=(',', ':')); print('eye', round(ex, 3), round(ey, 3), round(erad, 3), 'mouth', round(my, 3))
