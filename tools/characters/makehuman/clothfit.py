# 옷(반바지·티셔츠)을 몸에 다시 맞추기 (2026-12-04, 릴스 화면에서 눈에 띄던 것: 밑단 톱니, 소매가 찢어진 조각, 옷 뒤쪽 천 비침)
# python3 clothfit.py 폴더/hero_game.json   → 같은 파일을 고친다. make_reel_hi.sh의 마지막 단계(굳히기 뒤). 한 번만 돌릴 것(면을 나누므로)
# 원인: 옷의 뼈 묶음값이 바로 밑의 몸과 달랐다(티셔츠 점의 10%는 완전히 다른 뼈: 소매가 아래팔에, 반바지 오른쪽만 종아리에 묶임).
#       그래서 자세를 잡으면 옷과 몸이 따로 움직여 살이 옷을 뚫고 나오고 소매가 꼬였다. 옷 면도 적어서(반바지 점 466개) 끝단이 각졌다.
# 하는 일: ① 끝단 고리를 평평하게(반바지 두 다리는 같은 높이로) ② 면 나누기(Loop, SUB번) ③ 가장 가까운 몸 표면의 묶음값을 옷에 옮기고 몸에서 MIN 이상 띄움
#          ④ 반바지 다리 통은 살에서 TIGHT 넘게 뜨지 않게(뒤쪽 천이 비치지 않게) ⑤ 옷에 완전히 덮인 몸 면은 지움(뚫고 나올 살을 없앰) ⑥ 이음매에서 끊기지 않는 빛 방향(n)
import json, os, sys
from collections import defaultdict
import numpy as np
from scipy.spatial import cKDTree

DST = sys.argv[1]
E = lambda k, d: float(os.environ.get(k, d))
SUB = int(E('SUB', 2)); MIN = E('MIN', 0.035); TIGHT = E('TIGHT', 0.07); FLAT = E('FLAT', 0.85); COLLAR = E('COLLAR', 0.08)
M = json.load(open(DST)); NB = len(M['bones']); bname = [b['name'] for b in M['bones']]
body = next(m for m in M['meshes'] if m['name'] == 'body')
BP = np.array(body['pos'], float); BF = np.array(body['idx']).reshape(-1, 3)


def dense(m):
    I = np.array(m['skinIndex']).reshape(-1, 4); W = np.array(m['skinWeight'], float).reshape(-1, 4)
    D = np.zeros((len(I), NB)); np.add.at(D, (np.arange(len(I))[:, None], I), W); return D


BD = dense(body)
# 손가락·머리 쪽 몸 면은 옷과 상관없으니 뺀다(빠르게)
keepb = np.zeros(NB, bool)
for i, n in enumerate(bname):
    keepb[i] = any(n.startswith(p) for p in ('pelvis', 'thigh', 'calf', 'spine', 'clavicle', 'upperarm', 'lowerarm', 'lowertwist', 'neck'))
vb = (BD[:, keepb].sum(1) > 0.5)
TF = BF[vb[BF].all(1)]
tn = np.cross(BP[TF[:, 1]] - BP[TF[:, 0]], BP[TF[:, 2]] - BP[TF[:, 0]]); tn /= np.linalg.norm(tn, axis=1)[:, None] + 1e-12
v2t = defaultdict(list)
for t, f in enumerate(TF):
    for v in f: v2t[v].append(t)
bused = np.unique(TF); btree = cKDTree(BP[bused])
bnv = np.zeros_like(BP)
_fn = np.cross(BP[TF[:, 1]] - BP[TF[:, 0]], BP[TF[:, 2]] - BP[TF[:, 0]])
for _k in range(3): np.add.at(bnv, TF[:, _k], _fn)
_g = weld0 = np.unique(np.round(BP, 4), axis=0, return_inverse=True)[1].ravel()   # 그림 이음매로 갈라진 같은 자리 점은 방향을 합친다
_acc = np.zeros((_g.max() + 1, 3)); np.add.at(_acc, _g, bnv); bnv = _acc[_g]
bnv /= np.linalg.norm(bnv, axis=1)[:, None] + 1e-12


