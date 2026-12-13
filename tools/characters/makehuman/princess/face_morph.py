# 케이의 완성된 기본 몸(room1009/outfits/base.json: 화장·속눈썹·눈 다듬기가 다 된 것)에 "새 얼굴 모양"만 옮긴다 (2026-12-11)
# 처음부터 새로 조립하면(make_base_p.sh) 케이에게 나중에 한 얼굴 다듬기가 빠져 눈매가 밋밋했다. 그래서 MakeHuman에서
# 케이 값으로 만든 몸과 새 얼굴 값으로 만든 몸의 점 차이(같은 점 순서)를 구해, 기본 몸의 머리 점마다 가장 가까운 점들의 차이를 더한다.
# python3 face_morph.py <기본 몸 폴더> <케이 f.json> <새 얼굴 f.json> <출력폴더> [세기=1]
import json, os, sys
import numpy as np
from scipy.spatial import cKDTree
D, FK, FN, OUT = sys.argv[1:5]; K = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0; os.makedirs(OUT, exist_ok=True)
body = lambda f: np.array(next(m for m in json.load(open(f))['meshes'] if m['name'] == 'body')['pos'], float)
A = body(FK); Bn = body(FN); n = min(len(A), len(Bn)); A = A[:n]; dl = (Bn[:n] - A) * K
hd = A[:, 1] > 6.2; tr = cKDTree(A[hd]); dl = dl[hd]
M = json.load(open(D + '/base.json'))
for m in M['meshes']:
    P = np.array(m['pos'], float); d, i = tr.query(P, k=4); w = 1 / (d + 0.02) ** 2; w /= w.sum(1)[:, None]
    mv = np.einsum('nk,nkc->nc', w, dl[i]); s = np.clip((P[:, 1] - 6.45) / 0.4, 0, 1); s = s * s * (3 - 2 * s)
    if m['name'] == 'hair': s *= 0.6      # 머리카락은 덜 움직인다(모양 유지), 얼굴 폭이 바뀌면 조금만 따라감
    m['pos'] = np.round(P + mv * s[:, None], 4).tolist(); m.pop('n', None) if m['name'] != 'body' else None
    if m['name'] == 'body':
        F = np.array(m['idx']).reshape(-1, 3); Q = np.array(m['pos']); fn = np.cross(Q[F[:, 1]] - Q[F[:, 0]], Q[F[:, 2]] - Q[F[:, 0]])
        N = np.zeros_like(Q); [np.add.at(N, F[:, k], fn) for k in range(3)]
        g = np.unique(np.round(Q, 4), axis=0, return_inverse=True)[1].ravel(); acc = np.zeros((g.max() + 1, 3)); np.add.at(acc, g, N); N = acc[g]
        m['n'] = np.round(N / (np.linalg.norm(N, axis=1)[:, None] + 1e-12), 2).ravel().tolist()
json.dump(M, open(OUT + '/base.json', 'w'), separators=(',', ':'))
for f in os.listdir(D):
    if f.endswith(('.jpg', '.png')) and not os.path.lexists(OUT + '/' + f) and '_0' not in f: os.symlink(os.path.abspath(D + '/' + f), OUT + '/' + f)
print('face morph', os.path.basename(FN), 'max move', round(float(np.abs(dl).max()), 3))
