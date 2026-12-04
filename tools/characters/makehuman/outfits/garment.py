# K 옷 만들기 공용 도구 (2026-12-04, Room1009 옷 100벌)
# 남의 옷 파일을 쓰지 않고, K 몸의 단면을 재서 옷 모양을 직접 짠다(라이선스 걱정 없음).
# 단위: 모델 단위(0.1m). y 위, z 앞.
import json
from collections import defaultdict
import numpy as np
from scipy.spatial import ConvexHull, cKDTree

ARMB = ('upperarm', 'lowerarm', 'hand', 'thumb', 'index', 'middle', 'ring', 'pinky')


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