def closest_tri(p, a, b, c):  # 삼각형 위 가장 가까운 점과 무게(Ericson)
    ab, ac, ap = b - a, c - a, p - a
    d1, d2 = ab @ ap, ac @ ap
    if d1 <= 0 and d2 <= 0: return a, (1, 0, 0)
    bp = p - b; d3, d4 = ab @ bp, ac @ bp
    if d3 >= 0 and d4 <= d3: return b, (0, 1, 0)
    vc = d1 * d4 - d3 * d2
    if vc <= 0 and d1 >= 0 and d3 <= 0: v = d1 / (d1 - d3); return a + v * ab, (1 - v, v, 0)
    cp = p - c; d5, d6 = ab @ cp, ac @ cp
    if d6 >= 0 and d5 <= d6: return c, (0, 0, 1)
    vb_ = d5 * d2 - d1 * d6
    if vb_ <= 0 and d2 >= 0 and d6 <= 0: w = d2 / (d2 - d6); return a + w * ac, (1 - w, 0, w)
    va = d3 * d6 - d5 * d4
    if va <= 0 and (d4 - d3) >= 0 and (d5 - d6) >= 0: w = (d4 - d3) / ((d4 - d3) + (d5 - d6)); return b + w * (c - b), (0, 1 - w, w)
    dn = 1 / (va + vb_ + vc); v = vb_ * dn; w = vc * dn
    return a + ab * v + ac * w, (1 - v - w, v, w)


def onbody(P):  # 점마다: 몸 표면의 가장 가까운 점 q, 바깥 방향 n(몸 면 방향), 부호 있는 거리 s, 몸 묶음값 W
    _, nn = btree.query(P, k=6)
    Q = np.zeros_like(P); Nn = np.zeros_like(P); S = np.zeros(len(P)); W = np.zeros((len(P), NB))
    for i, p in enumerate(P):
        best = None
        for t in {t for v in bused[nn[i]] for t in v2t[v]}:
            a, b, c = TF[t]; q, w = closest_tri(p, BP[a], BP[b], BP[c]); d = np.linalg.norm(p - q)
            if best is None or d < best[0]: best = (d, q, w, t)
        d, q, w, t = best; a, b, c = TF[t]
        Q[i] = q; W[i] = w[0] * BD[a] + w[1] * BD[b] + w[2] * BD[c]
        n = w[0] * bnv[a] + w[1] * bnv[b] + w[2] * bnv[c]; n /= np.linalg.norm(n) + 1e-12   # 매끈한 바깥 방향(면 하나의 방향으로 재면 오목한 곳에서 안팎을 잘못 가린다)
        Nn[i] = n; S[i] = (p - q) @ n
    return Q, Nn, S, W


def weld(P):
    _, g = np.unique(np.round(P, 4), axis=0, return_inverse=True); return g.ravel()


def edges_of(F):
    c = defaultdict(list)
    for a, b, d in F:
        for u, v, o in ((a, b, d), (b, d, a), (d, a, b)): c[(min(u, v), max(u, v))].append(o)
    return c


def loops(F):  # 가장자리 고리들(이은 점 번호 목록)
    nb = defaultdict(list)
    for (u, v), o in edges_of(F).items():
        if len(o) == 1: nb[u].append(v); nb[v].append(u)
    seen = set(); out = []
    for s in nb:
        if s in seen: continue
        L = [s]; seen.add(s); cur = s
        while True:
            nx = [x for x in nb[cur] if x not in seen]
            if not nx: break
            cur = nx[0]; L.append(cur); seen.add(cur)
        out.append(L)
    return out


