# K 옷 만들기 공용 도구 (2026-12-04, Room1009 옷 100벌)
# 남의 옷 파일을 쓰지 않고, K 몸의 단면을 재서 옷 모양을 직접 짠다(라이선스 걱정 없음).
# 단위: 모델 단위(0.1m). y 위, z 앞.
import json
from collections import defaultdict
import numpy as np
from scipy.spatial import ConvexHull, cKDTree

ARMB = ('upperarm', 'lowerarm', 'lowertwist', 'hand', 'thumb', 'index', 'middle', 'ring', 'pinky')   # lowertwist: 새 고해상도 몸의 아래팔 비틀림 뼈(2026-12-06). 빠지면 아래팔이 몸통 단면에 섞여 옷이 프릴처럼 벌어진다


class Body:
    def __init__(self, M):
        self.M = M
        self.bn = [b['name'] for b in M['bones']]; self.NB = len(self.bn)
        b = next(m for m in M['meshes'] if m['name'] == 'body'); self.mesh = b
        self.P = np.array(b['pos'], float); self.F = np.array(b['idx']).reshape(-1, 3)
        I = np.array(b['skinIndex']).reshape(-1, 4); W = np.array(b['skinWeight'], float).reshape(-1, 4)
        self.D = np.zeros((len(I), self.NB)); np.add.at(self.D, (np.arange(len(I))[:, None], I), W)
        self.isarm = self.bonew(ARMB) > 0.5
        self.ishead = self.bonew(('neck', 'head')) > 0.5
        fn = np.cross(self.P[self.F[:, 1]] - self.P[self.F[:, 0]], self.P[self.F[:, 2]] - self.P[self.F[:, 0]])
        N = np.zeros_like(self.P)
        for k in range(3): np.add.at(N, self.F[:, k], fn)
        g = np.unique(np.round(self.P, 4), axis=0, return_inverse=True)[1].ravel()
        acc = np.zeros((g.max() + 1, 3)); np.add.at(acc, g, N); N = acc[g]
        self.N = N / (np.linalg.norm(N, axis=1)[:, None] + 1e-12)
        self.tree = cKDTree(self.P)

    def bonew(self, prefixes):
        sel = np.array([any(n.startswith(p) for p in prefixes) for n in self.bn])
        return self.D[:, sel].sum(1)

    def bone(self, name):
        return next(b for b in self.M['bones'] if b['name'] == name)

    def section(self, y, exclude_arms=True, xmin=None, xmax=None):
        """높이 y의 몸 단면 점들(x,z). 팔·손은 뺀다."""
        F = self.F
        if exclude_arms: F = F[~self.isarm[F].any(1)]
        Y = self.P[F, 1]; F = F[(Y.min(1) <= y) & (Y.max(1) >= y)]
        pts = []
        for a, b in ((0, 1), (1, 2), (2, 0)):
            pa, pb = self.P[F[:, a]], self.P[F[:, b]]
            ok = (pa[:, 1] - y) * (pb[:, 1] - y) <= 0
            t = (y - pa[ok, 1]) / np.where(np.abs(pb[ok, 1] - pa[ok, 1]) < 1e-9, 1, pb[ok, 1] - pa[ok, 1])
            q = pa[ok] + (pb[ok] - pa[ok]) * t[:, None]; pts.append(q[:, [0, 2]])
        pts = np.concatenate(pts) if pts else np.zeros((0, 2))
        if xmin is not None: pts = pts[pts[:, 0] >= xmin]
        if xmax is not None: pts = pts[pts[:, 0] <= xmax]
        return pts

    def closest(self, X, k=8):
        """점마다 가장 가까운 몸 점들의 묶음값을 거리로 섞는다(옷 뼈 묶음값)."""
        d, i = self.tree.query(X, k=k)
        w = 1 / (d + 1e-3) ** 2; w /= w.sum(1)[:, None]
        return np.einsum('nk,nkb->nb', w, self.D[i])


