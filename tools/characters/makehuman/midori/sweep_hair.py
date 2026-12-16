# 앞머리를 가운데 가르마에서 머리 둘레를 따라 양옆·뒤로 돌려 넘긴다(얼굴을 가리지 않게). part_hair.py 대신 씀
# python3 sweep_hair.py <폴더(base.json)> <출력폴더> [세기(도)=70]
#   세기 = 눈높이에서 앞머리가 정면에서 옆으로 돌아가는 각도. 이마선 위로 갈수록 0이 되어 가르마가 됨
#   환경값: SMOOTH(넘긴 가닥 매끄럽게 하는 횟수, 기본 3), CROWN(이마선 위 몇까지 가르마를 올릴지, 기본 0.3), KMAX(넘긴 머리가 머리통에서 뜨는 정도, 기본 1.2), FULL(이마선 아래 몇에서 세기가 다 차는지, 기본 0.5)
import json, os, sys
import numpy as np
D, OUT = sys.argv[1:3]; T = np.radians(float(sys.argv[3]) if len(sys.argv) > 3 else 70)
CROWN = float(os.environ.get('CROWN', 0.3)); KMAX = float(os.environ.get('KMAX', 1.2)); FULL = float(os.environ.get('FULL', 0.5)); CAP = np.radians(115)
os.makedirs(OUT, exist_ok=True); M = json.load(open(D + '/base.json'))
mesh = {m['name']: m for m in M['meshes']}
B = np.array(mesh['body']['pos'], float).reshape(-1, 3); E = np.array(mesh['eyes']['pos'], float).reshape(-1, 3)
ey = E[:, 1].mean()
sm = lambda t: (lambda u: u * u * (3 - 2 * u))(np.clip(t, 0, 1))
hd = B[B[:, 1] > ey - 1.25]; top = hd[:, 1].max(); zc = (hd[:, 2].max() + hd[:, 2].min()) / 2
chin = hd[(np.abs(hd[:, 0]) < 0.05) & (hd[:, 2] > zc), 1].min()
# 머리통 겉면 반지름 표(높이 × 방향)
NY, NA = 40, 48; ys = np.linspace(chin, top, NY); an = np.linspace(-np.pi, np.pi, NA + 1)
bt = np.arctan2(hd[:, 0], hd[:, 2] - zc); br = np.hypot(hd[:, 0], hd[:, 2] - zc)
tab = np.zeros((NY, NA + 1))
for i, yy in enumerate(ys):
    s = np.abs(hd[:, 1] - yy) < (ys[1] - ys[0]) * 1.2
    for j in range(NA):
        q = s & (np.abs(((bt - an[j] + np.pi) % (2 * np.pi)) - np.pi) < np.pi / NA * 1.5)
        tab[i, j] = br[q].max() if q.any() else 0
    tab[i, NA] = tab[i, 0]
for i in range(NY - 1, -1, -1):   # 꼭대기 쪽 빈 칸은 아래 값으로
    z = tab[i] == 0
    if z.any(): tab[i, z] = tab[min(i + 1, NY - 1), z] if i < NY - 1 else np.median(tab[tab > 0])
def rbody(th, y):
    fi = np.clip((y - chin) / (top - chin) * (NY - 1), 0, NY - 1); i0 = np.floor(fi).astype(int).clip(0, NY - 2); f = fi - i0
    fj = (th + np.pi) / (2 * np.pi) * NA; j0 = np.floor(fj).astype(int).clip(0, NA - 1); g = fj - j0
    return (tab[i0, j0] * (1 - g) + tab[i0, j0 + 1] * g) * (1 - f) + (tab[i0 + 1, j0] * (1 - g) + tab[i0 + 1, j0 + 1] * g) * f
h = mesh['hair']; H = np.array(h['pos'], float); shp = H.shape; H = H.reshape(-1, 3); I = np.array(h['idx']).reshape(-1, 3)
x, y, z = H[:, 0], H[:, 1], H[:, 2]
th = np.arctan2(x, z - zc); r = np.hypot(x, z - zc); a = np.abs(th)
line = ey + 0.75                                                    # 이마 머리선 높이쯤
wy = 1 - sm((y - (line - FULL)) / (FULL + CROWN))                    # 이마선 아래 FULL에서 다 차고, 이마선 위 CROWN에서 0(가르마)
# 얼굴(턱 아래는 목) 반폭: 이미 그 바깥에 있는 가닥은 건드리지 않는다
fr = B[(B[:, 2] > zc) & (B[:, 1] > chin - 0.6) & (B[:, 1] < top)]; fy = np.linspace(chin - 0.6, top, 50)
hw = np.array([np.abs(fr[np.abs(fr[:, 1] - v) < 0.05, 0]).max(initial=0) for v in fy]); hw[fy < chin] = np.minimum(hw[fy < chin], hw[np.searchsorted(fy, chin)] * 0.75)
hwv = np.where(y < chin, np.minimum(np.interp(y, fy, hw), 0.2), np.interp(y, fy, hw)); lowc = sm((chin + 0.15 - y) / 0.3)   # 턱 아래는 목 바로 앞만
wx = 1 - sm((np.abs(x) - hwv - float(os.environ.get('MG', 0.05)) * (1 - lowc)) / (0.3 - 0.2 * lowc))
wx = wx * sm((y - (chin - 2.6)) / 0.6) * sm((z - (zc - 0.1)) / 0.3)
tmin = T * wy * wx
# 가닥(이어진 조각)마다 어느 쪽으로 넘길지 한 번에 정한다 → 가닥이 가운데에서 찢어지지 않음
par = np.arange(len(H))
def find(i):
    while par[i] != i: par[i] = par[par[i]]; i = par[i]
    return i