def subdivide(X, F, UV, AF):
    # X: 붙인 점 위치, F: 붙인 점 번호 면, UV: 그림 좌표(원래 점마다), AF: 원래 점 번호 면
    ed = edges_of(F); nbr = defaultdict(set); bnd = defaultdict(list)
    for (u, v), o in ed.items():
        nbr[u].add(v); nbr[v].add(u)
        if len(o) == 1: bnd[u].append(v); bnd[v].append(u)
    NX = np.zeros_like(X)
    for v in range(len(X)):
        if v in bnd and len(bnd[v]) == 2: NX[v] = 0.75 * X[v] + 0.125 * (X[bnd[v][0]] + X[bnd[v][1]])
        elif v in bnd or not nbr[v]: NX[v] = X[v]
        else:
            n = len(nbr[v]); be = 3 / 16 if n == 3 else 3 / (8 * n); NX[v] = (1 - n * be) * X[v] + be * X[list(nbr[v])].sum(0)
    eid = {}; EP = []
    for (u, v), o in ed.items():
        eid[(u, v)] = len(X) + len(EP)
        EP.append(0.5 * (X[u] + X[v]) if len(o) != 2 else 0.375 * (X[u] + X[v]) + 0.125 * (X[o[0]] + X[o[1]]))
    aid = {}; NUV = list(UV); par = [(i, i) for i in range(len(UV))]
    def am(i, j):
        k = (min(i, j), max(i, j))
        if k not in aid: aid[k] = len(NUV); NUV.append(0.5 * (UV[i] + UV[j])); par.append(k)
        return aid[k]
    em = lambda u, v: eid[(min(u, v), max(u, v))]
    NF = []; NAF = []
    for (a, b, c), (i, j, k) in zip(F, AF):
        ab, bc, ca = em(a, b), em(b, c), em(c, a); ij, jk, ki = am(i, j), am(j, k), am(k, i)
        NF += [(a, ab, ca), (ab, b, bc), (ca, bc, c), (ab, bc, ca)]; NAF += [(i, ij, ki), (ij, j, jk), (ki, jk, k), (ij, jk, ki)]
    return np.vstack([NX, np.array(EP)]), np.array(NF), np.array(NUV), np.array(NAF)


def flatten_loop(X, F, L, k, level=None, reach=0.6):
    # 끝단 고리를 한 평면에 눕힌다(k: 얼마나). level이 있으면 그 높이의 수평면. 고리에서 reach 안의 점들도 따라 움직인다(멀수록 덜)
    Pl = X[L]; c = Pl.mean(0)
    if level is None:
        n = np.linalg.svd(Pl - c)[2][2]
    else:
        n = np.array([0, 1.0, 0]); c = np.array([c[0], level, c[2]])
    mv = -((Pl - c) @ n)[:, None] * n * k
    tr = cKDTree(Pl); d, i = tr.query(X); w = np.clip(1 - d / reach, 0, 1) ** 2
    return X + mv[i] * w[:, None]


def smooth_loop(X, L, it, reach=0.5):
    # 끝단 고리를 고리 방향으로 고르게(모서리처럼 튀어나온 곳을 눕힘). 둘레 점도 따라 움직인다
    Pl = X[L].copy(); P0 = Pl.copy()
    for _ in range(it): Pl = 0.5 * Pl + 0.25 * (np.roll(Pl, 1, 0) + np.roll(Pl, -1, 0))
    d, i = cKDTree(P0).query(X); w = np.clip(1 - d / reach, 0, 1) ** 2
    return X + (Pl - P0)[i] * w[:, None]


def vnormals(X, F):
    fn = np.cross(X[F[:, 1]] - X[F[:, 0]], X[F[:, 2]] - X[F[:, 0]]); N = np.zeros_like(X)
    for k in range(3): np.add.at(N, F[:, k], fn)
    return N / (np.linalg.norm(N, axis=1)[:, None] + 1e-12)


