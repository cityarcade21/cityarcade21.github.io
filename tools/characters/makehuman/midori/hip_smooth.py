# 옆에서 본 엉덩이 위(허리 뒤) 꺾임을 부드럽게: 그 둘레 뒤쪽 살만 z(앞뒤)를 이웃 평균 쪽으로 여러 번 고름
# python3 hip_smooth.py <폴더(base.json)> <출력폴더> [횟수=40] [세기=.5] [중심높이=엉덩이 꼭대기 자동]
import sys, json, os, numpy as np
from scipy.sparse import coo_matrix, diags
D, O = sys.argv[1:3]; N = int(sys.argv[3]) if len(sys.argv) > 3 else 40; K = float(sys.argv[4]) if len(sys.argv) > 4 else .5
os.makedirs(O, exist_ok=True); M = json.load(open(D + '/base.json')); b = next(m for m in M['meshes'] if m['name'] == 'body')
P = np.array(b['pos'], float).reshape(-1, 3); I = np.array(b['idx']).reshape(-1, 3)
names = [x['name'] for x in M['bones']]; arm = np.array([n.startswith(('upperarm', 'lowerarm', 'hand', 'index', 'middle', 'ring', 'pinky', 'thumb')) for n in names])
si = np.array(b['skinIndex']).reshape(-1, 4); sw = np.array(b['skinWeight'], float).reshape(-1, 4); aw = (arm[si] * sw).sum(1) / np.maximum(sw.sum(1), 1e-9)
# 같은 자리 점(이음매) 묶기
key = np.round(P, 4); _, wid, inv = np.unique(key, axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); U = P[wid].copy(); n = len(U)
F = inv[I]; r = np.r_[F[:, 0], F[:, 1], F[:, 2], F[:, 1], F[:, 2], F[:, 0]]; c = np.r_[F[:, 1], F[:, 2], F[:, 0], F[:, 0], F[:, 1], F[:, 2]]
A = coo_matrix((np.ones(len(r)), (r, c)), shape=(n, n)).tocsr(); A.data[:] = 1; L = diags(1 / np.maximum(np.asarray(A.sum(1)).ravel(), 1)) @ A
# 엉덩이 꼭대기 높이: x≈0.3 뒤 옆선에서 기울기가 가장 크게 바뀌는 곳
if len(sys.argv) > 5: yc = float(sys.argv[5])
else:
    ys = np.arange(1.2, 2.6, .05); bk = U[(np.abs(np.abs(U[:, 0]) - .3) < .1) & (U[:, 2] < 0)]
    zb = np.array([bk[np.abs(bk[:, 1] - y) < .06, 2].min() if (np.abs(bk[:, 1] - y) < .06).any() else np.nan for y in ys]); ok = ~np.isnan(zb); ys, zb = ys[ok], zb[ok]
    yc = ys[1:-1][np.argmax(np.abs(np.diff(zb, 2)))]
uw = np.zeros(n); np.maximum.at(uw, inv, aw)
w = K * np.exp(-((U[:, 1] - yc) / .3) ** 2) * np.clip((-U[:, 2] + .05) / .15, 0, 1) * np.clip((1.05 - np.abs(U[:, 0])) / .2, 0, 1) * (1 - np.clip(uw * 3, 0, 1))
z = U[:, 2].copy()
for _ in range(N): z = z + w * (L @ z - z)
dz = z - U[:, 2]; P[:, 2] += dz[inv]; b['pos'] = np.round(P, 4).tolist() if isinstance(b['pos'][0], list) else np.round(P, 4).ravel().tolist()
if 'n' in b:  # 움직인 곳 법선 다시
    U2 = U.copy(); U2[:, 2] = z; V = U2[F]; fn = np.cross(V[:, 1] - V[:, 0], V[:, 2] - V[:, 0]); vn = np.zeros((n, 3))
    for k in range(3): np.add.at(vn, F[:, k], fn)
    vn /= np.maximum(np.linalg.norm(vn, axis=1, keepdims=True), 1e-12); Nn = np.array(b['n'], float).reshape(-1, 3)
    mv = np.abs(dz[inv]) > 1e-5; Nn[mv] = vn[inv][mv]; b['n'] = np.round(Nn, 4).ravel().tolist()
json.dump(M, open(O + '/base.json', 'w'), separators=(',', ':'))
for x in os.listdir(D):
    if x.endswith(('.jpg', '.png')) and not os.path.lexists(O + '/' + x): os.symlink(os.path.realpath(D + '/' + x), O + '/' + x)
print('엉덩이 꼭대기 y', round(yc, 2), '최대 이동', round(np.abs(dz).max(), 3))
