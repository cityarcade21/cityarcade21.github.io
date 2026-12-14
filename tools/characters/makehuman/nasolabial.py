# 팔자주름 펴기(2026-12-13 케이배스 팔자주름개선1).
# 콧방울 옆 → 입꼬리 바깥으로 내려오는 띠의 점을 Taubin(λ/μ) 방식으로 펴서 접힌 그늘을 없앤다(볼이 꺼지지 않게).
# 점은 MakeHuman 공통 그림 좌표(UV)로 고르므로 케이·베스, 게임용(약 3.7천 점)·Room1009 고해상(1.5만 점) 모두 같은 방식.
# 원인은 대부분 텍스처: 코·입 둘레는 밝고 볼은 어두워 그 밝기 경계가 선처럼 보임 → tex로 그 띠의 명암 단을 고르게 함.
# python3 nasolabial.py <입력.json> <출력.json> [세기 0~1] [횟수] [폭] [--dbg 그림.png]   (모양)
# python3 nasolabial.py spots <입력.jpg> <출력.jpg> [어두운 정도 7] [둘레 반경 10]   (작은 점 자국, 딥다크)
# python3 nasolabial.py tex <입력.jpg> <출력.jpg> [세기] [폭] [잔결] [평균] [입술 가로 반폭]               (텍스처)
import json, sys, math
import numpy as np

def rot(u, v):
    # 텍스처 얼굴 부분을 시계 방향으로 돌린 그림 좌표(정면 얼굴처럼 보이게, 단위: 텍스처 1px = 5)
    x, y = u * 1024, (1 - v) * 1024
    return 800 - (y - 440) * 5, (x - 840) * 5

CX = 352
LEFT = [(268, 280), (245, 370), (228, 460), (232, 545)]   # 그림 왼쪽 팔자 선(콧방울 옆 → 입꼬리 바깥 아래)
SIDES = [LEFT, [(2 * CX - x, y) for x, y in LEFT]]

def seg_d(p, a, b):
    ax, ay = a; bx, by = b; px, py = p
    dx, dy = bx - ax, by - ay
    t = max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)

def weight(u, v, sig):
    nx, ny = rot(u, v)
    if not (0 < nx < 800 and 0 < ny < 750): return 0.0
    d = min(seg_d((nx, ny), a, b) for L in SIDES for a, b in zip(L, L[1:]))
    w = math.exp(-(d / sig) ** 2)
    # 입술·코는 건드리지 않음
    if ((nx - CX) / 92) ** 2 + ((ny - 452) / 40) ** 2 < 1: w = 0
    if ((nx - CX) / 70) ** 2 + ((ny - 285) / 45) ** 2 < 1: w = 0
    return w

def run(src, dst, k=0.8, it=6, sig=55, dbg=None):
    D = json.load(open(src))
    m = next(x for x in D['meshes'] if x['name'] == 'body')
    P = np.array(m['pos'], float); n = len(P)
    key = {}; g = np.zeros(n, int)
    for i, p in enumerate(P):
        g[i] = key.setdefault((round(p[0], 4), round(p[1], 4), round(p[2], 4)), len(key))
    G = len(key)
    W = np.zeros(G)
    for i, (u, v) in enumerate(m['uv']): W[g[i]] = max(W[g[i]], weight(u, v, sig))
    W *= k
    idx = np.array(m['idx']).reshape(-1, 3)
    T = g[idx]
    nb = [set() for _ in range(G)]
    for a, b, c in T:
        nb[a] |= {b, c}; nb[b] |= {a, c}; nb[c] |= {a, b}
    Q = np.zeros((G, 3))
    for i in range(n): Q[g[i]] = P[i]
    act = np.where(W > 0.01)[0]
    for _ in range(it):
        for lam in (0.6, -0.62):
            L = np.array([Q[list(nb[i])].mean(0) - Q[i] for i in act])
            Q[act] += (lam * W[act])[:, None] * L
    # 법선: 원래 법선에 "모양이 바뀐 만큼"만 더함(새로 계산해 바꾸면 원래 법선과 어긋나 얼룩이 생김, 픽시 턱)
    Q0 = Q.copy(); Q0[g] = P
    def vnorm(X):
        fn = np.cross(X[T[:, 1]] - X[T[:, 0]], X[T[:, 2]] - X[T[:, 0]])
        VN = np.zeros((G, 3))
        for j in range(3): np.add.at(VN, T[:, j], fn)
        return VN / (np.linalg.norm(VN, axis=1, keepdims=True) + 1e-12)
    DN = vnorm(Q) - vnorm(Q0)
    N = np.array(m['n'], float).reshape(-1, 3) if 'n' in m else None
    moved = 0
    for i in range(n):
        if W[g[i]] > 0.01:
            m['pos'][i] = [round(float(x), 5) for x in Q[g[i]]]; moved += 1
        if N is not None and np.abs(DN[g[i]]).max() > 1e-4:
            v = N[i] + DN[g[i]]; N[i] = v / (np.linalg.norm(v) + 1e-12)
    if N is not None: m['n'] = [round(float(x), 2) for x in N.ravel()]
    json.dump(D, open(dst, 'w'), separators=(',', ':'))
    print(dst, '움직인 점', moved, '최대 이동', round(float(np.abs(Q - np.array([P[np.where(g == j)[0][0]] for j in range(G)])).max()), 4))
    if dbg:
        from PIL import Image, ImageDraw
        im = Image.new('RGB', (800, 750), 'white'); dr = ImageDraw.Draw(im)
        for i, (u, v) in enumerate(m['uv']):
            nx, ny = rot(u, v)
            if 0 < nx < 800 and 0 < ny < 750:
                w = W[g[i]] / max(k, 1e-6); dr.ellipse((nx - 4, ny - 4, nx + 4, ny + 4), fill=(int(255 * w), 0, int(255 * (1 - w))))
        for L in SIDES: dr.line(L, fill=(0, 160, 0), width=2)
        im.save(dbg)

