# 옆에서 머리가 얼굴을 가리지 않게: 얼굴 높이의 옆 가닥 중 볼보다 앞(z>Z0)으로 나온 부분을 뒤로 눌러 넣기(넘기지 않음, 앞모습은 거의 그대로)
# python3 hair_face.py <폴더> <출력> [Z0=.8 눈 앞면 기준 얼마 뒤] [누름 s=.25] [옆 부피 줄임 sx=1] [빼는 덩어리 번호,...]
import sys, json, os, numpy as np
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components as cc
D, O = sys.argv[1:3]; a = sys.argv[3:] + [''] * 4
Z0 = float(a[0] or .8); S = float(a[1] or .25); SX = float(a[2] or 1); drop = [int(x) for x in a[3].split(',') if x]
os.makedirs(O, exist_ok=True); M = json.load(open(D + '/base.json')); h = next(m for m in M['meshes'] if m['name'] == 'hair')
E = np.array(next(m for m in M['meshes'] if m['name'] == 'eyes')['pos'], float).reshape(-1, 3); ey = E[:, 1].mean()
H = np.array(h['pos'], float).reshape(-1, 3); I = np.array(h['idx']).reshape(-1, 3)
if drop:  # 비쳐 보이는 판(가닥 덩어리) 빼기 — 번호는 hair_flip.py 결과 기준
    n = len(H); r = np.r_[I[:, 0], I[:, 1], I[:, 2]]; c = np.r_[I[:, 1], I[:, 2], I[:, 0]]
    _, lab = cc(coo_matrix((np.ones(len(r)), (r, c)), shape=(n, n)), directed=False); I = I[~np.isin(lab[I[:, 0]], drop)]; h['idx'] = I.ravel().tolist()
st = lambda v, lo, hi: np.clip((v - lo) / (hi - lo), 0, 1)
x, y, z = H[:, 0].copy(), H[:, 1], H[:, 2].copy()
wy = st(y, ey - 1.6, ey - 1.1) * (1 - st(y, ey + 0.4, ey + 0.8))   # 얼굴~턱 아래 높이만
wx = st(np.abs(x), 0.2, 0.4)                                          # 가운데(정수리·뒤) 빼고 옆 가닥
w = wy * wx; zc = Z0 + (z - Z0) * S; H[:, 2] = np.where(z > Z0, z + (zc - z) * w, z)
if SX != 1:
    ws = wy * st(np.abs(x), 0.6, 0.8); H[:, 0] = x * (1 + (SX - 1) * ws)
h['pos'] = np.round(H, 4).tolist() if isinstance(h['pos'][0], list) else np.round(H, 4).ravel().tolist()
json.dump(M, open(O + '/base.json', 'w'), separators=(',', ':'))
for f in os.listdir(D):
    if f.endswith(('.jpg', '.png')) and not os.path.lexists(O + '/' + f): os.symlink(os.path.realpath(D + '/' + f), O + '/' + f)
