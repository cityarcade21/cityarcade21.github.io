# 토끼 귀 새 모양 시안: bunny.json의 ears·earin을 굽은 귀 + 머리띠로 바꿈
import json, sys, numpy as np
SRC, BASE, DST, CFG = sys.argv[1:5]
C = dict(L=2.0, W=0.27, T=0.07, X=0.36, Z=0.28, tilt=12, back=6, pitch=[0, 0], roll=[0, 0], fold=[None, None], band=1, base=0.42, wide=0.55, cup=0.035)
C.update(json.loads(CFG))
M = json.load(open(BASE)); O = json.load(open(SRC))
HP = np.array(next(m for m in M['meshes'] if m['name'] == 'hair')['pos'], float)
def rot(ax, deg):
    ax = np.array(ax, float); ax /= np.linalg.norm(ax); a = np.radians(deg); K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]])
    return np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * K @ K
def normals(P, F):
    n = np.zeros_like(P); fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
    for k in range(3): np.add.at(n, F[:, k], fn)
    return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
def ear(si, sx):
    near = HP[(np.abs(HP[:, 0] - sx * C['X']) < 0.12) & (np.abs(HP[:, 2] - C['Z']) < 0.3)]
    p = np.array([sx * C['X'], near[:, 1].max() - 0.06, C['Z']])
    R = rot((0, 0, 1), -sx * C['tilt']) @ rot((1, 0, 0), -C['back'])   # 열: 폭 r, 위 u, 앞 f
    NS, NU = 28, 20; ds = C['L'] / NS; fold = C['fold'][si]
    out, inn, uvo, uvi = [], [], [], []
    for j in range(NS + 1):
        t = j / NS
        w = C['W'] * (C['base'] * (1 - t) ** 2 + np.sin(np.pi * min(1, t ** (np.log(0.5) / np.log(C['wide'])))) ** 0.75 * (1 - C['base'] * (1 - t) ** 2 * 0.6))
        w = max(w, 0.004); th = C['T'] * (0.55 + 0.45 * (1 - t)) * min(1, (w / C['W']) ** 0.5 * 1.3)
        r, u, f = R[:, 0], R[:, 1], R[:, 2]
        for i in range(NU):
            a = 2 * np.pi * i / NU; cx, cz = np.cos(a), np.sin(a)
            cupz = -C['cup'] * (1 - cx * cx) * (w / C['W']) * (1 if cz > 0 else 0.4)   # 앞면을 살짝 오목하게
            out.append(p + r * w * cx + f * (th * cz + cupz + C['cup'] * 0.5 * (cx * cx) * (w / C['W']))); uvo.append([i / NU, t])
        if 0.1 <= t <= 0.9:
            tt = (t - 0.1) / 0.8; wi = w * 0.6 * np.sin(np.pi * (0.08 + 0.92 * tt) ** 0.8) ** 0.6 if tt < 1 else 0.004
            wi = max(wi, 0.004); row = []
            for i in range(9):
                x = -1 + 2 * i / 8; cupz = -C['cup'] * (1 - (x * wi / w) ** 2) * (w / C['W']) + C['cup'] * 0.5 * ((x * wi / w) ** 2) * (w / C['W'])
                zz = th * np.sqrt(max(0, 1 - (x * wi / w) ** 2)) + cupz + 0.012
                inn.append(p + r * wi * x + f * zz); uvi.append([i / 8, tt])
        # 다음 마디로: 굽힘
        pd = C['pitch'][si] / NS; rd = C['roll'][si] / NS
        if fold and abs(t - fold[0]) < fold[2] / 2: pd += fold[1] / (fold[2] * NS)
        R = rot(R[:, 0], pd) @ rot(R[:, 2], -sx * rd) @ R
        p = p + R[:, 1] * ds
    out = np.array(out); inn = np.array(inn); F = []
    for j in range(NS):
        for i in range(NU):
            a, b = j * NU + i, j * NU + (i + 1) % NU; F += [[a, b, a + NU], [b, b + NU, a + NU]]
    Fi = []; ni = len(inn) // 9
    for j in range(ni - 1):
        for i in range(8):
            a = j * 9 + i; Fi += [[a, a + 1, a + 9], [a + 1, a + 10, a + 9]]
    return out, np.array(uvo), np.array(F), inn, np.array(uvi), np.array(Fi)
def band():
    c = np.array([0, 7.72, C['Z']]); NA, NB = 48, 10; rt = 0.04; P = []; uv = []
    sl = HP[np.abs(HP[:, 2] - C['Z']) < 0.12]; ang = np.arctan2(sl[:, 0], sl[:, 1] - c[1]); rad = np.hypot(sl[:, 0], sl[:, 1] - c[1])
    A = np.radians(np.linspace(-100, 100, NA)); Rr = np.array([rad[np.abs(ang - a) < 0.12].max() if (np.abs(ang - a) < 0.12).any() else 0.85 for a in A])
    Rr = np.convolve(np.pad(Rr, 3, mode='edge'), np.ones(7) / 7, 'valid') + 0.02
    for k, a in enumerate(A):
        d = np.array([np.sin(a), np.cos(a), 0]); q = c + d * Rr[k]
        for i in range(NB):
            b = 2 * np.pi * i / NB; P.append(q + d * rt * 0.6 * np.cos(b) + np.array([0, 0, 1]) * rt * 1.4 * np.sin(b)); uv.append([i / NB, 0.0])   # 머리띠 uv 세로 0(귀만 세로 0~1: 흔들림에 쓸 수 있음)
    F = []
    for k in range(NA - 1):
        for i in range(NB):
            a, b = k * NB + i, k * NB + (i + 1) % NB; F += [[a, a + NB, b], [b, a + NB, b + NB]]
    return np.array(P), np.array(uv), np.array(F)
PO, UO, FO, PI, UI, FI = [], [], [], [], [], []
def app(Ps, Us, Fs, P, U, F): Fs.append(F + sum(len(x) for x in Ps)); Ps.append(P); Us.append(U)
for si, sx in enumerate((-1, 1)):
    o, uo, fo, i_, ui, fi = ear(si, sx)
    if sx < 0: fo = fo[:, ::-1]; fi = fi[:, ::-1]
    fo = fo[:, ::-1]; app(PO, UO, FO, o, uo, fo); app(PI, UI, FI, i_, ui, fi)
if C['band']: app(PO, UO, FO, *band())
def pack(m, Ps, Us, Fs):
    P = np.vstack(Ps); F = np.vstack(Fs); n = normals(P, F)
    m['pos'] = P.round(4).tolist(); m['uv'] = np.vstack(Us).round(4).tolist(); m['idx'] = F.ravel().tolist(); m['n'] = n.round(3).ravel().tolist()
    m['skinIndex'] = [22, 0, 0, 0] * len(P); m['skinWeight'] = [1.0, 0, 0, 0] * len(P); m.pop('col', None)
for m in O['meshes']:
    if m['name'] == 'ears': pack(m, PO, UO, FO); m['sway'] = [round(v, 3) for u, v in m['uv']]   # sway: 흔들림 무게(귀 밑 0 → 끝 1, 머리띠 0)
    if m['name'] == 'earin': pack(m, PI, UI, FI); m['sway'] = [round(0.1 + 0.8 * v, 3) for u, v in m['uv']]
json.dump(O, open(DST, 'w'), separators=(',', ':'))
