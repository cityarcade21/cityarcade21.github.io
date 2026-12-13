# 베스 얼굴 고치기(2026-12-14 배스얼굴개선1). 텍스처·모양 모두 MakeHuman 공통 UV(nasolabial.rot 얼굴 좌표)로 고른다.
# python3 bess_face.py skin  <입력.jpg> <출력.jpg> <잔결 0~1> <얼룩 0~1> [큰 얼룩 0~1]   피부 결·얼룩 고르게
# python3 bess_face.py blush <입력.jpg> <출력.jpg> <줄임 0~1>                        볼 붉은 기 줄이기
# python3 bess_face.py morph <케이 게임.json> <베스 게임.json> <출력.json>          케이 표정 morph를 베스로 옮김
# python3 bess_face.py jaw   <입력.json> <출력.json> <턱 끝 올림 0~1> <턱선 좁힘 0~1> <턱 각 펴기 0~1>
import json, sys, math
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from nasolabial import rot, CX

def _grid(S):
    ys, xs = np.mgrid[0:S, 0:S]
    return rot(xs / S, 1 - ys / S)

def _feat(nx, ny):
    # 눈·입술·콧구멍 둘레(건드리지 않을 곳) 1=보호
    e = lambda cx, cy, rx, ry: ((nx - cx) / rx) ** 2 + ((ny - cy) / ry) ** 2
    d = np.minimum.reduce([e(172, 85, 120, 62), e(2 * CX - 172, 85, 120, 62), e(CX, 458, 128, 95),
                           e(312, 296, 34, 28), e(398, 296, 34, 28)])
    return np.clip((1.25 - d) / .25, 0, 1)

def _facemask(A, nx, ny):
    # 얼굴 살(머리카락 그림·옷 판 빼고): 얼굴 좌표 상자 + 이마(nx<0)까지, 어두운 머리 그림 빼기
    box = (nx > -420) & (nx < 860) & (ny > -60) & (ny < 810)
    L = A.mean(2)
    m = box & (L > 150)
    from scipy.ndimage import gaussian_filter, binary_erosion
    m = binary_erosion(m, iterations=2)
    return gaussian_filter(m.astype(float), 2)

def skin(src, dst, k1, k2, k3=0.0):
    from PIL import Image
    from scipy.ndimage import gaussian_filter
    A = np.asarray(Image.open(src).convert('RGB'), float); S = A.shape[0]; r = S / 1024
    nx, ny = _grid(S)
    M = _facemask(A, nx, ny) * (1 - _feat(nx, ny))
    ok = (M > .5).astype(float)
    def lp(X, s):
        w = gaussian_filter(ok, s * r) + 1e-6
        return np.stack([gaussian_filter(X[..., c] * ok, s * r) for c in range(3)], -1) / w[..., None]
    g1, g2, g3 = lp(A, 1.6), lp(A, 9), lp(A, 28)
    out = A + M[..., None] * (k1 * (g1 - A) + k2 * (g2 - g1) + k3 * (g3 - g2))
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(dst, quality=93)
    print(dst, 'skin', k1, k2, k3)

def blush(src, dst, k):
    from PIL import Image
    from scipy.ndimage import gaussian_filter
    A = np.asarray(Image.open(src).convert('RGB'), float); S = A.shape[0]
    nx, ny = _grid(S)
    M = _facemask(A, nx, ny) * (1 - _feat(nx, ny))
    red = A[..., 0] - .5 * (A[..., 1] + A[..., 2])
    # 기준: 이마·턱 살의 붉은 정도
    ref = (M > .6) & ((nx < -60) | (ny > 640)) & (nx > -400)
    r0 = np.median(red[ref]); g0 = np.median((A[..., 0] - A[..., 1])[ref])
    ex = np.clip(red - r0, 0, None) * M
    ex = gaussian_filter(ex, 1.5)
    t = k * ex / (np.clip(red, 1, None))   # 붉은 기 중 줄일 몫
    out = A.copy()
    # 붉은 몫을 줄이되 밝기는 유지: R은 내리고 G·B는 조금 올림
    dr = k * ex
    out[..., 0] -= dr * .62; out[..., 1] += dr * .30; out[..., 2] += dr * .22
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(dst, quality=93)
    print(dst, 'blush', k, 'r0', round(float(r0), 1), 'max', round(float(ex.max()), 1))