def hull_radius(pts, c, th):
    """2D 볼록 껍질을 중심 c에서 각도 th(0=앞 z+, 90°=왼쪽 x+) 방향으로 잰 거리."""
    h = ConvexHull(pts); V = pts[h.vertices]; E = np.roll(V, -1, 0)
    out = np.zeros(len(th))
    for j, t in enumerate(th):
        d = np.array([np.sin(t), np.cos(t)]); best = 0
        for a, b in zip(V, E):
            # c + s d = a + u (b-a)
            M = np.array([d, a - b]).T
            if abs(np.linalg.det(M)) < 1e-12: continue
            s, u = np.linalg.solve(M, a - c)
            if s > 0 and -1e-6 <= u <= 1 + 1e-6: best = max(best, s)
        out[j] = best
    return out


def smooth_rows(A, it, wrap=True):
    for _ in range(it):
        if wrap: A = 0.5 * A + 0.25 * (np.roll(A, 1, -1) + np.roll(A, -1, -1))
        else: A[..., 1:-1] = 0.5 * A[..., 1:-1] + 0.25 * (A[..., 2:] + A[..., :-2])
    return A


def top_weights(W, NB):
    top = np.argsort(-W, axis=1)[:, :4]; tw = np.take_along_axis(W, top, 1); tw = np.clip(tw, 0, None)
    tw /= tw.sum(1)[:, None] + 1e-12
    return top, tw


def vnormals(X, F):
    fn = np.cross(X[F[:, 1]] - X[F[:, 0]], X[F[:, 2]] - X[F[:, 0]]); N = np.zeros_like(X)
    for k in range(3): np.add.at(N, F[:, k], fn)
    g = np.unique(np.round(X, 4), axis=0, return_inverse=True)[1].ravel()   # 그림 이음매에서 끊기지 않게
    acc = np.zeros((g.max() + 1, 3)); np.add.at(acc, g, N); N = acc[g]
    return N / (np.linalg.norm(N, axis=1)[:, None] + 1e-12)


def grid_mesh(X, U, V, closed_u=True):
    """X[r][c] 격자 → 점·면. closed_u면 c 방향 끝을 이음매 점(같은 위치, u=1)으로 닫는다."""
    R, C = X.shape[:2]
    if closed_u:
        X = np.concatenate([X, X[:, :1]], 1); U = np.concatenate([U, np.ones((R, 1))], 1); V = np.concatenate([V, V[:, :1]], 1); C += 1
    pos = X.reshape(-1, 3); uv = np.stack([U, V], -1).reshape(-1, 2)
    idx = []
    for r in range(R - 1):
        for c in range(C - 1):
            a = r * C + c; b = a + 1; d = a + C; e = d + 1
            idx += [a, d, b, b, d, e]
    return pos, uv, np.array(idx).reshape(-1, 3)


def hide_faces(body, X, F, far=1.2, margin_ring=True, inside=None, arms=False):
    """옷에 덮인 몸 면 번호. 몸 점에서 바깥(법선)으로 쏜 선이 far 안에서 옷에 닿으면 가려진 것."""
    T = X[F]
    e1 = T[:, 1] - T[:, 0]; e2 = T[:, 2] - T[:, 0]
    hidden = np.zeros(len(body.P), bool) if inside is None else inside.copy()   # inside: 옷 안쪽에 들어간 점(옷마다 따로 잰 것)
    skip = body.ishead | (False if arms else body.isarm)
    hidden &= ~skip
    cen = T.mean(1); tr = cKDTree(cen)
    for i, (p, d) in enumerate(zip(body.P, body.N)):
        if skip[i] or hidden[i]: continue
        cand = tr.query_ball_point(p + d * far * 0.5, far * 0.5 + 0.6)
        if not cand: continue
        t0 = T[cand, 0]; a1 = e1[cand]; a2 = e2[cand]
        h = np.cross(d, a2); a = (a1 * h).sum(1); ok = np.abs(a) > 1e-9; f = 1 / np.where(ok, a, 1)
        s = p - t0; u = f * (s * h).sum(1); q = np.cross(s, a1); v = f * (q * d).sum(1); tt = f * (a2 * q).sum(1)
        if (ok & (u >= 0) & (v >= 0) & (u + v <= 1) & (tt > -0.02) & (tt < far)).any(): hidden[i] = True
    fh = hidden[body.F].all(1)
    if margin_ring:   # 보이는 면에 닿은 면 한 줄은 남겨 틈을 막는다
        vis = np.zeros(len(body.P), bool); vis[body.F[~fh].ravel()] = True
        fh &= ~vis[body.F].any(1)
    return np.nonzero(fh)[0]


