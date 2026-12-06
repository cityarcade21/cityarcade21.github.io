# ⑩ 지금 옷(흰 티 + 분홍 반바지)을 새 기본 몸용 옷 파일로: python3 tee.py 원본hero_game.json 기본몸.json 출력.json
# 원본은 make_base.sh가 만든 $T/game/hero_game.json(티·반바지가 새 몸에 clothfit으로 맞춰진 것). 그림은 tee.jpg, shorts.jpg 그대로
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from garment import Body, hide_faces, runs
SRC, BASE, DST = sys.argv[1:4]
S = json.load(open(SRC)); B = Body(json.load(open(BASE)))
ms = [m for m in S['meshes'] if m['name'] in ('tee', 'shorts')]
for m in ms: m['double'] = True
P = np.concatenate([np.array(m['pos']) for m in ms]); off = 0; Fs = []
for m in ms: Fs.append(np.array(m['idx']).reshape(-1, 3) + off); off += len(m['pos'])
hid = set(hide_faces(B, P, np.concatenate(Fs), far=float(os.environ.get('FAR', 0.25)), margin_ring=False).tolist())
# 몸에 붙는 옷이라 몸 면 가운데가 옷 안쪽(옷 점의 바깥 방향 반대편)이고 가까우면 숨긴다(성긴 몸에서 꼭지점 판정이 빠뜨리는 곳)
from scipy.spatial import cKDTree
from collections import Counter
N = np.concatenate([np.array(m['n']).reshape(-1, 3) for m in ms]); tr = cKDTree(P)
# 옷 가장자리(소매끝·밑단·목둘레) 점: 그 근처 살은 이 판정에서 뺀다(가장자리 밖 살까지 지워지지 않게)
g = np.unique(np.round(P, 4), axis=0, return_inverse=True)[1].ravel(); Fg = g[np.concatenate(Fs)]
ec = Counter(tuple(sorted(e)) for f in Fg for e in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0])))
bv = np.zeros(g.max() + 1, bool)
for (a_, b_), c in ec.items():
    if c == 1: bv[a_] = bv[b_] = True
edge = cKDTree(P[bv[g]])
d, i = tr.query(B.P, k=4); side = np.einsum('nkj,nkj->nk', B.P[:, None, :] - P[i], N[i]).mean(1)
de = edge.query(B.P)[0]
covv = (d.max(1) < float(os.environ.get('NEAR', 0.35))) & (side < 0) & (de > float(os.environ.get('EDGE', 0.3)))
covv |= (d.min(1) < 0.12) & (de > float(os.environ.get('EDGE', 0.3)))   # 옷을 살짝 뚫고 나온 살(가슴 끝 등)도 가장자리만 아니면 숨김
cov = covv[B.F].all(1)
hid |= set(np.nonzero(cov)[0].tolist()); hid = sorted(hid)
print('tee hidden body faces', len(hid))
for m in ms:
    m['pos'] = [[round(x, 4) for x in p] for p in m['pos']]; m['uv'] = [[round(x, 4) for x in p] for p in m['uv']]
    m['n'] = [round(x, 2) for x in m['n']]; m['skinWeight'] = [round(x, 3) for x in m['skinWeight']]
json.dump({'shape': 'tee', 'meshes': ms, 'hide': runs(hid)}, open(DST, 'w'), separators=(',', ':'))
print('size', os.path.getsize(DST))