def _uvnear(su, du):
    # du 각 점에 가장 가까운 su 점(UV)
    out = np.zeros(len(du), int); dd = np.zeros(len(du))
    for s in range(0, len(du), 512):
        D = ((du[s:s + 512, None, :] - su[None]) ** 2).sum(2)
        out[s:s + 512] = D.argmin(1); dd[s:s + 512] = np.sqrt(D.min(1))
    return out, dd

def morph(kf, bf, of):
    K = {m['name']: m for m in json.load(open(kf))['meshes']}
    D = json.load(open(bf)); B = {m['name']: m for m in D['meshes']}
    kb = np.array(K['body']['pos']).reshape(-1, 3); bb = np.array(B['body']['pos']).reshape(-1, 3)
    # 얼굴 크기 비(속눈썹 가로 폭)
    kl = np.array(K['lashes']['pos']).reshape(-1, 3); bl = np.array(B['lashes']['pos']).reshape(-1, 3)
    sc = (bl[:, 0].max() - bl[:, 0].min()) / (kl[:, 0].max() - kl[:, 0].min())
    for n in ('brows', 'lashes'):
        if 'morph' in K[n]: B[n]['morph'] = {k: {'i': v['i'], 'd': [round(x * sc, 5) for x in v['d']]} for k, v in K[n]['morph'].items()}
    ku = np.array(K['body']['uv']).reshape(-1, 2); bu = np.array(B['body']['uv']).reshape(-1, 2)
    # 머리 점만(케이 morph에 들어 있는 점 근처)
    idx = sorted({i for v in K['body']['morph'].values() for i in v['i']})
    ku_s = ku[idx]
    cand = np.where(bb[:, 1] > kb[idx][:, 1].min() - .3)[0]
    nn, dd = _uvnear(ku_s, bu[cand])
    # 같은 UV 자리의 점이라도 3D가 너무 먼 것(UV 섬 경계 등)은 빼기: 케이 점 위치를 크기 비로 맞춰 비교
    kc = kb[idx].mean(0); bc_all = bb[cand]
    mo = {}
    for name, v in K['body']['morph'].items():
        dk = dict(zip(v['i'], np.array(v['d']).reshape(-1, 3)))
        I, Dd = [], []
        for j, b in enumerate(cand):
            if dd[j] > .006: continue
            ki = idx[nn[j]]
            if ki in dk:
                d = dk[ki] * sc
                if np.abs(d).max() > 1e-5: I.append(int(b)); Dd += [round(float(x), 5) for x in d]
        mo[name] = {'i': I, 'd': Dd}
    B['body']['morph'] = mo
    json.dump(D, open(of, 'w'), separators=(',', ':'))
    print(of, 'scale', round(sc, 3), {k: len(v['i']) for k, v in mo.items()})