def runs(ids):
    """[3,4,5,9] → [3,3,9,1] (시작, 개수) 쌍"""
    out = []
    for i in sorted(ids):
        if out and out[-2] + out[-1] == i: out[-1] += 1
        else: out += [int(i), 1]
    return out


def smooth_normals(N, F, it, mask=None):
    """빛 방향만 이웃과 섞어 꺾인 자국을 흐리게(모양은 그대로). mask가 있으면 그 점만"""
    nb = defaultdict(set)
    for a, b, c in F: nb[a] |= {b, c}; nb[b] |= {a, c}; nb[c] |= {a, b}
    L = [np.array(sorted(nb[i])) if nb[i] else np.array([i]) for i in range(len(N))]
    for _ in range(it):
        A = np.array([N[l].mean(0) for l in L]); A = 0.5 * N + 0.5 * A
        if mask is not None: A[~mask] = N[~mask]
        N = A / (np.linalg.norm(A, axis=1)[:, None] + 1e-12)
    return N


def mesh_json(name, pos, uv, idx, W, NB, tex, extra=None, nsmooth=0, nmask=None):
    top, tw = top_weights(W, NB)
    N = vnormals(pos, idx)
    if nsmooth:
        g = np.unique(np.round(pos, 4), axis=0, return_inverse=True)[1].ravel()   # 이음매 점을 하나로 보고 섞는다
        G = np.zeros((g.max() + 1, 3)); np.add.at(G, g, N); Fg = g[idx]
        mk = None
        if nmask is not None: mk = np.zeros(g.max() + 1, bool); mk[g[nmask]] = True
        G = smooth_normals(G / (np.linalg.norm(G, axis=1)[:, None] + 1e-12), Fg, nsmooth, mk); N = G[g]
    m = {'name': name, 'pos': np.round(pos, 4).tolist(), 'uv': np.round(uv, 4).tolist(), 'idx': idx.ravel().tolist(), 'tex': tex,
         'order': 0, 'skinIndex': top.ravel().tolist(), 'skinWeight': np.round(tw, 3).ravel().tolist(), 'n': np.round(N, 2).ravel().tolist()}
    if extra: m.update(extra)
    return m


