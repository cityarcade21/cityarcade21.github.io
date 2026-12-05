# 앞머리를 새로 만들기 (2026-12-05 사용자 선택: 자료 앞머리 대신 가는 머리 다발로 직접 만들기, 시스루뱅)
# python3 bangs_new.py 입력.json 출력.json
# 1) 기존 머리에서 앞머리 면(눈보다 위, 얼굴 앞쪽, CUT_Y 아래)을 지운다
# 2) 이마 곡면을 따라 내려오는 가는 다발(띠) N개를 머리 메시에 더한다. 가운데는 살짝 가르고(PART),
#    다발마다 길이·폭·휘는 정도를 조금씩 다르게. 뼈대 무게는 가장 가까운 기존 머리 점을 따른다
# 3) 다발용 결 그림을 머리 그림 아래에 붙인다(그림 높이 1024 -> 1280, 기존 uv는 위쪽으로 다시 맞춤)
#    노멀맵(nrm)도 같은 크기로 늘리고 붙인 부분은 평평하게
# 단위는 모델 그대로(0.1m). 환경 변수로 조절
import json, os, sys
import numpy as np
from PIL import Image

SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, v: float(os.environ.get(k, v))
N = int(E('N', 44)); CUT_Y = E('CUT_Y', 7.3); BZ = E('BZ', 0.05)
Y_TOP, Y_END = E('Y_TOP', 7.52), E('Y_END', 6.74)   # 다발 시작 높이, 끝 높이(눈썹 가운데쯤)
XW = E('XW', 0.44)          # 앞머리 양 끝(가운데에서 옆으로)
PART = E('PART', 0.06)      # 가운데 가르마: 가운데 다발 끝을 옆으로 벌리는 만큼
OFF_T, OFF_B = E('OFF_T', 0.10), E('OFF_B', 0.045)   # 살에서 띄우는 거리(위, 아래)
WID = E('WID', 0.055)       # 다발 폭
TUCK = E('TUCK', 0.015)     # 남은 기존 머리 겉면보다 안쪽으로(다발 뿌리를 숨김)
SEED = int(E('SEED', 11)); K = 10
rng = np.random.default_rng(SEED)

M = json.load(open(SRC)); d = {m['name']: m for m in M['meshes']}
h = d['hair']; P = np.array(h['pos']); I = np.array(h['idx']).reshape(-1, 3); UV = np.array(h['uv'])
eyes = np.array(d['eyes']['pos']); eye_y, eye_z = eyes[:, 1].mean(), eyes[:, 2].max()
B = np.array(d['body']['pos']); HB = B[(B[:, 1] > eye_y - 0.3) & (np.abs(B[:, 0]) < 0.8)]
brows = np.array(d['brows']['pos']); lashes = np.array(d['lashes']['pos'])
FR = np.vstack([HB, brows, lashes])   # 앞머리가 안으로 파고들면 안 되는 것들

# 1) 기존 앞머리 면 지우기
C = P[I].mean(1)
kill = (C[:, 2] > eye_z - BZ) & (C[:, 1] > eye_y) & (C[:, 1] < CUT_Y)
I = I[~kill]
print('old bang faces removed', int(kill.sum()))

def front_z(x, y, r=0.045):
    s = FR[(np.abs(FR[:, 0] - x) < r) & (np.abs(FR[:, 1] - y) < r)]
    return s[:, 2].max() if len(s) else None

def hair_z(x, y, r=0.05):   # 남은 머리 겉면(다발 시작이 그 밑에서 나오게)
    q = P[np.unique(I)]; s = q[(np.abs(q[:, 0] - x) < r) & (np.abs(q[:, 1] - y) < r)]
    return s[:, 2].max() if len(s) else None

# 2) 다발 만들기
TEXH0 = 1024; ADD = 256; TEXH = TEXH0 + ADD; NV = 8   # 그림 아래 붙일 결 그림 칸 수(가로로 8칸)
newP, newUV, newI, src = [], [], [], []
xs = np.linspace(-XW, XW, N) + rng.normal(0, 0.008, N)
for j, x0 in enumerate(xs):
    side = np.sign(x0) if abs(x0) > 1e-3 else 1
    cen = np.exp(-(x0 / 0.12) ** 2)                      # 가운데일수록 1
    dx = side * PART * cen + x0 * 0.12 + rng.normal(0, 0.01)   # 끝이 옆으로 흐르는 만큼
    yend = Y_END + rng.normal(0, 0.03) + 0.06 * cen + 0.10 * (abs(x0) / XW) ** 3   # 가운데·양끝은 조금 짧게
    ytop = Y_TOP - 0.25 * (abs(x0) / XW) ** 2             # 옆쪽 다발은 낮은 데서 시작
    wid = WID * rng.uniform(0.7, 1.3)
    cell = rng.integers(NV)
    pts = []
    for k in range(K + 1):
        t = k / K
        y = ytop + (yend - ytop) * t
        x = x0 + dx * t ** 1.6
        fz = front_z(x, y)
        if fz is None: fz = pts[-1][2] - 0.01 if pts else 1.1
        off = OFF_T + (OFF_B - OFF_T) * t ** 0.7
        z = fz + off
        hz = hair_z(x, y)   # 남은 기존 앞머리(위쪽) 속에서 시작해 자른 끝 밑으로 나온다(위를 덮으면 겹쳐 얼룩짐)
        if hz is not None and y > CUT_Y - 0.02: z = hz - TUCK
        pts.append([x, y, z])
    pts = np.array(pts)
    for _ in range(3):   # 경로를 매끈하게(울퉁불퉁한 기존 머리 겉면을 따라가며 생긴 꺾임 없애기), 끝점은 그대로
        pts[1:-1, 2] = np.where(pts[1:-1, 1] > CUT_Y, pts[1:-1, 2], np.maximum(pts[1:-1, 2], (pts[:-2, 2] + pts[1:-1, 2] + pts[2:, 2]) / 3))
    for k in range(K + 1):
        t = k / K
        tg = pts[min(k + 1, K)] - pts[max(k - 1, 0)]; tg /= np.linalg.norm(tg)
        a = front_z(pts[k, 0] + 0.03, pts[k, 1]); b = front_z(pts[k, 0] - 0.03, pts[k, 1])
        nz = np.array([-(a - b) / 0.06 if a is not None and b is not None else 0, 0, 1.0]); nz /= np.linalg.norm(nz)
        wv = np.cross(tg, nz); wv /= np.linalg.norm(wv)
        w = wid * (1.25 - 0.25 * min(t / 0.4, 1) - 0.65 * t ** 2)   # 뿌리 쪽은 조금 넓게, 끝으로 갈수록 가늘게
        base = len(newP)
        for s_ in (-1, 1):
            newP.append((pts[k] + wv * w * s_ * 0.5).tolist())
            u = (cell + (0.5 + 0.5 * s_) * 0.98 + 0.01) / NV
            v = (ADD * (1 - t) * 0.98 + 2) / TEXH           # 그림 아래쪽 칸: 위가 뿌리, 아래가 끝
            newUV.append([u, v])
        if k:
            a0, a1, b0, b1 = base - 2, base - 1, base, base + 1
            newI += [a0, b0, a1, a1, b0, b1]

