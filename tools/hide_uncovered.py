#!/usr/bin/env python3
"""옷에 덮이지 않았는데 숨겨진 몸 면 되살리기 (2026-12-23 의상 점검, 미도리 brasuit 허리 검은 줄).

한 벌 모델(<옷>_game.json)은 옷 밑 몸 면을 idx에서 빼 둔다. 옷을 다른 인물에게 옮기면 옷 가장자리(밑단·목선) 밖의
몸 면까지 빠져, 그 구멍으로 옷 안쪽(검은 바지 속)이 줄무늬처럼 비친다.
몸 면의 가운데와 세 꼭짓점에서 겉쪽(법선)으로 쏜 선이 모두 옷 면에 닿을 때만 '덮임'으로 보고, 아니면 되살린다.

쓰는 법:  python3 tools/hide_uncovered.py <한 벌 모델.json> <숨김 없는 바탕 모델.json> [--y 아래,위] [--write]
  --y 를 주면 그 높이 안의 면만 살핌(기본 전부).  --write 가 없으면 세기만 함.
  --force 아래,위: 그 높이의 숨긴 면은 덮였어도 모두 되살림(바지 허리단처럼 살에서 떠 있는 옷은 위에서 틈으로 몸 구멍이 들여다보임).
"""
import json, sys, numpy as np
a = [x for x in sys.argv[1:] if not x.startswith('--')]
opt = {sys.argv[i]: (sys.argv[i + 1] if i + 1 < len(sys.argv) else '') for i in range(len(sys.argv)) if sys.argv[i].startswith('--')}
D = json.load(open(a[0])); G = json.load(open(a[1]))
b = next(m for m in D['meshes'] if m['name'] == 'body'); gb = next(m for m in G['meshes'] if m['name'] == 'body')
P = np.array(b['pos'], float).reshape(-1, 3); F = np.array(gb['idx']).reshape(-1, 3); cur = np.array(b['idx']).reshape(-1, 3)
assert P.size == np.array(gb['pos']).size, '몸 점 수가 다름'
key = lambda T: set(map(tuple, np.sort(T, axis=1).tolist()))
have = key(cur); hid = np.array([tuple(sorted(t)) not in have for t in F.tolist()])
N = np.zeros_like(P); fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
for k in range(3): np.add.at(N, F[:, k], fn)
N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
SKIP = ('body', 'eyes', 'brows', 'lashes', 'hair', 'teeth', 'tongue', 'skin')
T = []
for m in D['meshes']:
    if m['name'] in SKIP or m['name'].startswith('hair'): continue
    C = np.array(m['pos'], float).reshape(-1, 3); T.append(C[np.array(m['idx']).reshape(-1, 3)])
T = np.concatenate(T); A, E1, E2 = T[:, 0], T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]
tmin, tmax = T.min(1), T.max(1)
def hit(o, d, far=.8):
    """o에서 d 쪽으로 far 안에 옷 면이 있는가(Möller–Trumbore)"""
    lo, hi = np.minimum(o, o + d * far) - 1e-3, np.maximum(o, o + d * far) + 1e-3
    q = np.all((tmax >= lo) & (tmin <= hi), axis=1)
    if not q.any(): return False
    a0, e1, e2 = A[q], E1[q], E2[q]; h = np.cross(d, e2); det = (e1 * h).sum(1); ok = abs(det) > 1e-12
    inv = np.where(ok, 1 / np.where(ok, det, 1), 0); s = o - a0; u = (s * h).sum(1) * inv; qv = np.cross(s, e1); v = (qv @ d) * inv; t = (qv * e2).sum(1) * inv
    return bool((ok & (u >= -1e-4) & (v >= -1e-4) & (u + v <= 1 + 1e-4) & (t > -0.02) & (t < far)).any())
ylo, yhi = (map(float, opt['--y'].split(',')) if '--y' in opt else (-1e9, 1e9))
FO = list(map(float, opt['--force'].split(','))) if '--force' in opt else None
back = []
for fi in np.where(hid)[0]:
    t = F[fi]; c = P[t].mean(0)
    if not (ylo <= c[1] <= yhi): continue
    n = N[t].mean(0); n /= np.linalg.norm(n) + 1e-9
    if (FO and FO[0] <= c[1] <= FO[1]) or not (hit(c, n) and all(hit(P[v], N[v]) for v in t)): back.append(fi)
print('숨긴 몸 면', int(hid.sum()), '/ 그중 옷에 안 덮인 면', len(back))
if back:
    Y = P[F[back]].mean(1)[:, 1]; print('  높이 %.2f~%.2f' % (Y.min(), Y.max()))
if '--write' in opt and back:
    b['idx'] = np.concatenate([cur, F[back]]).reshape(-1).tolist()
    json.dump(D, open(a[0], 'w'), separators=(',', ':')); print('  되살려 저장함', a[0])