# ---------------- 공용: 몸통 통, 소매, 치마 묶음값 (2026-12-04, 오프숄더 니트부터 사용)
def torso_tube(B, ytop_of_phi, HEM, OFF, FLARE=0.08, C=60, R=50, top=5.95, sec=None, spow=1.15, hem_ease=0.12, extra_r=None, hang_from=None, hang=0.97, hem_of_phi=None, top_smooth=None, drape=False, backcap=0.0, offz=None, waist=0.0, waist_soft=0.0):
    """높이마다 몸 단면 볼록 껍질로 원통 옷을 짠다. ytop_of_phi(phi): 앞(0)~등(π) 각도별 윗선 높이.
    돌려줌: dict(X 격자, ys, RR 반지름표, cz 중심, th, phi, ytop, s, inside(몸 점이 옷 안쪽인지))"""
    sec = sec or B.section
    ys = np.arange(HEM - 0.2, top + 0.15, 0.1)
    th = np.pi + 2 * np.pi * np.arange(C) / C
    phi = np.abs((th - np.pi) % (2 * np.pi) - np.pi)
    cz = np.array([np.median(B.section(y)[:, 1]) if len(B.section(y)) else np.nan for y in ys])
    for i in range(len(cz) - 2, -1, -1):
        if np.isnan(cz[i]): cz[i] = cz[i + 1]
    cz = np.convolve(np.pad(cz, 3, mode='edge'), np.ones(7) / 7, 'valid')
    RAW = [None] * len(ys)
    for i in range(len(ys) - 1, -1, -1):   # 발목 아래처럼 단면 점이 모자라면 바로 위 줄을 씀(2026-12-10 잭 도포 발목 길이)
        q = sec(ys[i]); RAW[i] = hull_radius(q, np.array([0, cz[i]]), th) if len(q) >= 8 else RAW[i + 1]
    RAW = np.array(RAW)
    RR = np.maximum(smooth_rows(RAW.copy(), 3), RAW)
    for _ in range(10):
        S = RR.copy(); S[1:-1] = 0.5 * RR[1:-1] + 0.25 * (RR[2:] + RR[:-2]); RR = np.maximum(S, RAW)
    if top_smooth:   # (이 높이 위, 횟수): 어깨처럼 단면이 갑자기 좁아지는 곳을 둥글게(살 안으로는 안 들어감)
        y0, it = top_smooth; k = ys > y0
        for _ in range(it):
            S = RR.copy(); S[1:-1] = 0.5 * RR[1:-1] + 0.25 * (RR[2:] + RR[:-2]); RR = np.where(k[:, None], np.maximum(S, RAW), RR)
    RRbody = RR.copy()   # 늘어뜨리기 전(몸을 따라가는) 반지름 — waist에 씀
    if hang_from is not None:   # 넉넉한 옷: 이 높이(가슴)부터 아래로는 천이 늘어져 살을 따라 크게 좁아지지 않는다
        for i in range(np.searchsorted(ys, hang_from) - 1, -1, -1): RR[i] = np.maximum(RR[i], RR[i + 1] * hang)
    if drape and hang_from is not None:   # 2026-12-09 K 의상 19: 큰 옷이 엉덩이를 따라 등 아래가 불룩 튀어나오던 것 고침.
        # ① hang_from 아래는 중심(cz)을 고정해 통 전체가 엉덩이 쪽으로 밀려나지 않게(대신 반지름을 그만큼 늘려 살은 감쌈)
        # ② 각도마다 반지름을 위에서 아래로 '오목 껍질'로 펴서 천이 가슴·날개뼈에서 엉덩이 끝까지 곧게 떨어지게(허리 들어감 없음)
        k0 = np.searchsorted(ys, hang_from); cz0 = cz[k0]; ct = np.cos(th)[None, :]
        RR[:k0 + 1] = RR[:k0 + 1] + (cz[:k0 + 1, None] - cz0) * ct
        RR[:k0 + 1] = np.maximum(RR[:k0 + 1], 0.05); cz = cz.copy(); cz[:k0 + 1] = cz0
        for c in range(RR.shape[1]):
            yy, rr = ys[:k0 + 1], RR[:k0 + 1, c]; hull = []
            for j in range(k0, -1, -1):   # 위에서 아래로 위쪽 껍질(오목 덮개)
                while len(hull) >= 2:
                    a, b = hull[-2], hull[-1]
                    if (yy[b] - yy[a]) * (rr[j] - rr[a]) - (rr[b] - rr[a]) * (yy[j] - yy[a]) <= 0: hull.pop()
                    else: break
                hull.append(j)
            hi = np.array(hull[::-1]); RR[:k0 + 1, c] = np.interp(yy, yy[hi], rr[hi])
        if backcap > 0:   # 2026-12-09: 등판은 날개뼈 높이 반지름 + backcap보다 뒤로 못 나가게(옆에서 등이 곧게). 넘는 엉덩이 살은 아래 morph로 안에 넣음
            wb = np.clip((phi - np.pi / 2) / (np.pi / 4), 0, 1); wb = wb * wb * (3 - 2 * wb)   # 등 쪽(옆에서 45도 뒤부터)은 다 막고 옆구리로 갈수록 풀어 줌
            lim = RR[k0][None, :] + backcap + (1 - wb[None, :]) * 1.0
            RR[:k0 + 1] = np.minimum(RR[:k0 + 1], lim)
    if waist > 0 and hang_from is not None:   # 2026-12-09 K 의상 19: 루즈핏도 허리는 들어가게. 옆(폭 방향)일수록 몸 따라가는 반지름(RRbody)으로 되돌림
        ws = (np.sin(th) ** 2)[None, :] * waist; k0 = np.searchsorted(ys, hang_from)
        tgt = RRbody.copy()
        if waist_soft > 0:   # 자연스럽게: 몸 선을 높이 방향으로 크게 부드럽게 펴서(가우스, waist_soft=높이 단위 폭) 허리는 완만히, 엉덩이 굴곡은 덜 드러나게
            n = int(waist_soft * 30); kx = np.arange(-n, n + 1); g = np.exp(-0.5 * (kx * 0.1 / waist_soft) ** 2); g /= g.sum()
            sm = np.stack([np.convolve(np.pad(RRbody[:, c], n, mode='edge'), g, 'valid') for c in range(RR.shape[1])], 1)
            tgt = np.maximum(sm, RRbody - 0.02)
        RR[:k0] = RR[:k0] * (1 - ws) + np.minimum(tgt[:k0], RR[:k0]) * ws
    lo = np.nonzero(ys > 0.2)[0]
    if len(lo) and ys[0] < 0.8:
        hipi = np.argmax(RR[(ys > 0.2) & (ys < 2.0)].mean(1)) + lo[0]
        for i in range(hipi - 1, -1, -1): RR[i] = np.maximum(RR[i], RR[i + 1]) + FLARE * 0.1
    ytop = np.array([ytop_of_phi(p) for p in phi])
    s = np.linspace(0, 1, R) ** spow
    hem = np.array([hem_of_phi(p) for p in phi]) if hem_of_phi else np.full(C, HEM)   # 밑단 높이(각도별, 셔츠 둥근 밑단 등)
    Y = ytop[None, :] + (hem[None, :] - ytop[None, :]) * s[:, None]
    X = np.zeros((R, C, 3))
    for c in range(C):
        r = np.interp(Y[:, c], ys, RR[:, c]); z0 = np.interp(Y[:, c], ys, cz)
        r = r + hem_ease * np.clip((Y[:, c] - (hem[c] + 1.0)) / -1.0, 0, 1) ** 1.5
        if extra_r is not None: r = r + extra_r(Y[:, c], phi[c])
        oc = OFF if offz is None else OFF * np.sin(th[c]) ** 2 + offz * np.cos(th[c]) ** 2   # 2026-12-09 offz: 앞뒤(z)는 덜 띄워 루즈핏이 통통한 통이 되지 않게(폭만 넉넉)
        X[:, c, 0] = np.sin(th[c]) * (r + oc); X[:, c, 1] = Y[:, c]; X[:, c, 2] = z0 + np.cos(th[c]) * (r + oc)
    # 몸 점이 옷 안쪽인지
    zc = np.interp(B.P[:, 1], ys, cz)
    ph = np.arctan2(B.P[:, 0], B.P[:, 2] - zc); thn = (ph - np.pi) % (2 * np.pi) / (2 * np.pi) * C
    rb = np.hypot(B.P[:, 0], B.P[:, 2] - zc)
    c0 = np.floor(thn).astype(int) % C; c1 = (c0 + 1) % C; fr = thn - np.floor(thn)
    rg = np.array([(1 - f) * np.interp(y, ys, RR[:, a]) + f * np.interp(y, ys, RR[:, b]) for y, a, b, f in zip(B.P[:, 1], c0, c1, fr)])
    yt = (1 - fr) * ytop[c0] + fr * ytop[c1]
    hm = (1 - fr) * hem[c0] + fr * hem[c1]
    morph = None
    if backcap > 0 and hang_from is not None:   # 등판 밖으로 나가는 엉덩이 살을 옷 안(rg-0.03)으로 넣기. 밑단 아래 0.8은 서서히 줄임
        y_ = B.P[:, 1]; body = ~B.isarm & ~B.ishead & (y_ < hang_from)
        f = np.clip((y_ - (hm - 0.8)) / 0.8, 0, 1); tgt = rg - 0.03
        nr = np.where(body & (rb > tgt), rb - (rb - tgt) * f, rb)
        mv = np.nonzero(np.abs(nr - rb) > 1e-3)[0]
        d = np.stack([np.sin(ph), np.zeros_like(ph), np.cos(ph)], 1) * (nr - rb)[:, None]
        morph = (mv, d[mv]); rb = nr
    inside = (B.P[:, 1] > hm + 0.1) & (B.P[:, 1] < yt - 0.2) & (rb < rg + OFF * 0.5)
    return dict(morph=morph, hem=hem, X=X, ys=ys, RR=RR, cz=cz, th=th, phi=phi, ytop=ytop, s=s, Y=Y, inside=inside)