# 3) 그림: 기존 uv를 위쪽 1024줄로 옮기고, 아래 256줄에 결 그림
UV2 = UV.copy(); UV2[:, 1] = (UV[:, 1] * TEXH0 + ADD) / TEXH
d_ = os.path.dirname(SRC)
def grow(name, fill):
    im = Image.open(os.path.join(d_, name)); mode = im.mode
    im = im.resize((1024, 1024)) if im.size != (1024, 1024) else im
    out = Image.new(mode, (1024, TEXH), fill); out.paste(im, (0, 0)); return out
tex = grow(h['tex'], (0, 0, 0, 0))
arr = np.array(tex).astype(float)
base_px = np.array(Image.open(os.path.join(d_, h['tex'])).convert('RGBA')).astype(float)
op = base_px[..., 3] > 200; colr = np.median(base_px[op][:, :3], 0)   # 머리 평균 색
hi = np.percentile(base_px[op][:, :3].mean(1), 92); lo = np.percentile(base_px[op][:, :3].mean(1), 8)
cw = 1024 // NV
T_ = (np.arange(ADD) / ADD)[:, None]                   # 0 뿌리 ~ 1 끝
X_ = np.arange(cw)[None, :].astype(float)
for c in range(NV):
    alpha = np.zeros((ADD, cw)); alpha[T_[:, 0] < 0.55] = 1.0   # 뿌리 쪽은 꽉 차게
    for _ in range(int(E('CLUMPS', 5))):               # 가닥 묶음: 끝으로 갈수록 가늘어지고 길이가 다름
        cx = rng.uniform(0.1, 0.9) * cw; w0 = rng.uniform(30, 55); L = rng.uniform(0.8, 1.0)
        hw = w0 / 2 * np.clip(1 - 0.85 * (T_ / L) ** 1.5, 0, 1)
        a = np.clip((hw - np.abs(X_ - cx)) / 2.5, 0, 1) * (T_ < L)
        alpha = np.maximum(alpha, a)
    edge = np.clip(np.minimum(X_, cw - 1 - X_) / 3, 0, 1)
    alpha *= edge
    lines = rng.uniform(0.8, 1.2, cw)[None, :]         # 가는 결(밝기만)
    shade = (0.8 + 0.3 * (1 - T_)) * lines
    blk = np.dstack([colr[k] * shade for k in range(3)] + [255 * alpha])
    arr[TEXH0:TEXH0 + ADD, c * cw:(c + 1) * cw] = blk
# 위 줄: 그림 좌표(v)는 아래가 0이므로, uv v=(ADD*(1-t))/TEXH 는 그림 줄 TEXH-ADD*(1-t) = TEXH0+ADD*t 에 해당(뿌리가 위)
Image.fromarray(arr.clip(0, 255).astype(np.uint8), 'RGBA').save(os.path.join(d_, h['tex'].replace('.png', '_b.png')))
if h.get('nrm'):
    grow(h['nrm'], (128, 128, 255)).convert('RGB').save(os.path.join(d_, h['nrm'].replace('.png', '_b.png')))
    h['nrm'] = h['nrm'].replace('.png', '_b.png')
h['tex'] = h['tex'].replace('.png', '_b.png')

# 메시 합치기, 뼈대 무게·그늘 값은 가까운 기존 머리 점에서
newP = np.array(newP); used = np.unique(I)
near = used[np.argmin(((P[used][None, :, :] - newP[:, None, :]) ** 2).sum(2), 1)]
nb = len(P)
h['pos'] = P.tolist() + newP.tolist(); h['uv'] = UV2.tolist() + newUV
h['idx'] = I.reshape(-1).tolist() + [i + nb for i in newI]
for key in ('skinIndex', 'skinWeight'):
    arrk = np.array(h[key]); per = len(arrk) // nb
    arrk = arrk.reshape(nb, per); h[key] = np.vstack([arrk, arrk[near]]).reshape(-1).tolist()
if 'col' in h: h['col'] = list(h['col']) + [1.0] * len(newP)
json.dump(M, open(DST, 'w')); print('strands', N, 'new verts', len(newP))