def _ss(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

def jaw(src, dst, kc, kn, ka):
    # 베스 게임 몸 좌표(입 y≈6.99, 턱 끝 y≈6.64, 앞 z≈1.0). 목(y<6.5)·뒤통수는 안 움직임
    D = json.load(open(src)); m = next(x for x in D['meshes'] if x['name'] == 'body')
    P = np.array(m['pos'], float); Q = P.copy()
    x, y, z = P[:, 0], P[:, 1], P[:, 2]
    neck = _ss(y, 6.42, 6.62)                 # 목 아래로는 0
    front = _ss(z, 0.15, 0.6)                 # 얼굴 앞·옆(뒤통수 0)
    head = (y < 7.2) * neck * front
    # ① 턱 끝 올림: 입 아래부터 턱 끝으로 갈수록 위로(턱 밑 면도 같이)
    wc = _ss(y, 6.98, 6.66) * head * np.exp(-(x / .42) ** 2)
    Q[:, 1] += kc * .055 * wc
    Q[:, 2] -= kc * .012 * wc
    # ② 턱선 좁힘: 광대 아래~턱 끝, 옆으로 갈수록 안쪽
    wn = _ss(y, 7.08, 6.75) * head
    Q[:, 0] -= kn * .075 * wn * np.tanh(x / .3) * np.clip(np.abs(x) / .55, 0, 1)
    # ③ 턱 각 둥글게: 귀 아래 턱 모서리를 안·위로
    wa = np.exp(-(((np.abs(x) - .5) / .16) ** 2 + ((y - 6.74) / .12) ** 2 + ((z - .55) / .3) ** 2)) * neck
    Q[:, 0] -= ka * .05 * wa * np.sign(x)
    Q[:, 1] += ka * .025 * wa
    T = np.array(m['idx']).reshape(-1, 3)
    def vnorm(X):
        fn = np.cross(X[T[:, 1]] - X[T[:, 0]], X[T[:, 2]] - X[T[:, 0]])
        VN = np.zeros_like(X)
        for j in range(3): np.add.at(VN, T[:, j], fn)
        return VN / (np.linalg.norm(VN, axis=1, keepdims=True) + 1e-12)
    DN = vnorm(Q) - vnorm(P)
    N = np.array(m['n'], float).reshape(-1, 3)
    mv = np.abs(Q - P).max(1) > 1e-5
    N[mv] += DN[mv]; N[mv] /= np.linalg.norm(N[mv], axis=1, keepdims=True)
    m['pos'] = [[round(float(a), 5) for a in q] for q in Q]
    m['n'] = [round(float(a), 2) for a in N.ravel()]
    json.dump(D, open(dst, 'w'), separators=(',', ':'))
    print(dst, 'jaw', kc, kn, ka, '움직인 점', int(mv.sum()), '최대', round(float(np.abs(Q - P).max()), 4))

# 안어색 다듬기(감독판 베스, 2026-12-14): 입꼬리 아래 그늘(MAR)·아랫입술 밑 가로 골(MENT)·턱선·턱 밑 윤곽(3D)을 편다
MAR = [[(260, 470), (232, 540), (222, 615)]]
MAR += [[(2 * CX - x, y) for x, y in MAR[0]]]
MENT = [[(285, 572), (352, 580), (419, 572)]]

def _segw(nx, ny, lines, sig):
    from nasolabial import seg_d
    d = min(seg_d((nx, ny), a, b) for L in lines for a, b in zip(L, L[1:]))
    return math.exp(-(d / sig) ** 2)

def smooth(src, dst, km, kt, kj, it=12):
    D = json.load(open(src)); m = next(x for x in D['meshes'] if x['name'] == 'body')
    P = np.array(m['pos'], float); n = len(P)
    key = {}; g = np.zeros(n, int)
    for i, p in enumerate(P): g[i] = key.setdefault((round(p[0], 4), round(p[1], 4), round(p[2], 4)), len(key))
    G = len(key); W = np.zeros(G); Q = np.zeros((G, 3))
    for i in range(n): Q[g[i]] = P[i]
    for i, (u, v) in enumerate(m['uv']):
        nx, ny = rot(u, v)
        if not (-60 < nx < 860 and 300 < ny < 820): continue
        lipd = ((nx - CX) / 100) ** 2 + ((ny - 455) / 52) ** 2
        w = max(km * _segw(nx, ny, MAR, 38), kt * _segw(nx, ny, MENT, 30)) * min(1, max(0, (lipd - 1) / .4))
        W[g[i]] = max(W[g[i]], w)
    x, y, z = Q[:, 0], Q[:, 1], Q[:, 2]
    # 턱선·턱 밑: 아래턱 윤곽 띠(옆·아래), 목 아래로는 안 감
    wj = _ss(y, 6.42, 6.58) * (1 - _ss(y, 6.86 + .14 * _ss(np.abs(x), .28, .4), 6.98 + .14 * _ss(np.abs(x), .28, .4))) * _ss(z, 0.15, 0.5) * (1 - np.exp(-(x / .1) ** 2) * _ss(y, 6.72, 6.8))
    skin = np.zeros(G)   # 입 안쪽 면(UV 섬이 얼굴 왼쪽 멀리, nx<-1500)은 빼기
    for i, (u, v) in enumerate(m['uv']):
        if rot(u, v)[0] > -1500: skin[g[i]] = 1
    W = np.maximum(W, kj * wj * skin)
    idx = np.array(m['idx']).reshape(-1, 3); T = g[idx]
    nb = [set() for _ in range(G)]
    for a, b, c in T: nb[a] |= {b, c}; nb[b] |= {a, c}; nb[c] |= {a, b}
    Q0 = Q.copy(); act = np.where(W > 0.01)[0]
    for _ in range(int(it)):
        for lam in (0.6, -0.62):
            L = np.array([Q[list(nb[i])].mean(0) - Q[i] for i in act])
            Q[act] += (lam * W[act])[:, None] * L
    def vnorm(X):
        fn = np.cross(X[T[:, 1]] - X[T[:, 0]], X[T[:, 2]] - X[T[:, 0]])
        VN = np.zeros((G, 3))
        for j in range(3): np.add.at(VN, T[:, j], fn)
        return VN / (np.linalg.norm(VN, axis=1, keepdims=True) + 1e-12)
    DN = vnorm(Q) - vnorm(Q0)
    N = np.array(m['n'], float).reshape(-1, 3)
    for i in range(n):
        if W[g[i]] > 0.01: m['pos'][i] = [round(float(a), 5) for a in Q[g[i]]]
        if np.abs(DN[g[i]]).max() > 1e-4:
            v = N[i] + DN[g[i]]; N[i] = v / (np.linalg.norm(v) + 1e-12)
    m['n'] = [round(float(a), 2) for a in N.ravel()]
    json.dump(D, open(dst, 'w'), separators=(',', ':'))
    print(dst, 'smooth', km, kt, kj, it, '점', len(act), '최대', round(float(np.abs(Q - Q0).max()), 4))

def tex2(src, dst, km, kt, s1=3.0, s2=22.0):
    # 입꼬리 아래·아랫입술 밑 띠의 명암 단을 고르게(잔결은 둠)
    from PIL import Image
    from scipy.ndimage import gaussian_filter
    from nasolabial import seg_d
    A = np.asarray(Image.open(src).convert('RGB'), float); S = A.shape[0]; r = S / 1024
    nx, ny = _grid(S)
    def band(lines, sig):
        d = np.full(nx.shape, 1e9)
        for L in lines:
            for (ax, ay), (bx, by) in zip(L, L[1:]):
                dx, dy = bx - ax, by - ay
                t = np.clip(((nx - ax) * dx + (ny - ay) * dy) / (dx * dx + dy * dy), 0, 1)
                d = np.minimum(d, np.hypot(nx - ax - t * dx, ny - ay - t * dy))
        return np.exp(-(d / sig) ** 2)
    lip = ((nx - CX) / 104) ** 2 + ((ny - 455) / 56) ** 2
    M = np.maximum(km * band(MAR, 45), kt * band(MENT, 34)) * np.clip((lip - 1) / .35, 0, 1)
    M[(nx < -60) | (nx > 860) | (ny < 300) | (ny > 820)] = 0
    ok = (lip > 1.15).astype(float)
    def lp(X, s):
        w = gaussian_filter(ok, s * r) + 1e-6
        return np.stack([gaussian_filter(X[..., c] * ok, s * r) for c in range(3)], -1) / w[..., None]
    out = A + M[..., None] * (lp(A, s2) - lp(A, s1))
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(dst, quality=92)
    print(dst, 'tex2 최대 변화', round(float(np.abs(out - A).max()), 1))

def undereye(src, dst, k, s2=26.0):
    # 눈 밑 다크서클: 아래 눈꺼풀 밑 반달 띠의 어두운 명암만 둘레 평균으로(눈·속눈썹 자리는 안 건드림)
    from PIL import Image
    from scipy.ndimage import gaussian_filter
    A = np.asarray(Image.open(src).convert('RGB'), float); S = A.shape[0]; r = S / 1024
    nx, ny = _grid(S)
    M = np.zeros(nx.shape)
    for cx in (172, 2 * CX - 172):
        eye = ((nx - cx) / 92) ** 2 + ((ny - 88) / 30) ** 2
        cres = np.exp(-(((nx - cx) / 95) ** 2 + ((ny - 140) / 32) ** 2))
        M = np.maximum(M, cres * np.clip((eye - 1) / .5, 0, 1))
    M *= k
    ok = (M < .9 * k + 1).astype(float)
    lo = np.stack([gaussian_filter(A[..., c], s2 * r) for c in range(3)], -1)
    hi = np.stack([gaussian_filter(A[..., c], 2.5 * r) for c in range(3)], -1)
    d = lo - hi
    out = A + M[..., None] * np.clip(d, 0, None)   # 둘레보다 어두운 만큼만 밝힘
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(dst, quality=92)
    print(dst, 'undereye', k, '최대 변화', round(float(np.abs(out - A).max()), 1))

def teeth(srcj, dstj, srct, dstt, gain, flat, back):
    # 이: 그림의 흰 이 부분을 밝게(gain)·그늘 고르게(flat, 0~1), 이 전체를 뒤로(back, 단위 dm, 입술 사이로 덜 보이게)
    from PIL import Image
    from scipy.ndimage import gaussian_filter
    A = np.asarray(Image.open(srct).convert('RGB'), float)
    mx, mn = A.max(2), A.min(2)
    W = np.clip((mx - 40) / 40, 0, 1) * np.clip(1 - (mx - mn) / 60, 0, 1)   # 채도 낮고 밝은 곳 = 이(잇몸 빨강은 뺌)
    W = gaussian_filter(W, 1.2)
    L = A.mean(2, keepdims=True)
    Lf = L + flat * (np.clip(gaussian_filter(L[..., 0], 6)[..., None], L, None) - L)
    ivory = np.array([1.0, .97, .9])
    out = A * (1 - W[..., None]) + W[..., None] * np.clip(Lf * gain * ivory, 0, 255)
    import os
    if os.path.islink(dstt): os.remove(dstt)   # princess 출력의 teeth.jpg는 room1009/outfits/teeth.jpg(케이) 바로가기: 그 파일을 덮어쓰지 않게
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(dstt, quality=92)
    D = json.load(open(srcj))
    if back:
        m = next(x for x in D['meshes'] if x['name'] == 'teeth')
        m['pos'] = [[p[0], p[1], round(p[2] - back, 5)] for p in m['pos']]
    json.dump(D, open(dstj, 'w'), separators=(',', ':'))
    print(dstt, 'teeth', gain, flat, back)

def teeth2(srcj, dstj, srct, dstt, white, keep, warm, nfwd, up, back, down=0.0):
    # down: 아랫니를 아래로(dm, 입술 사이로 보이는 흰 띠가 가늘어짐)
    # 이(배스얼굴2): 그림의 이 부분을 흰색(white 0~255)으로 칠하고 그늘은 keep(0~1)만큼만 남김, warm(0~1) 상아색,
    # 법선을 앞쪽으로(nfwd 0~1: 입 안이라 빛을 못 받아 회색으로 찍힘 → 얼굴처럼 빛을 받게), 윗니를 위로(up dm: 입술 뒤로 숨어 가늘게 보임), 이 전체 뒤로(back dm)
    from PIL import Image
    from scipy.ndimage import gaussian_filter
    import os
    A = np.asarray(Image.open(srct).convert('RGB'), float)
    mx, mn = A.max(2), A.min(2)
    W = gaussian_filter(np.clip((mx - 40) / 40, 0, 1) * np.clip(1 - (mx - mn) / 60, 0, 1), 1.2)
    L = A.mean(2); Lm = np.maximum(gaussian_filter(L, 8), 1); sh = np.clip(L / Lm, .5, 1.1)
    col = np.array([1.0, 1 - .06 * warm, 1 - .2 * warm]) * white
    T_ = (1 - keep + keep * sh)[..., None] * col
    out = A * (1 - W[..., None]) + W[..., None] * T_
    if os.path.islink(dstt): os.remove(dstt)
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(dstt, quality=94)
    D = json.load(open(srcj)); m = next(x for x in D['meshes'] if x['name'] == 'teeth')
    P = np.array(m['pos'], float); mo = m['morph']['mouth-open']
    low = np.zeros(len(P), bool); low[np.array(mo['i'])[np.abs(np.array(mo['d']).reshape(-1, 3)).max(1) > 1e-3]] = True
    P[~low, 1] += up; P[low, 1] -= down; P[:, 2] -= back
    T = np.array(m['idx']).reshape(-1, 3)
    fn = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); VN = np.zeros_like(P)
    for j in range(3): np.add.at(VN, T[:, j], fn)
    VN /= np.linalg.norm(VN, axis=1, keepdims=True) + 1e-12
    VN = VN * (1 - nfwd) + nfwd * np.array([0, .35, .94]); VN /= np.linalg.norm(VN, axis=1, keepdims=True) + 1e-12
    m['pos'] = np.round(P, 5).tolist(); m['n'] = np.round(VN, 2).ravel().tolist(); m['tex'] = os.path.basename(dstt)
    json.dump(D, open(dstj, 'w'), separators=(',', ':'))
    print(dstt, 'teeth2', white, keep, warm, nfwd, up, back)

