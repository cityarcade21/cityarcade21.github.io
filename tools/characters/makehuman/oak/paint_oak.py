# 참나무 인물 OAK 몸 그림: python3 paint_oak.py <r.json> <출력 skin.jpg>
# 몸 UV 그림을 3D 위치로 칠한다(갈색 껍질 + 세로 결·갈라진 틈, 눈 둘레 어둡게, 웃는 입 줄). 무늬는 bark.py
import sys, json, os, numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bark import bark
d = json.load(open(sys.argv[1])); OUT = sys.argv[2]
N = 2048
m = [x for x in d['meshes'] if x['name'] == 'body'][0]
P = np.array(m['pos']); UV = np.array(m['uv']); I = np.array(m['idx']).reshape(-1, 3)
si = np.array(m['skinIndex']).reshape(-1, 4); sw = np.array(m['skinWeight']).reshape(-1, 4)
B = [b['name'] for b in d['bones']]; BH = {b['name']: np.array(b['head']) for b in d['bones']}
def wsum(pred):
    ok = np.array([pred(n) for n in B]); return (sw * ok[si]).sum(1)
W_arm = wsum(lambda n: n.startswith(('upperarm', 'lowerarm', 'hand', 'index', 'middle', 'ring', 'pinky', 'thumb')))
W_head = wsum(lambda n: n == 'head')
F = np.stack([W_arm, W_head], 1)
LOOK = dict(bark=[138, 90, 52], dark=[70, 42, 22], light=[186, 136, 88], eye=[0.30, 9.765], eyer=[0.2, 0.235], mouth=8.93, socket=0.25, mw=0.4, mcurve=1.2, mtype='line', blush=0.0, eyetype='disc')
if os.environ.get('OAK_LOOK'): LOOK.update(json.load(open(os.environ['OAK_LOOK'])))
BARK, DARK, LIGHT = (np.array(LOOK[k], float) for k in ('bark', 'dark', 'light'))
def color(p, f):
    x, y, z = p.T; arm, head = f.T
    ridge, crack, fine = bark(p, arm, BH)
    t = np.clip((ridge - 0.25) / 0.5, 0, 1)[:, None]
    c = DARK * 1.25 * (1 - t) + LIGHT * t
    c = c * 0.45 + BARK * 0.55
    c *= (0.86 + 0.28 * fine)[:, None]
    face = (head > 0.5) & (z > 0.75) & (y > 8.5) & (y < 10.25)
    cr = crack * np.where(face, 0.12, 1.0)
    c = c * (1 - cr[:, None]) + DARK * 0.6 * cr[:, None]
    # 눈 둘레: 어둡게 파인 자리
    ex, ey = LOOK['eye']
    r = np.sqrt(((np.abs(x) - ex) / (LOOK['eyer'][0] * 1.3)) ** 2 + ((y - ey) / (LOOK['eyer'][1] * 1.1)) ** 2)
    s = np.clip((1.25 - r) / 0.45, 0, 1) * face * (LOOK['socket'] if LOOK['eyetype'] == 'disc' else 0)
    c = c * (1 - s[:, None]) + np.array([14, 9, 6.]) * s[:, None]
    if LOOK['blush']:   # 볼터치
        b = np.exp(-(((np.abs(x) - ex - 0.16) / 0.17) ** 2 + ((y - ey + 0.42) / 0.11) ** 2)) * face * LOOK['blush']
        c = c * (1 - b[:, None]) + np.array([232, 120, 96.]) * b[:, None]
    # 웃는 입 줄
    mw = LOOK['mw']; my = LOOK['mouth'] - 0.05 + LOOK['mcurve'] * x * x
    mo = face & (np.abs(x) < mw) & (np.abs(y - my) < 0.03)
    if LOOK['mtype'] == 'open':   # 살짝 벌린 웃는 입(반달)
        top = LOOK['mouth'] + 0.3 * x * x; bot = LOOK['mouth'] - 0.16 * (1 - (x / mw) ** 2)
        mo = face & (np.abs(x) < mw) & (y < top) & (y > bot)
    c[mo] = [20, 12, 8]
    return c
img = np.zeros((N, N, 3)); have = np.zeros((N, N), bool)
U = np.stack([UV[:, 0] * (N - 1), (1 - UV[:, 1]) * (N - 1)], 1)
QQ, PP, FF = [], [], []
for t in I:
    a, b, cc = U[t]
    x0, y0 = np.floor(np.minimum(np.minimum(a, b), cc) - 1).astype(int).clip(0, N - 1)
    x1, y1 = np.ceil(np.maximum(np.maximum(a, b), cc) + 1).astype(int).clip(0, N - 1)
    gx, gy = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1))
    q = np.stack([gx.ravel() + .5, gy.ravel() + .5], 1)
    v0, v1 = b - a, cc - a; den = v0[0] * v1[1] - v1[0] * v0[1]
    if abs(den) < 1e-9: continue
    w = q - a; l1 = (w[:, 0] * v1[1] - v1[0] * w[:, 1]) / den; l2 = (v0[0] * w[:, 1] - w[:, 0] * v0[1]) / den; l0 = 1 - l1 - l2
    ins = (l0 > -1e-4) & (l1 > -1e-4) & (l2 > -1e-4)
    if not ins.any(): continue
    L = np.stack([l0, l1, l2], 1)[ins]; L = np.clip(L, 0, None); L /= L.sum(1, keepdims=True)
    QQ.append(q[ins].astype(int)); PP.append(L @ P[t]); FF.append(L @ F[t])
QQ = np.concatenate(QQ); PP = np.concatenate(PP); FF = np.concatenate(FF)
img[QQ[:, 1], QQ[:, 0]] = color(PP, FF); have[QQ[:, 1], QQ[:, 0]] = True
im = Image.fromarray(img.clip(0, 255).astype(np.uint8)); mk = Image.fromarray((have * 255).astype(np.uint8))
for _ in range(10):
    blur = np.asarray(im.filter(ImageFilter.MaxFilter(3))).astype(float)
    mh = np.asarray(mk.filter(ImageFilter.MaxFilter(3))) > 0
    a = np.asarray(im).astype(float); a[~have & mh] = blur[~have & mh]; have = have | mh
    im = Image.fromarray(a.astype(np.uint8)); mk = Image.fromarray((have * 255).astype(np.uint8))
im = im.resize((1024, 1024), Image.LANCZOS); im.save(OUT, quality=92); print('ok', OUT)
