#!/usr/bin/env python3
"""댄스 옷 파일(chars/<인물>/outfits/<옷>.json)의 hide 목록에서, 옷에 덮이지 않은 몸 면을 되살리기
(2026-12-23 의상 점검, 미도리 teeset 티와 반바지 사이 허리 살 구멍).

hide는 바탕 몸(base) 면 번호의 [시작,개수,…] 목록이다. 몸 면의 가운데와 세 꼭짓점에서 겉쪽(법선)으로 쏜 선이
모두 옷 면에 닿을 때만 '덮임'으로 보고, 아니면 hide에서 뺀다. 한 벌 모델(<옷>_game.json)은 tools/hide_uncovered.py.

쓰는 법:  python3 tools/outfit_hide_uncovered.py <옷.json> [--y 아래,위] [--force 아래,위] [--far 거리] [--noalpha 1] [--write]
  --noalpha 1: 비치는 옷 조각(alpha)은 덮는 옷으로 치지 않음(비치는 스타킹 밑 살을 숨기면 살 대신 배경이 비침).
  --base 파일: 바탕 몸 모델을 직접 줌(Room1009 케이 옷은 room1009/outfits/base.json).
  --x 값: 가운데에서 옆으로 그만큼 넘게 떨어진 면만 살핌(손목 등).
  --y 그 높이 안의 면만 살핌.  --force 그 높이의 숨긴 면은 덮였어도 모두 되살림.  --far 옷을 찾는 거리(기본 .8).  --write 없으면 세기만 함.
"""
import json, sys, os, numpy as np
a = [x for x in sys.argv[1:] if not x.startswith('--')]
opt = {sys.argv[i]: (sys.argv[i + 1] if i + 1 < len(sys.argv) else '') for i in range(len(sys.argv)) if sys.argv[i].startswith('--')}
D = json.load(open(a[0])); G = json.load(open(opt['--base'] if '--base' in opt else os.path.join(os.path.dirname(a[0]), '..', D.get('base') or 'hero_game.json')))
gb = next(m for m in G['meshes'] if m['name'] == 'body')
P = np.array(gb['pos'], float).reshape(-1, 3); F = np.array(gb['idx']).reshape(-1, 3)
hid = np.zeros(len(F), bool); H = D['hide']
for i in range(0, len(H), 2): hid[H[i]:H[i] + H[i + 1]] = True
N = np.zeros_like(P); fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
for k in range(3): np.add.at(N, F[:, k], fn)
N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
T = []
for m in D['meshes']:
    if m['name'] in ('skin', 'shoes') or ('--noalpha' in opt and m.get('alpha')): continue
    C = np.array(m['pos'], float).reshape(-1, 3); T.append(C[np.array(m['idx']).reshape(-1, 3)])
T = np.concatenate(T); A, E1, E2 = T[:, 0], T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]
tmin, tmax = T.min(1), T.max(1); FAR = float(opt.get('--far', .8))
def hit(o, d, far=FAR):
    lo, hi = np.minimum(o, o + d * far) - 1e-3, np.maximum(o, o + d * far) + 1e-3
    q = np.all((tmax >= lo) & (tmin <= hi), axis=1)
    if not q.any(): return False
    a0, e1, e2 = A[q], E1[q], E2[q]; h = np.cross(d, e2); det = (e1 * h).sum(1); ok = abs(det) > 1e-12
    inv = np.where(ok, 1 / np.where(ok, det, 1), 0); s = o - a0; u = (s * h).sum(1) * inv; qv = np.cross(s, e1); v = (qv @ d) * inv; t = (qv * e2).sum(1) * inv
    return bool((ok & (u >= -1e-4) & (v >= -1e-4) & (u + v <= 1 + 1e-4) & (t > -0.02) & (t < far)).any())
ylo, yhi = (map(float, opt['--y'].split(',')) if '--y' in opt else (-1e9, 1e9))
FO = list(map(float, opt['--force'].split(','))) if '--force' in opt else None
XMIN = float(opt.get('--x', 0))
back = []
for fi in np.where(hid)[0]:
    t = F[fi]; c = P[t].mean(0)
    if not (ylo <= c[1] <= yhi) or abs(c[0]) < XMIN: continue
    n = N[t].mean(0); n /= np.linalg.norm(n) + 1e-9
    if (FO and FO[0] <= c[1] <= FO[1]) or not (hit(c, n) and all(hit(P[v], N[v]) for v in t)): back.append(fi)
print('숨긴 몸 면', int(hid.sum()), '/ 그중 옷에 안 덮인 면', len(back))
if back:
    Y = P[F[back]].mean(1)[:, 1]; print('  높이 %.2f~%.2f' % (Y.min(), Y.max()))
if '--write' in opt and back:
    hid[back] = False; R = []; i = 0; n = len(hid)
    while i < n:
        if hid[i]:
            j = i
            while j < n and hid[j]: j += 1
            R += [i, j - i]; i = j
        else: i += 1
    D['hide'] = R; json.dump(D, open(a[0], 'w'), separators=(',', ':')); print('  되살려 저장함', a[0])