for name in ('shorts', 'tee'):
    m = next(x for x in M['meshes'] if x['name'] == name)
    P = np.array(m['pos'], float); UV = np.array(m['uv'], float); AF = np.array(m['idx']).reshape(-1, 3)
    g = weld(P); X = np.zeros((g.max() + 1, 3)); X[g] = P; F = g[AF]
    WD = np.zeros((g.max() + 1, NB)); WD[g] = dense(m)
    # ① 끝단
    LP = sorted(loops(F), key=lambda L: -X[L, 1].mean())
    if name == 'shorts':   # 맨 위는 허리, 나머지 둘이 다리 통
        legs = LP[1:3]; lv = np.mean([X[L, 1].mean() for L in legs])
        print('shorts: leg hems y', [(round(float(X[L, 1].min()), 3), round(float(X[L, 1].max()), 3)) for L in legs], '→', round(float(lv), 3))
        for L in legs: X = flatten_loop(X, F, L, 1.0, level=lv); X = smooth_loop(X, L, int(E('LEGSM', 3)), reach=0.3)
    else:                   # 목(맨 위)은 그대로, 소매 둘과 밑단은 평면에
        for L in LP[1:]: X = flatten_loop(X, F, L, FLAT, reach=0.5)
        hemL = min(LP, key=lambda L: X[L, 1].mean()); X = smooth_loop(X, hemL, int(E('HEMSM', 6)))   # 밑단 양옆의 뾰족한 모서리 눕히기
    # ② 면 나누기: 위치와 뼈 묶음값을 같은 식으로 나눈다
    XW = np.hstack([X, WD])
    for _ in range(SUB): XW, F, UV, AF = subdivide(XW, F, UV, AF)
    X = XW[:, :3].copy(); W = np.clip(XW[:, 3:], 0, None)
    g2 = np.zeros(len(UV), int)
    for f, af in zip(F, AF): g2[af] = f
    # ③ 몸이 남아 있는 곳(옷 밑의 몸은 대부분 지워져 있다)에서만: 살에서 MIN 이상 띄우고, 반바지 다리 통은 TIGHT 넘게 뜨지 않게
    Q, Nn, S, _ = onbody(X); d = np.linalg.norm(X - Q, axis=1); ok = (np.abs(S) > 0.8 * d) & (d < 0.6)   # 가장 가까운 점이 바로 밑(면에 수직)일 때만 믿는다
    nbr = defaultdict(set)
    for a, b, c in F: nbr[a] |= {b, c}; nbr[b] |= {a, c}; nbr[c] |= {a, b}
    NL = [np.array(list(nbr[v])) for v in range(len(X))]
    mv = np.where(ok & (S < MIN), MIN - S, 0.0)
    if name == 'shorts':
        hem = np.concatenate(sorted(loops(F), key=lambda L: -X[L, 1].mean())[1:3]); hy = X[hem, 1].mean()
        k = np.clip((hy + 0.6 - X[:, 1]) / 0.3, 0, 1); far = ok & (S > TIGHT) & (k > 0); mv = np.where(far, -(S - TIGHT) * k, mv)
        print('shorts: tightened', int(far.sum()))
    else:   # 목둘레는 목에 가깝게(옷 안쪽 회색 면이 덜 보이게)
        col = max(loops(F), key=lambda L: X[L, 1].mean()); dc = cKDTree(X[col]).query(X)[0]
        k = np.clip(1 - dc / 0.5, 0, 1); far = ok & (S > COLLAR) & (k > 0); mv = np.where(far, -(S - COLLAR) * k, mv)
        print('tee: collar pulled in', int(far.sum()))
    print(name, 'pushed out', int((mv > 0).sum()), 'max', round(float(mv.max()), 3))
    for _ in range(3): mv = 0.5 * mv + 0.5 * np.array([mv[n].mean() if len(n) else 0 for n in NL])   # 턱이 지지 않게 둘레로 조금 퍼뜨림
    X = X + Nn * mv[:, None] * ok[:, None]
    top = np.argsort(-W, axis=1)[:, :4]; tw = np.take_along_axis(W, top, 1); tw /= tw.sum(1)[:, None]
    N = vnormals(X, F)
    m['pos'] = np.round(X[g2], 5).tolist(); m['uv'] = np.round(UV, 5).tolist(); m['idx'] = AF.ravel().tolist()
    m['skinIndex'] = top[g2].ravel().tolist(); m['skinWeight'] = np.round(tw[g2], 4).ravel().tolist(); m['n'] = np.round(N[g2], 4).ravel().tolist()
    print(name, 'verts', len(P), '→', len(UV), 'tris', len(AF))
json.dump(M, open(DST, 'w'), separators=(',', ':'))
