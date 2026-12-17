# 윗옷·바지가 한 조각인 옷의 허리 겹침 고치기(2026-12-15 댄스게임5, 사용자 "베스 제복 허리선").
# 우주선 제복(mh1239)은 바지 윗부분이 윗옷 안으로 겹쳐 있는데, 바지는 골반·허벅지, 윗옷 밑단은 허리뼈를 따라 움직여
# 엉덩이 춤에서 바지 허리 끝·허리띠가 윗옷 밖으로 톱니처럼 삐져나옴 → 윗옷 밑단보다 위(겹친 자리)의 바지·허리띠 점이
# 가장 가까운 윗옷 점의 무게를 따르게(밑단 아래 RAMP 사이에서 섞음) 하고, 몸 쪽으로 조금 넣음(IN).
# python3 tools/waist_tuck.py chars/kay/outfits/mh1239.json [...]  (그 파일을 고쳐 씀. 여러 번 돌리면 겹쳐 적용되니 한 번만)
import sys, json, numpy as np
from scipy.spatial import cKDTree
RAMP, IN = .3, .07
for path in sys.argv[1:]:
    d = json.load(open(path)); m = next(x for x in d['meshes'] if x['name'] == d['shape'])
    P = np.array(m['pos']); I = np.array(m['idx']).reshape(-1, 3); n = len(P)
    par = np.arange(n)
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for a, b, c in I: par[f(b)] = f(a); par[f(c)] = f(a)
    key = {}
    for i, p in enumerate(P):
        k = tuple(np.round(p, 4))
        if k in key: par[f(i)] = f(key[k])
        else: key[k] = i
    R = np.array([f(i) for i in range(n)]); u, c = np.unique(R, return_counts=True)
    top = max(u, key=lambda r: P[R == r, 1].max() - 0 if c[list(u).index(r)] > 500 else -1e9)   # 가장 위로 뻗은 큰 조각 = 윗옷
    shirt = R == top; hem = P[shirt, 1].min()
    SI = np.array(m['skinIndex']).reshape(-1, 4); SW = np.array(m['skinWeight'], float).reshape(-1, 4)
    T = cKDTree(P[shirt]); sid = np.where(shirt)[0]
    cx = P[shirt, 0].mean(); cz = P[shirt, 2].mean(); ch = 0
    for v in np.where(~shirt & (P[:, 1] > hem - RAMP))[0]:
        t = min(1, (P[v, 1] - (hem - RAMP)) / RAMP); j = sid[T.query(P[v])[1]]
        w = {}
        for k in range(4):
            if SW[v, k] > 0: w[SI[v, k]] = w.get(SI[v, k], 0) + SW[v, k] * (1 - t)
            if SW[j, k] > 0: w[SI[j, k]] = w.get(SI[j, k], 0) + SW[j, k] * t
        top4 = sorted(w.items(), key=lambda x: -x[1])[:4]; s = sum(x[1] for x in top4)
        top4 += [(0, 0)] * (4 - len(top4))
        SI[v] = [b for b, _ in top4]; SW[v] = [x / s for _, x in top4]
        dxz = np.array([P[v, 0] - cx, P[v, 2] - cz]); l = np.linalg.norm(dxz)
        if l > 1e-6: P[v, 0] -= IN * t * dxz[0] / l; P[v, 2] -= IN * t * dxz[1] / l
        ch += 1
    m['pos'] = np.round(P, 5).tolist(); m['skinIndex'] = SI.astype(int).ravel().tolist(); m['skinWeight'] = np.round(SW, 4).ravel().tolist()
    json.dump(d, open(path, 'w'), separators=(',', ':')); print(path, 'hem', round(hem, 3), 'changed', ch)