def _plane_pts(B, Fs, p0, n):
    sd = (B.P - p0) @ n; pts = []
    for a, b in ((0, 1), (1, 2), (2, 0)):
        da, db = sd[Fs[:, a]], sd[Fs[:, b]]; ok = da * db <= 0
        t = da[ok] / np.where(np.abs(da[ok] - db[ok]) < 1e-9, 1, da[ok] - db[ok])
        pa, pb = B.P[Fs[ok, a]], B.P[Fs[ok, b]]; pts.append(pa + (pb - pa) * t[:, None])
    return np.concatenate(pts)


def sleeve(B, side, t0, t1, off_of_t, CS=28, RS=24):
    """팔 소매 통. t: 0=어깨(윗팔 시작) 1=팔꿈치 2=손목. off_of_t(t): 살에서 띄울 거리.
    돌려줌: (격자 X[RS,CS], ts, 소매 안 팔 점 mask)"""
    ua, la = B.bone('upperarm_' + side), B.bone('lowerarm_' + side)
    p0, p1, p2 = np.array(ua['head']), np.array(ua['tail']), np.array(la['tail'])
    def at(t):
        if t <= 1: return p0 + (p1 - p0) * t, (p1 - p0) / np.linalg.norm(p1 - p0)
        return p1 + (p2 - p1) * (t - 1), (p2 - p1) / np.linalg.norm(p2 - p1)
    def axis(t):   # 팔꿈치 둘레에서는 두 방향을 섞는다
        d1 = (p1 - p0) / np.linalg.norm(p1 - p0); d2 = (p2 - p1) / np.linalg.norm(p2 - p1)
        w = np.clip((t - 0.85) / 0.3, 0, 1); d = (1 - w) * d1 + w * d2; return d / np.linalg.norm(d)
    armw = B.bonew(('upperarm_' + side, 'lowerarm_' + side) + tuple(n for n in B.bn if n.startswith('lowertwist') and n.endswith('_' + side))) > 0.3
    Fa = B.F[armw[B.F].all(1)]
    ts = np.linspace(t0, t1, RS); ang = 2 * np.pi * np.arange(CS) / CS
    rs = []; frames = []
    ref = np.array([0, 0, 1.0])
    for t in ts:
        p, _ = at(t); ax = axis(t)
        e1 = np.cross(ax, ref); e1 /= np.linalg.norm(e1); e2 = np.cross(ax, e1)
        q = _plane_pts(B, Fa, p, ax) - p; q2 = np.stack([q @ e1, q @ e2], 1); q2 = q2[np.linalg.norm(q2, axis=1) < 1.1]
        r = hull_radius(q2, np.zeros(2), ang) if len(q2) > 5 and t > 0.08 else None
        if r is not None: r = np.where(r < 0.15, np.median(r), r)
        rs.append(r); frames.append((p, e1, e2))
    first = next(r for r in rs if r is not None)
    last = first; X = np.zeros((RS, CS, 3))
    for i, t in enumerate(ts):
        r = rs[i] if rs[i] is not None else last; last = r
        p, e1, e2 = frames[i]
        rr = smooth_rows(r[None, :].copy(), 2)[0] + off_of_t(t)
        X[i] = p + np.outer(np.sin(ang) * rr, e1) + np.outer(np.cos(ang) * rr, e2)
    # 소매 안 팔 점: 뼈 축에서의 위치로
    d0 = B.P - p0; L1 = np.linalg.norm(p1 - p0); a1 = (p1 - p0) / L1; tt1 = d0 @ a1 / L1
    d1 = B.P - p1; L2 = np.linalg.norm(p2 - p1); a2 = (p2 - p1) / L2; tt2 = 1 + d1 @ a2 / L2
    tt = np.where(tt1 <= 1, tt1, tt2)
    ins = armw & (tt > t0 + 0.06) & (tt < t1 - 0.04)
    return X, ts, ins