def tex(src, dst, k=1.0, sig=60, s1=3.0, s2=12.0, lr=100):
    # 팔자 띠의 밝기 단(코·입 둘레는 밝고 볼은 어두움)을 중간 크기로만 고르게 한다: 잔결(s1보다 작은 것)은 그대로,
    # s1~s2 크기의 명암만 s2 평균으로 바꿈. 입술·콧구멍은 평균에 넣지 않음. 텍스처 크기와 상관없이 UV 기준
    from PIL import Image
    from scipy.ndimage import gaussian_filter
    im = Image.open(src).convert('RGB'); S = im.size[0]
    A = np.asarray(im, float)
    ys, xs = np.mgrid[0:S, 0:S]
    u, v = xs / S, 1 - ys / S
    nx, ny = rot(u, v)
    d = np.full(xs.shape, 1e9)
    for L in SIDES:
        for (ax, ay), (bx, by) in zip(L, L[1:]):
            dx, dy = bx - ax, by - ay
            t = np.clip(((nx - ax) * dx + (ny - ay) * dy) / (dx * dx + dy * dy), 0, 1)
            d = np.minimum(d, np.hypot(nx - ax - t * dx, ny - ay - t * dy))
    lip = ((nx - CX) / lr) ** 2 + ((ny - 452) / 48) ** 2
    nose = ((nx - CX) / 72) ** 2 + ((ny - 290) / 40) ** 2
    M = np.exp(-(d / sig) ** 2) * np.clip((lip - 1) / .35, 0, 1) * np.clip((nose - 1) / .5, 0, 1)
    M[(nx < 0) | (nx > 800) | (ny < 0) | (ny > 750)] = 0
    M *= k
    ok = ((lip > 1.15) & (nose > 1.2)).astype(float)
    r = S / 1024
    def lp(X, s):
        w = gaussian_filter(ok, s * r)
        return np.stack([gaussian_filter(X[..., c] * ok, s * r) for c in range(3)], -1) / (w[..., None] + 1e-6)
    out = A + M[..., None] * (lp(A, s2) - lp(A, s1))
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(dst, quality=92)
    print(dst, '텍스처 띠 최대 변화', round(float(np.abs(out - A).max()), 1))

def spots(src, dst, th=7.0, rad=10.0):
    # 볼·콧방울 옆의 작은 어두운 점 자국 지우기(딥다크): 둘레 평균보다 th 이상 어두운 점을 둘레 평균 색으로 메움.
    # 눈·입술·콧구멍은 건드리지 않음. 좌표는 rot() 얼굴 그림 기준
    from PIL import Image
    from scipy.ndimage import gaussian_filter, binary_dilation
    im = Image.open(src).convert('RGB'); S = im.size[0]; r = S / 1024
    A = np.asarray(im, float)
    ys, xs = np.mgrid[0:S, 0:S]
    nx, ny = rot(xs / S, 1 - ys / S)
    face = (nx > 40) & (nx < 760) & (ny > 190) & (ny < 700)
    lip = ((nx - CX) / 128) ** 2 + ((ny - 452) / 72) ** 2 < 1
    nos = (((nx - 312) / 30) ** 2 + ((ny - 298) / 24) ** 2 < 1) | (((nx - 398) / 30) ** 2 + ((ny - 298) / 24) ** 2 < 1)
    ok = (face & ~lip & ~nos).astype(float)
    Lm = A.mean(2)
    w = gaussian_filter(ok, rad * r) + 1e-6
    bg = np.stack([gaussian_filter(A[..., c] * ok, rad * r) / w for c in range(3)], -1)
    D = bg.mean(2) - Lm
    sp = (D > th) & (ok > 0)
    sp = binary_dilation(sp, iterations=max(1, int(round(r))))
    M = gaussian_filter(sp.astype(float), 1.0 * r) * ok
    M = np.clip(M * 1.6, 0, 1)
    out = A * (1 - M[..., None]) + bg * M[..., None]
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(dst, quality=92)
    print(dst, '점 자국 픽셀', int(sp.sum()))

if __name__ == '__main__':
    if sys.argv[1] == 'spots':
        a = sys.argv[2:]; spots(a[0], a[1], *(float(x) for x in a[2:])); sys.exit()
    if sys.argv[1] == 'tex':
        a = sys.argv[2:]; tex(a[0], a[1], *(float(x) for x in a[2:])); sys.exit()
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    dbg = sys.argv[sys.argv.index('--dbg') + 1] if '--dbg' in sys.argv else None
    if dbg in a: a.remove(dbg)
    run(a[0], a[1], float(a[2]) if len(a) > 2 else 0.8, int(a[3]) if len(a) > 3 else 6, float(a[4]) if len(a) > 4 else 55, dbg)
