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

if __name__ == '__main__':
    c, a = sys.argv[1], sys.argv[2:]
    if c == 'skin': skin(a[0], a[1], *(float(x) for x in a[2:]))
    elif c == 'blush': blush(a[0], a[1], float(a[2]))
    elif c == 'morph': morph(*a[:3])
    elif c == 'jaw': jaw(a[0], a[1], *(float(x) for x in a[2:5]))