def skirt_weights(B, pos, W, keep=None, follow=0.7):
    """사타구니 아래 천: 두 다리 사이에서 갈라지지 않게(왼→오른 다리 묶음을 x로 부드럽게), 밑단은 허벅지를 더 따름"""
    sy = np.clip((0.9 - pos[:, 1]) / 0.9, 0, 1)
    sx = np.clip(0.5 + pos[:, 0] / 1.8, 0, 1); sx = sx * sx * (3 - 2 * sx)
    if keep is not None: sy[keep] = 0
    for a_, b_ in (('thigh_l', 'thigh_r'), ('calf_l', 'calf_r')):
        ia, ib = B.bn.index(a_), B.bn.index(b_); tot = W[:, ia] + W[:, ib]
        W[:, ia] = (1 - sy) * W[:, ia] + sy * tot * sx; W[:, ib] = (1 - sy) * W[:, ib] + sy * tot * (1 - sx)
    hh = np.clip((0.3 - pos[:, 1]) / 2.5, 0, follow)
    if keep is not None: hh[keep] = 0
    TW = np.zeros_like(W); TW[:, B.bn.index('thigh_l')] = sx; TW[:, B.bn.index('thigh_r')] = 1 - sx
    W = (1 - hh[:, None]) * W + hh[:, None] * TW
    m = np.clip((0.6 - pos[:, 1]) / 2.4, 0, 0.5)
    if keep is not None: m[keep] = 0
    W = W * (1 - m[:, None]); W[:, B.bn.index('pelvis')] += m
    return W


def near_weights(B, pts, mask, k=8):
    idx = np.nonzero(mask)[0]; tr = cKDTree(B.P[idx]); d, i = tr.query(pts, k=k)
    w = 1 / (d + 1e-3) ** 2; w /= w.sum(1)[:, None]
    return np.einsum('nk,nkb->nb', w, B.D[idx[i]])


def combine(parts):
    P_, U_, F_, C_ = [], [], [], []; base = 0; spans = []
    for p, u, f, c in parts:
        P_.append(p); U_.append(u); F_.append(f + base); C_.append(c); spans.append((base, base + len(p))); base += len(p)
    return np.concatenate(P_), np.concatenate(U_), np.concatenate(F_), np.concatenate(C_), spans


def shoulder_section(B, xsh=1.55):
    """어깨 높이(4.6 위)에서는 팔 살 중 몸 가까운 쪽(|x|<xsh)까지 넣는 단면: 몸통 옷이 어깨 끝을 덮게(가운·셔츠)"""
    def sec(y):
        p = B.section(y)
        if y > 4.6:
            q = B.section(y, exclude_arms=False); q = q[np.abs(q[:, 0]) < xsh]; p = np.vstack([p, q])
        return p
    return sec