def ear(src, dst, top, scale, flat):
    # 귀: 위쪽 뾰족한 끝을 둥글게(top 0~1: 귀 가운데보다 위를 눌러 줄임), 크기(scale, 귀 뿌리 기준), 머리에 붙이기(flat 0~1)
    D = json.load(open(src)); m = next(x for x in D['meshes'] if x['name'] == 'body')
    P = np.array(m['pos'], float); U = np.array(m['uv'], float); Q = P.copy()
    for sg, vc in ((1, .63), (-1, .35)):
        du = np.hypot(U[:, 0] - .853, U[:, 1] - vc)
        w = np.clip((.05 - du) / .02, 0, 1) * (P[:, 0] * sg > .5) * (P[:, 1] > 7.05) * (P[:, 1] < 7.95)
        if w.sum() < 5: print('ear side', sg, '못 찾음'); continue
        core = w > .99
        c = P[core].mean(0); xr = np.percentile(np.abs(P[core, 0]), 15) * sg   # 귀 뿌리 x
        r = Q[:, :]
        # 위 끝 둥글게
        h = P[core, 1].max() - c[1]
        t = np.clip((P[:, 1] - c[1]) / h, 0, 1)
        dy = -(P[:, 1] - c[1]) * top * .35 * t * t
        Q[:, 1] += w * dy
        # 크기: 뿌리 가운데 기준
        piv = np.array([xr, c[1], c[2]])
        Q += w[:, None] * (piv + (Q - piv) * scale - Q)
        # 붙이기: 뿌리보다 바깥으로 나온 만큼 줄임
        out_ = (Q[:, 0] - xr) * sg
        Q[:, 0] -= w * sg * np.clip(out_, 0, None) * flat
    T = np.array(m['idx']).reshape(-1, 3)
    def vnorm(X):
        fn = np.cross(X[T[:, 1]] - X[T[:, 0]], X[T[:, 2]] - X[T[:, 0]])
        VN = np.zeros_like(X)
        for j in range(3): np.add.at(VN, T[:, j], fn)
        return VN / (np.linalg.norm(VN, axis=1, keepdims=True) + 1e-12)
    DN = vnorm(Q) - vnorm(P); N = np.array(m['n'], float).reshape(-1, 3)
    mv = np.abs(Q - P).max(1) > 1e-6
    N[mv] += DN[mv]; N[mv] /= np.linalg.norm(N[mv], axis=1, keepdims=True)
    m['pos'] = [[round(float(a), 5) for a in q] for q in Q]; m['n'] = [round(float(a), 2) for a in N.ravel()]
    json.dump(D, open(dst, 'w'), separators=(',', ':'))
    print(dst, 'ear', top, scale, flat, '움직인 점', int(mv.sum()), '최대', round(float(np.abs(Q - P).max()), 4))

