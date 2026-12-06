# CMU 모션캡처(ASF/AMC) 읽기: 프레임마다 관절 위치(미터)를 계산한다 (2026-12-04, ACTION_PATTERNS.md 10장 7번 모션캡처 시험)
# 자료: http://mocap.cs.cmu.edu (무료 사용 가능, 자료 자체를 파는 것만 금지)
# 다른 스크립트에서 load(asf, amc) → (관절 이름 목록, 위치 배열 [프레임, 관절, 3]) 로 쓴다.
# 단독 실행: python3 cmu_fk.py 14.asf 14_01.amc 출력.png  → 막대 인형 한눈에 보기(1초마다 한 장)
import sys
import numpy as np


def rot(axis, deg):
    a = np.radians(deg); c, s = np.cos(a), np.sin(a)
    if axis == 'X': return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    if axis == 'Y': return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def euler(vals, order):
    M = np.eye(3)
    for ax, v in zip(order, vals): M = M @ rot(ax, v)   # ASF: XYZ 순서면 Rx·Ry·Rz
    return M


def parse_asf(path):
    L = open(path).read().split('\n'); bones = {}; hier = {}; units = 0.45; i = 0; root_order = None
    while i < len(L):
        t = L[i].strip()
        if t.startswith('length') and ':units' in '\n'.join(L[max(0, i - 4):i]): units = float(t.split()[1])
        if t.startswith('order') and root_order is None: root_order = t.split()[1:]
        if t == 'begin':
            b = {}; i += 1
            while L[i].strip() != 'end':
                p = L[i].split()
                if p[0] == 'name': b['name'] = p[1]
                elif p[0] == 'direction': b['dir'] = np.array(list(map(float, p[1:4])))
                elif p[0] == 'length': b['len'] = float(p[1])
                elif p[0] == 'axis': b['axis'] = (list(map(float, p[1:4])), p[4])
                elif p[0] == 'dof': b['dof'] = [d.upper()[1] for d in p[1:]]
                i += 1
            b.setdefault('dof', []); bones[b['name']] = b
        if t == ':hierarchy':
            i += 2
            while L[i].strip() != 'end':
                p = L[i].split(); hier[p[0]] = p[1:]; i += 1
        i += 1
    for b in bones.values():
        C = euler(b['axis'][0], b['axis'][1]); b['C'] = C; b['Ci'] = C.T
    return bones, hier, units, root_order


def parse_amc(path):
    frames = []; cur = None
    for line in open(path):
        t = line.strip()
        if not t or t[0] in '#:': continue
        if t.isdigit(): cur = {}; frames.append(cur); continue
        p = t.split(); cur[p[0]] = list(map(float, p[1:]))
    return frames


def load(asf, amc):
    bones, hier, units, ro = parse_asf(asf); frames = parse_amc(amc)
    names = ['root'] + list(bones.keys()); idx = {n: i for i, n in enumerate(names)}
    out = np.zeros((len(frames), len(names), 3))
    scale = 1.0 / units * 0.0254   # 인치 → 미터
    for fi, fr in enumerate(frames):
        r = fr['root']; pos = np.array(r[0:3]); R = euler(r[3:6], [o[1] for o in ro[3:6]])
        G = {'root': R}; P = {'root': pos}
        stack = ['root']
        while stack:
            par = stack.pop()
            for ch in hier.get(par, []):
                b = bones[ch]; v = fr.get(ch, []); vals = [0, 0, 0]; ax = ['X', 'Y', 'Z']
                M = np.eye(3)
                for d, val in zip(b['dof'], v): M = M @ rot(d, val)
                Lm = b['C'] @ M @ b['Ci']; G[ch] = G[par] @ Lm
                P[ch] = P[par] + G[ch] @ (b['dir'] * b['len']); stack.append(ch)
        for n, p in P.items(): out[fi, idx[n]] = p * scale
    return names, out


if __name__ == '__main__':
    from PIL import Image, ImageDraw
    names, X = load(sys.argv[1], sys.argv[2]); idx = {n: i for i, n in enumerate(names)}
    bones, hier, _, _ = parse_asf(sys.argv[1])
    step = 120; sel = list(range(0, len(X), step)); W = 160; H = 220; cols = 10
    img = Image.new('RGB', (W * cols, H * ((len(sel) + cols - 1) // cols)), 'white'); d = ImageDraw.Draw(img)
    for k, f in enumerate(sel):
        ox, oy = (k % cols) * W + W // 2, (k // cols) * H + H - 15; c = X[f, idx['root']]
        pr = lambda p: (ox + (p[0] - c[0]) * 70, oy - p[1] * 70)
        for par, chs in hier.items():
            for ch in chs:
                col = 'red' if ch.startswith('l') else 'blue' if ch.startswith('r') else 'black'
                d.line([pr(X[f, idx[par]]), pr(X[f, idx[ch]])], fill=col, width=2)
        d.text(((k % cols) * W + 4, (k // cols) * H + 4), f'{f / 120:.1f}s', fill='black')
    img.save(sys.argv[3]); print(len(X), 'frames', names)
