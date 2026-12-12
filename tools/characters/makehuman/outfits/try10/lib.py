# 시험용 공용: 그림 칠하기, 장신구, 합치기
import json, os, sys, subprocess
import numpy as np
from PIL import Image, ImageFilter
T = '/home/user/cityarcade21.github.io/tools/characters/makehuman/outfits/'
sys.path.insert(0, T)
from garment import Body, mesh_json, runs, hide_faces
S_ = os.path.dirname(os.path.abspath(__file__)); OW = os.path.join(S_, '..', 'ow') + '/'
M = json.load(open(OW + 'base.json')); B = Body(M)
rng = np.random.default_rng(5)

def dress(name, **env):
    e = dict(os.environ); e.update({k: str(v) for k, v in env.items()}); e['NAME'] = name
    r = subprocess.run([sys.executable, S_ + '/dress.py', OW + 'base.json', OW + 'p_' + name + '.json'], env=e, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-800:]); raise SystemExit(name)
    J = json.load(open(OW + 'p_' + name + '.json')); meta = json.load(open(OW + 'p_' + name + '.json.meta'))
    return J, meta

def unruns(h):
    out = set()
    for i in range(0, len(h), 2): out.update(range(h[i], h[i] + h[i + 1]))
    return out

def save(name, parts, extra=None):
    meshes = []; hid = set()
    for p in parts:
        meshes += p['meshes']; hid |= unruns(p.get('hide', []))
    J = {'shape': name, 'meshes': meshes, 'hide': runs(sorted(hid))}
    if extra: J.update(extra)
    json.dump(J, open(OW + 'n_' + name + '.json', 'w'), separators=(',', ':'))
    print(name, 'meshes', [m['name'] for m in meshes], 'hide', len(hid), 'KB', os.path.getsize(OW + 'n_' + name + '.json') // 1024)

def noise(S, blur, seed=0):
    r = np.random.default_rng(seed)
    n = np.array(Image.fromarray(r.integers(0, 255, (S, S), dtype=np.uint8)).filter(ImageFilter.GaussianBlur(blur)), float)
    return (n - n.mean()) / (n.std() + 1e-6)

class Tex:
    """옷 그림: a=앞 가운데에서의 각(라디안, +는 보는 쪽 오른쪽), y=높이, dtop=윗선에서 내려온 거리, st=소매 0(어깨)~1(끝)"""
    def __init__(self, meta, base, S=1024):
        self.S = S; self.meta = meta
        u = (np.arange(S) + 0.5) / S; v = (np.arange(S) + 0.5) / S
        self.u = np.tile(u[None, :], (S, 1)); self.v = np.tile(v[:, None], (1, S))
        self.a = (self.u - 0.5) * 2 * np.pi
        self.y = meta['YMAX'] - (self.v - 0.02) / 0.86 * (meta['YMAX'] - meta['HEM'])
        C = meta['C']; yt = np.array(meta['ytop'] + meta['ytop'][:1])
        self.ytop = np.interp(self.u * C, np.arange(C + 1), yt)
        self.dtop = self.ytop - self.y; self.dhem = self.y - meta['HEM']
        self.body = self.v < 0.9; self.slv = self.v >= 0.9
        self.st = np.clip((self.v - 0.92) / 0.06, 0, 1)
        self.img = np.zeros((S, S, 3)) + np.array(base, float)
        self.n1 = noise(S, 1.2, 1); self.n2 = noise(S, 6, 2)
    def put(self, mask, col, body=True):
        m = np.clip(mask, 0, 1).astype(float)
        if body is True: m = m * self.body
        elif body == 'slv': m = m * self.slv
        self.img = self.img * (1 - m[..., None]) + np.array(col, float) * m[..., None]
    def rng(self, x, lo, hi, w=0.012):
        return np.clip((x - lo) / w + 0.5, 0, 1) * np.clip((hi - x) / w + 0.5, 0, 1)
    def disc(self, a0, y0, r, w=0.012, sx=1.1):
        d = np.hypot((self.a - a0) * sx, self.y - y0); return np.clip((r - d) / w + 0.5, 0, 1)
    def save(self, fn, grain=0.02, soft=0.012):
        im = self.img * (1 + grain * self.n1[..., None] + soft * self.n2[..., None])
        Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)[::-1]).save(OW + fn, quality=90)