def earskin(srcj, srct, dstt, out_min=0.012):
    # 귀를 머리카락 밖으로(배스얼굴2, 사용자 요청): 피부 그림의 두피 칠(머리카락 색)이 귀 위쪽까지 덮여 귀가 머리카락에 묻혀 보였다.
    # 귀 면(귀 뿌리보다 out_min dm 넘게 나온 점의 세모)의 UV 자리에서 머리카락 색 픽셀을 귀 살색으로 바꾼다
    from PIL import Image, ImageDraw
    from scipy.ndimage import gaussian_filter, binary_dilation
    D = json.load(open(srcj)); m = next(x for x in D['meshes'] if x['name'] == 'body')
    P = np.array(m['pos'], float); U = np.array(m['uv'], float); T = np.array(m['idx']).reshape(-1, 3)
    A = np.asarray(Image.open(srct).convert('RGB'), float); H, W = A.shape[:2]
    mk = Image.new('L', (W, H), 0); dr = ImageDraw.Draw(mk)
    for sg, vc in ((1, .63), (-1, .35)):
        du = np.hypot(U[:, 0] - .853, U[:, 1] - vc)
        e = (du < .05) & (P[:, 0] * sg > .5) & (P[:, 1] > 7.05) & (P[:, 1] < 7.95)
        xr = np.percentile(np.abs(P[e & (du < .03), 0]), 15)
        e &= (np.abs(P[:, 0]) - xr) > out_min
        for t in T[e[T].sum(1) >= 2]: dr.polygon([(U[i, 0] * W, (1 - U[i, 1]) * H) for i in t], fill=255)
    M = np.asarray(mk) > 0
    hair = (A[..., 0] - A[..., 2] > 45) & (A.mean(2) < 150)          # 갈색·어두움 = 두피 칠
    skin = M & ~binary_dilation(hair, iterations=3)
    col = np.median(A[skin], 0) if skin.sum() > 50 else np.array([225., 180., 160.])
    w = gaussian_filter((M & binary_dilation(hair, iterations=2)).astype(float), 1.5)
    tex = (A.mean(2, keepdims=True) - gaussian_filter(A.mean(2), 3)[..., None]) * .15   # 결 조금 남김
    out = A * (1 - w[..., None]) + w[..., None] * (col * .97 + tex)
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(dstt, quality=92)
    print(dstt, 'earskin 귀 픽셀', int(M.sum()), '바꾼 픽셀', int((w > .5).sum()), '살색', col.round())