for t in I:
    ra, rb, rc = find(t[0]), find(t[1]), find(t[2]); par[rb] = ra; par[rc] = ra
root = np.array([find(i) for i in range(len(H))]); sg = np.where(x >= 0, 1.0, -1.0)
aff = (tmin > 0.05) & (a < tmin + 0.2)
for c in np.unique(root):
    q = root == c
    if (q & aff).any() and np.ptp(x[q]) < 0.9: sg[q & aff] = 1.0 if x[q & aff].mean() >= 0 else -1.0
na = np.where(a < CAP, tmin + a * (1 - tmin / CAP), a)               # [0,CAP] → [tmin,CAP]로 밀어 넣음
k = r / rbody(th, y).clip(1e-3); wk = sm((na - a) / np.radians(12))
k2 = k + (np.minimum(k, 1.03 + (KMAX - 1.03) * sm((k - 1) / 0.6)) - k) * wk   # 옆으로 간 가닥은 머리통에 붙임
nth = sg * na; nr = rbody(nth, y) * np.maximum(k2, 1.02 * wk + k2 * (1 - wk))
mv = (na - a) > 1e-4
H[mv, 0] = (nr * np.sin(nth))[mv]; H[mv, 2] = (zc + nr * np.cos(nth))[mv]
# 넘긴 가닥을 이웃 점 평균 쪽으로 조금씩 당겨 얼굴 둘레 선의 울퉁불퉁함을 줄인다
nb = [[] for _ in range(len(H))]
for t in I:
    for u, v in ((0, 1), (1, 2), (2, 0)): nb[t[u]].append(t[v]); nb[t[v]].append(t[u])
ws = sm((na - a) / np.radians(8))
for _ in range(int(os.environ.get('SMOOTH', 3))):
    A2 = np.array([H[n].mean(0) if n else H[i] for i, n in enumerate(nb)]); H[:, [0, 2]] += (A2 - H)[:, [0, 2]] * (0.5 * ws)[:, None]
# 그래도 가운데를 가로지르는 넓은 조각의 삼각형(양쪽으로 찢어진 것)은 지운다
V = H[I]; span = np.ptp(V[..., 0], 1); cross = (V[..., 0].min(1) < -0.05) & (V[..., 0].max(1) > 0.05) & (tmin[I].min(1) > np.radians(12)) & (span > 0.35)
h['idx'] = I[~cross].ravel().tolist(); h['pos'] = np.round(H.reshape(shp), 4).tolist()
# 법선을 머리 가운데에서 바깥을 보는 방향으로 고르게 준다(얇은 가닥 판마다 제멋대로 번쩍이는 흰 줄을 없앰)
N = H - np.array([0, min(top - 0.9, ey), zc]); N[:, 1] = np.where(H[:, 1] < ey, 0.15, N[:, 1]); N /= np.linalg.norm(N, axis=1, keepdims=True).clip(1e-6)
rs = np.random.RandomState(7); J = rs.normal(0, float(os.environ.get('NJIT', 0.12)), (len(H), 3))[root]   # 가닥마다 조금씩 다른 방향 → 윤기가 한 덩어리가 아니라 결 따라 나뉨
N = N + J; N /= np.linalg.norm(N, axis=1, keepdims=True).clip(1e-6)
h['n'] = np.round(N, 3).ravel().tolist()
json.dump(M, open(OUT + '/base.json', 'w'), separators=(',', ':'))
for f in os.listdir(D):
    if f.endswith(('.jpg', '.png')) and not os.path.lexists(OUT + '/' + f): os.symlink(os.path.realpath(D + '/' + f), OUT + '/' + f)
print('sweep', round(np.degrees(T)), 'moved', int(mv.sum()), 'of', len(H), 'cut tris', int(cross.sum()), 'strands', len(np.unique(root)))