def flat(fn, col, col2=None, S=64):
    im = np.zeros((S, S, 3)) + np.array(col, float)
    if col2 is not None: im[S // 2:] = col2      # 배열 아래 반 = v 0~0.5
    Image.fromarray(im.astype(np.uint8)).save(OW + fn, quality=92)

def bw(name):
    W = np.zeros(B.NB); W[B.bn.index(name)] = 1; return W

def acc_mesh(name, pos, uv, F, bone, tex, rough=0.8, double=True, nsmooth=2, W=None):
    pos = np.asarray(pos, float); uv = np.asarray(uv, float); F = np.asarray(F).reshape(-1, 3)
    if W is None: W = np.tile(bw(bone), (len(pos), 1))
    return mesh_json(name, pos, uv, F, W, B.NB, tex, {'double': double, 'rough': rough}, nsmooth=nsmooth)

def tube(path, rad, CS=20, vv=0.25, squash=None, up0=None):
    """path[n,3] 따라 반지름 rad[n] 통. 돌려줌 pos, uv, F"""
    path = np.asarray(path, float); n = len(path); tg = np.gradient(path, axis=0); tg /= np.linalg.norm(tg, axis=1)[:, None]
    if up0 is not None: tg[0] = up0 / np.linalg.norm(up0)
    ref = np.array([0, 0, 1.0]); pos = []; uv = []
    e1p = None
    for i in range(n):
        e1 = np.cross(tg[i], ref)
        if np.linalg.norm(e1) < 1e-3: e1 = np.array([1.0, 0, 0])
        e1 /= np.linalg.norm(e1); e2 = np.cross(tg[i], e1)
        for c in range(CS + 1):
            an = 2 * np.pi * c / CS; r1 = rad[i]; r2 = rad[i] * (squash if squash else 1)
            pos.append(path[i] + e1 * np.cos(an) * r1 + e2 * np.sin(an) * r2); uv.append([c / CS, vv])
    F = []
    for i in range(n - 1):
        for c in range(CS):
            a = i * (CS + 1) + c; b = a + 1; d = a + CS + 1; e = d + 1; F += [[a, b, d], [b, e, d]]
    return np.array(pos), np.array(uv), np.array(F)

def sphere(c, r, n=10, vv=0.75, spike=0.0, seed=1):
    r_ = np.random.default_rng(seed); pos = []; uv = []; F = []
    for i in range(n + 1):
        th = np.pi * i / n
        for j in range(2 * n + 1):
            ph = 2 * np.pi * j / (2 * n); rr = r * (1 + spike * r_.uniform(-1, 1)) if 0 < i < n and j < 2 * n else r
            pos.append(np.array(c) + rr * np.array([np.sin(th) * np.cos(ph), np.cos(th), np.sin(th) * np.sin(ph)])); uv.append([r_.uniform(0, 1) if spike else 0.5, vv])
    W_ = 2 * n + 1
    for i in range(n):
        for j in range(2 * n):
            a = i * W_ + j; b = a + 1; d = a + W_; e = d + 1; F += [[a, d, b], [b, d, e]]
    return np.array(pos), np.array(uv), np.array(F)

def join(parts):
    P_, U_, F_ = [], [], []; base = 0
    for p, u, f in parts: P_.append(p); U_.append(u); F_.append(f + base); base += len(p)
    return np.concatenate(P_), np.concatenate(U_), np.concatenate(F_)

def spline(pts, n):
    pts = np.asarray(pts, float); t = np.linspace(0, 1, len(pts)); tt = np.linspace(0, 1, n)
    from scipy.interpolate import CubicSpline
    return CubicSpline(t, pts)(tt)

def tights(name, ylo, yhi, off, tex, rough=0.6):
    """몸 면을 그대로 떠서 살에 붙는 옷(레깅스 등). 위·아래 끝은 높이에서 반듯하게 자른다"""
    okv = ~B.isarm & ~B.ishead; Y = B.P[:, 1]
    P_, N_, D_, F_ = [], [], [], []; hide = []
    def clip(poly, sgn, lim):   # poly: [(p, n, d)], sgn*(y-lim) <= 0 쪽을 남김
        out = []
        for i in range(len(poly)):
            a, b = poly[i], poly[(i + 1) % len(poly)]; ia = sgn * (a[0][1] - lim) <= 0; ib = sgn * (b[0][1] - lim) <= 0
            if ia: out.append(a)
            if ia != ib:
                t = (lim - a[0][1]) / (b[0][1] - a[0][1]); out.append(tuple(x + (y - x) * t for x, y in zip(a, b)))
        return out
    for fi, f in enumerate(B.F):
        if not okv[f].all(): continue
        y = Y[f]
        if y.max() <= ylo or y.min() >= yhi: continue
        poly = [(B.P[i], B.N[i], B.D[i]) for i in f]
        if y.min() > ylo and y.max() < yhi: hide.append(fi)
        else:
            poly = clip(poly, 1, yhi); poly = clip(poly, -1, ylo) if len(poly) >= 3 else poly
            if len(poly) < 3: continue
        b0 = len(P_)
        for p, n, d in poly: P_.append(p + n / (np.linalg.norm(n) + 1e-9) * off); N_.append(n / (np.linalg.norm(n) + 1e-9)); D_.append(d)
        for k in range(1, len(poly) - 1): F_.append([b0, b0 + k, b0 + k + 1])
    pos = np.array(P_); a = np.arctan2(pos[:, 0], pos[:, 2]); uv = np.stack([a / (2 * np.pi) + 0.5, np.clip((yhi - pos[:, 1]) / (yhi - ylo), 0, 1)], 1)
    m = mesh_json(name, pos, uv, np.array(F_), np.array(D_), B.NB, tex, {'double': False, 'rough': rough}, nsmooth=0)
    m['n'] = np.round(np.array(N_), 2).ravel().tolist()
    return {'meshes': [m], 'hide': runs(hide)}