def lowlash(src, dst, k):
    # 아래 속눈썹 짧게: 아래 속눈썹 조각(눈 가운데보다 아래)을 뿌리 쪽으로 k배로 줄임(회색으로 길게 처져 눈 밑 그늘처럼 보임)
    D = json.load(open(src)); M = {m['name']: m for m in D['meshes']}
    L = np.array(M['lashes']['pos'], float); E = np.array(M['eyes']['pos'], float)
    idx = np.array(M['lashes']['idx']).reshape(-1, 3)
    par = list(range(len(L)))
    def f(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for a, b, c in idx: par[f(a)] = f(b); par[f(b)] = f(c)
    comp = np.array([f(i) for i in range(len(L))])
    ey = E[:, 1].min() / 2 + E[:, 1].max() / 2
    low = np.zeros(len(L), bool)
    for c in set(comp):
        s_ = comp == c
        if L[s_, 1].mean() < ey - .004: low |= s_
    Q = L.copy()
    for i in np.where(low)[0]:
        nb = low & (np.abs(L[:, 0] - L[i, 0]) < .025)
        r = np.argmax(L[nb, 1]); R = L[nb][r]
        Q[i, 1] = R[1] + (L[i, 1] - R[1]) * k; Q[i, 2] = R[2] + (L[i, 2] - R[2]) * k
    M['lashes']['pos'] = [[round(float(a), 5) for a in q] for q in Q]
    json.dump(D, open(dst, 'w'), separators=(',', ':'))
    print(dst, 'lowlash', k, '아래 점', int(low.sum()), '/', len(L))

if __name__ == '__main__':
    c, a = sys.argv[1], sys.argv[2:]
    if c == 'skin': skin(a[0], a[1], *(float(x) for x in a[2:]))
    elif c == 'blush': blush(a[0], a[1], float(a[2]))
    elif c == 'morph': morph(*a[:3])
    elif c == 'jaw': jaw(a[0], a[1], *(float(x) for x in a[2:5]))
    elif c == 'smooth': smooth(a[0], a[1], *(float(x) for x in a[2:6]))
    elif c == 'lowlash': lowlash(a[0], a[1], float(a[2]))
    elif c == 'undereye': undereye(a[0], a[1], float(a[2]))
    elif c == 'teeth': teeth(a[0], a[1], a[2], a[3], *(float(x) for x in a[4:7]))
    elif c == 'teeth2': teeth2(a[0], a[1], a[2], a[3], *(float(x) for x in a[4:11]))
    elif c == 'earskin': earskin(a[0], a[1], a[2], *(float(x) for x in a[3:4]))
    elif c == 'ear': ear(a[0], a[1], *(float(x) for x in a[2:5]))
    elif c == 'tex2': tex2(a[0], a[1], *(float(x) for x in a[2:6]))
