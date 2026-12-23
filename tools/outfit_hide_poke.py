#!/usr/bin/env python3
"""댄스 옷 파일의 옷 면을 뚫고 나온 몸 면 숨기기 (2026-12-23 의상 점검, 미도리 teeset 반바지 앞 살 점).

안 숨긴 바탕 몸 면 가운데, 가운데와 세 꼭짓점 모두에서 겉쪽이나 속쪽(법선 ±)으로 far 안에 <옷 이름> 면이 있고(=옷에 온전히 덮이는 자리)
어느 한 점이라도 옷 밖으로 나온(속쪽으로 쏴야 옷에 닿는) 면을 hide에 더한다. 옷 가장자리 밖의 살은 건드리지 않는다.

쓰는 법:  python3 tools/outfit_hide_poke.py <옷.json> <옷 이름> [--y 아래,위] [--far 거리(기본 .25)] [--under 1] [--write]
  --center 1: 가운데만 덮여도 숨김(옷 가장자리에 걸친 면까지. --y 로 좁혀 쓴다).
  --under 1: 뚫고 나오지 않았어도 옷에 온전히 덮인 면은 모두 숨김(서 있을 때는 옷 밑인데 춤출 때 비치는 살).
"""
import json, sys, os, numpy as np
a = [x for x in sys.argv[1:] if not x.startswith('--')]
opt = {sys.argv[i]: (sys.argv[i + 1] if i + 1 < len(sys.argv) else '') for i in range(len(sys.argv)) if sys.argv[i].startswith('--')}
D = json.load(open(a[0])); G = json.load(open(os.path.join(os.path.dirname(a[0]), '..', D.get('base') or 'hero_game.json')))
gb = next(m for m in G['meshes'] if m['name'] == 'body')
P = np.array(gb['pos'], float).reshape(-1, 3); F = np.array(gb['idx']).reshape(-1, 3)
hid = np.zeros(len(F), bool); H = D['hide']
for i in range(0, len(H), 2): hid[H[i]:H[i] + H[i + 1]] = True
N = np.zeros_like(P); fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
for k in range(3): np.add.at(N, F[:, k], fn)
N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
m = next(m for m in D['meshes'] if m['name'] == a[1]); C = np.array(m['pos'], float).reshape(-1, 3); T = C[np.array(m['idx']).reshape(-1, 3)]
A, E1, E2 = T[:, 0], T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]; tmin, tmax = T.min(1), T.max(1); FAR = float(opt.get('--far', .25))
def hit(o, d, far=FAR):
    lo, hi = np.minimum(o, o + d * far) - 1e-3, np.maximum(o, o + d * far) + 1e-3
    q = np.all((tmax >= lo) & (tmin <= hi), axis=1)
    if not q.any(): return False
    a0, e1, e2 = A[q], E1[q], E2[q]; h = np.cross(d, e2); det = (e1 * h).sum(1); ok = abs(det) > 1e-12
    inv = np.where(ok, 1 / np.where(ok, det, 1), 0); s = o - a0; u = (s * h).sum(1) * inv; qv = np.cross(s, e1); v = (qv @ d) * inv; t = (qv * e2).sum(1) * inv
    return bool((ok & (u >= -1e-4) & (v >= -1e-4) & (u + v <= 1 + 1e-4) & (t > 0) & (t < far)).any())
ylo, yhi = (list(map(float, opt['--y'].split(','))) if '--y' in opt else (C[:, 1].min(), C[:, 1].max()))
add = []
for fi in np.where(~hid)[0]:
    t = F[fi]; c = P[t].mean(0)
    if not (ylo <= c[1] <= yhi): continue
    n = N[t].mean(0); n /= np.linalg.norm(n) + 1e-9
    pts = [(c, n)] + [(P[v], N[v]) for v in t]; out = [hit(o, d) for o, d in pts]; inn = [hit(o, -d) for o, d in pts]
    if (all(x or y for x, y in zip(out, inn)) and (any(inn) or "--under" in opt)) or ("--center" in opt and (out[0] or inn[0])): add.append(fi)
print('옷을 뚫고 나온 몸 면', len(add))
sk = next((x for x in D['meshes'] if x['name'] == 'skin'), None); sdel = []
if sk:   # 옷 파일에 딸린 살 조각(케이·세리나): 같은 기준으로 면을 지움
    P = np.array(sk['pos'], float).reshape(-1, 3); F = np.array(sk['idx']).reshape(-1, 3)
    N = np.zeros_like(P); fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
    for k in range(3): np.add.at(N, F[:, k], fn)
    N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
    for fi in range(len(F)):
        t = F[fi]; c = P[t].mean(0)
        if not (ylo <= c[1] <= yhi): continue
        n = N[t].mean(0); n /= np.linalg.norm(n) + 1e-9
        pts = [(c, n)] + [(P[v], N[v]) for v in t]; out = [hit(o, d) for o, d in pts]; inn = [hit(o, -d) for o, d in pts]
        if (all(x or y for x, y in zip(out, inn)) and (any(inn) or "--under" in opt)) or ("--center" in opt and (out[0] or inn[0])): sdel.append(fi)
    print('옷을 뚫고 나온 살 조각 면', len(sdel))
    if '--write' in opt and sdel:
        keep = np.ones(len(F), bool); keep[sdel] = False; sk['idx'] = F[keep].reshape(-1).tolist()
        if not add: json.dump(D, open(a[0], 'w'), separators=(',', ':')); print('  지워 저장함', a[0])
if '--write' in opt and add:
    hid[add] = True; R = []; i = 0; n = len(hid)
    while i < n:
        if hid[i]:
            j = i
            while j < n and hid[j]: j += 1
            R += [i, j - i]; i = j
        else: i += 1
    D['hide'] = R; json.dump(D, open(a[0], 'w'), separators=(',', ':')); print('  숨겨 저장함', a[0])
