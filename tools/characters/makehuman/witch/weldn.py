# 이음선 법선 맞추기(2026-12-11 딥다크8): python3 weldn.py <모델.json> [메시 이름들, 기본 body]
# UV 이음선에서 같은 자리 점이 따로 법선을 받아 등 가운데에 밝기 선이 생긴다. 같은 자리 점의 법선을 합쳐 m['n']에 넣는다(gallery.js·chars/idle.js가 읽음).
import json, sys
import numpy as np
def welded_normals(P, idx):
    key = np.round(P, 5); _, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.ravel()
    F = np.array(idx).reshape(-1, 3); fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
    acc = np.zeros((inv.max() + 1, 3))
    for k in range(3): np.add.at(acc, inv[F[:, k]], fn)
    N = acc[inv]; return N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)
f = sys.argv[1]; names = sys.argv[2:] or ['body']; M = json.load(open(f))
for m in M['meshes']:
    if m['name'] in names and 'n' not in m:
        P = np.array(m['pos'], float).reshape(-1, 3); m['n'] = np.round(welded_normals(P, m['idx']), 4).ravel().tolist(); print('법선 맞춤', m['name'])
json.dump(M, open(f, 'w'), separators=(',', ':'))
