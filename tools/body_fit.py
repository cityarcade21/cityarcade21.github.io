#!/usr/bin/env python3
"""몸 만드는 표준 도구 (2026-12-18 몸표준화2, 사용자 "몸 만드는 것까지 표준화").
목표 키·치수를 넣으면 그 인물의 몸(body)·살(skin)·옷·뼈를 한 변형으로 함께 옮기고, 표준 측정 도구 body_size.py로 재서 맞을 때까지 되풀이한다.

쓰는 법:  python3 tools/body_fit.py <인물id> [--height cm] [--bust 인치] [--under 인치] [--waist 인치] [--hip 인치] [--write]
          python3 tools/body_fit.py --all [--write]        (아래 TARGET 표의 목표로 전부)
          python3 tools/body_fit.py --model room1009/outfits/base.json --files 'room1009/outfits/*.json' --bust 34.1 … [--write]
              (Room1009 케이처럼 표에 없는 모델: 몸이 온전한 모델 하나와 함께 옮길 파일들)
  - --write 가 없으면 재고 계산만 한다(파일 안 바꿈). 안 준 치수는 지금 값을 지킨다.
  - 다시 돌려도 된다: 지금 몸을 재서 목표와의 차이만 옮기므로, 이미 맞으면 아무것도 바꾸지 않는다.
  - 바꾸는 파일: chars/<인물>/*_game.json 과 outfits/*.json 전부(메시가 든 것). 파일마다 BODYFIT 기록을 남김.
  - Room1009의 케이(room1009/outfits)는 다른 파일이라 --model 로 따로 맞춤(2026-12-18 적용).
  - 끝나면 docs/body_sizes.md를 고치고 표준 사진(tools/body_shot/prep.py 머리말)을 다시 찍는다.

변형(쉬는 자세 좌표, 1단위 = 10cm)
  ① 키: 발바닥을 붙박고 통째로 늘림(0.5cm 넘게 다를 때만).
  ② 엉덩이·허리·밑가슴: 그 높이의 가로 단면을 배율 k로 키우거나 줄임(x는 가운데선, z는 그 높이 몸통 앞뒤 가운데 기준).
     높이 사이는 부드럽게 이음. 허벅지 가운데 아래와 가슴 위(꼭지 +10cm)는 1배(안 바뀜).
  ③ 가슴: 꼭지 높이 가슴벽 위의 점(좌우 하나씩)을 중심으로 가슴 살만 b배(앞쪽 살만, 둘레로 갈수록 약하게).
     위아래는 밑주름 높이를 붙박고 키움(밑주름이 내려가면 밑가슴 재는 자리가 허리 쪽으로 움직여 맞추기가 흔들림).
  - 팔: 팔·손 뼈 무게만큼 덜 움직임(팔 굵기·자리 그대로). 팔 뼈는 안 옮김.
  - 옷·머리카락 등 다른 메시도 같은 변형(살을 따라감). 뼈 머리·꼬리도 같은 변형(뼈는 그 몸 값으로, CLAUDE.md).
  - 법선(n)이 든 메시는 변형의 기울기로 법선을 다시 돌림. 얼굴 표정(morph)은 몸통 밖이라 그대로.
  - k·b는 body_size.measure로 잰 값이 목표와 0.04인치 안으로(반올림 전 값) 들어올 때까지 고쳐 감(높이·중심은 처음 몸에서 한 번만 재서 붙박음).
확인: python3 tools/body_size.py <인물id>, python3 tools/bone_check.py <모델> [골격], 표준 사진.
"""
import json, sys, os, glob, shutil, tempfile, datetime
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import body_size as BS

C = BS.C
# 목표(2026-12-18 사용자 지정): 키 cm, 가슴-밑가슴-허리-엉덩이 인치
TARGET = {
    'kay':     dict(height=164, bust=34.1, under=22.8, waist=21.0, hip=36.2),
    'ember':   dict(height=166, bust=31.1, under=22.2, waist=21.4, hip=35.4),
    'bess':    dict(height=165, bust=35.2, under=21.1, waist=20.7, hip=34.2),
    'mayparker': dict(height=158, bust=32.2, under=20.7, waist=19.0, hip=36.0),
    'midori':  dict(height=161, bust=32.6, under=22.4, waist=21.6, hip=36.8),
}
KEYS = ('bust', 'under', 'waist', 'hip')
MK = {'bust': 'bust_in', 'under': 'underbust_in', 'waist': 'waist_in', 'hip': 'hip_in'}
TOL = .04
sm = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))


def files_of(cid):
    R = os.path.join(C, cid)
    out = []
    for f in sorted(glob.glob(R + '/*_game.json')) + sorted(glob.glob(R + '/outfits/*.json')):
        if os.path.basename(f).startswith('_'):
            continue                       # 사진용 임시 파일
        d = json.load(open(f))
        if isinstance(d, dict) and 'meshes' in d:
            out.append(f)
    return out


def people_paths(cid):
    m, s, sc, nm, note = BS.PEOPLE[cid]
    return os.path.join(C, m), [(os.path.join(C, x[0]), x[1]) for x in BS.skins(s)], sc


class Warp:
    """처음 몸에서 잰 높이·중심을 붙박아 두고 k(hip, waist, under)·b(가슴)·h(키)만 바꾸는 변형."""

    def __init__(self, r0, T, scale):
        y = r0['y']; self.sole = y['sole']
        self.ky = [y['crotch'] - 1.5, y['hip'], y['waist'], y['imf'], r0['nip'][1] + 1.0]
        self.nip = r0['nip']; self.wz = r0['wall_z']; self.imf = y['imf']
        self.ys = np.arange(y['sole'], y['top'], .1)
        zs = []
        for yy in self.ys:
            p = BS.cut(T, yy)
            zs.append((min(q[1] for q in p) + max(q[1] for q in p)) / 2 if p else 0.)
        self.zc = np.array(zs)
        self.k = dict(hip=1., waist=1., under=1., b=1., h=1.)

    def S(self, y):
        k = self.k; KY = self.ky; KV = [1, k['hip'], k['waist'], k['under'], 1]
        out = np.ones_like(y)
        for i in range(4):                 # 매듭 사이를 부드럽게(기울기 0으로 만나게)
            m = (y >= KY[i]) & (y <= KY[i + 1])
            t = (y[m] - KY[i]) / (KY[i + 1] - KY[i])
            # 허리~밑가슴이 3cm 안으로 가까우면(미도리) 허리 쪽에서 천천히 바뀌게 — 아니면 허리 재는 자리가 밑가슴 쪽으로 끌려감.
            # 멀 때(베스)도 그렇게 하면 밑주름 재는 자리가 매듭 아래로 달아나 밑가슴이 안 줄어듦
            out[m] = KV[i] + (KV[i + 1] - KV[i]) * (t ** 2.5 if i == 2 and KY[3] - KY[2] < .3 else sm(t))
        return out

    def __call__(self, P, armf=None):
        P = np.array(P, float).reshape(-1, 3); x, y, z = P[:, 0].copy(), P[:, 1].copy(), P[:, 2].copy()
        a = 1. if armf is None else 1 - armf
        s = 1 + (self.S(y) - 1) * a
        zc = np.interp(y, self.ys, self.zc)
        x = x * s; z = zc + (z - zc) * s
        b = self.k['b']
        if b != 1:
            nx, ny, nz = self.nip; dx = np.zeros_like(x); dy = np.zeros_like(x); dz = np.zeros_like(x)
            for sg in (1, -1):
                cx, cy, cz = sg * nx, ny, self.wz
                w = np.exp(-(((x - cx) / .7) ** 2 + ((y - cy) / .7) ** 2)) * sm((z - (cz - .5)) / .5) * a
                dx += (b - 1) * (x - cx) * w; dy += (b - 1) * (y - self.imf) * w; dz += (b - 1) * (z - cz) * w
            x, y, z = x + dx, y + dy, z + dz
        h = self.k['h']
        if h != 1:
            x, z = x * h, z * h; y = self.sole + (y - self.sole) * h
        return np.stack([x, y, z], 1)


def armf_of(m, bn):
    SI = np.array(m['skinIndex']).reshape(-1, 4); SW = np.array(m['skinWeight'], float).reshape(-1, 4)
    isarm = np.array([any(k in n for k in BS.ARM) for n in bn])
    return sm(((SW * isarm[np.clip(SI, 0, len(bn) - 1)]).sum(1) - .1) / .5)


def apply_file(src, dst, W, bn_default, note=None):
    d = json.load(open(src))
    bn = [b['name'] for b in d['bones']] if 'bones' in d else bn_default
    for m in d['meshes']:
        flat = not isinstance(m['pos'][0], list)
        P = np.array(m['pos'], float).reshape(-1, 3)
        af = armf_of(m, bn) if 'skinIndex' in m else None
        if m.get('n') and len(m['n']) == P.size:        # 법선: 변형 기울기의 역전치
            N = np.array(m['n'], float).reshape(-1, 3); e = 1e-3; J = np.zeros((len(P), 3, 3))
            for c in range(3):
                dd = np.zeros(3); dd[c] = e; J[:, :, c] = (W(P + dd, af) - W(P - dd, af)) / (2 * e)
            N2 = np.einsum('nij,nj->ni', np.linalg.inv(J).transpose(0, 2, 1), N)
            m['n'] = (N2 / (np.linalg.norm(N2, axis=1, keepdims=True) + 1e-9)).round(3).ravel().tolist()
        Q = np.round(W(P, af), 4)
        m['pos'] = Q.ravel().tolist() if flat else Q.tolist()
    for b in d.get('bones', []):
        if any(k in b['name'] for k in BS.ARM) and W.k['h'] == 1:
            continue
        if any(k in b['name'] for k in BS.ARM):          # 키만 따라감
            W2 = Warp.__new__(Warp); W2.__dict__ = dict(W.__dict__); W2.k = dict(hip=1., waist=1., under=1., b=1., h=W.k['h'])
            b['head'], b['tail'] = [np.round(W2([v])[0], 5).tolist() for v in (b['head'], b['tail'])]
        else:
            b['head'], b['tail'] = [np.round(W([v])[0], 5).tolist() for v in (b['head'], b['tail'])]
    if note:
        d.setdefault('BODYFIT', []).append(note)
    json.dump(d, open(dst, 'w'), separators=(',', ':'))


def fit(cid, tgt, write=False, log=print, custom=None):
    model, skins, scale = (custom[0], [], 1.0) if custom else people_paths(cid)
    r0 = BS.measure(model, skins, scale, weight=False)
    T = BS.load(model, ('body',))[0]
    bn = [b['name'] for b in json.load(open(model))['bones']]
    for f, ym in skins:
        T += BS.load(f, ('skin',), bn, ym)[0]
    W = Warp(r0, T, scale)
    goal = {k: tgt.get(k) if tgt.get(k) is not None else r0[MK[k]] for k in KEYS}
    hg = tgt.get('height')
    if hg and abs(hg - r0['height_cm']) > .5:
        W.k['h'] = hg / r0['height_cm']
    log('%s 지금 %.1fcm %s → 목표 %s' % (cid, r0['height_cm'], '-'.join('%.1f' % r0[MK[k]] for k in KEYS), '-'.join('%.1f' % goal[k] for k in KEYS)))
    if all(abs(r0['raw_in'][k] - goal[k]) <= .05 for k in KEYS) and W.k['h'] == 1:
        log('   이미 맞음(바꾸지 않음)'); return r0
    tmp = tempfile.mkdtemp()
    try:
        tm = os.path.join(tmp, 'm.json'); ts = [(os.path.join(tmp, 's%d.json' % i), ym) for i, (f, ym) in enumerate(skins)]
        r = r0; best = None

        def trial(tag):
            nonlocal best
            apply_file(model, tm, W, bn)
            for (f, ym), (t, _) in zip(skins, ts):
                apply_file(f, t, W, bn)
            r = BS.measure(tm, ts, scale, weight=False)
            raw = r['raw_in']; E = max(abs(raw[k] - goal[k]) for k in KEYS)
            log('   %s %s  k %s' % (tag, '-'.join('%.2f' % raw[k] for k in KEYS), ' '.join('%s %.4f' % kv for kv in W.k.items())))
            if best is None or E < best[0]:
                best = (E, dict(W.k), list(W.ky), r)
            return r, raw, E

        for it in range(20):
            r, raw, E = trial('%d회' % it)
            if E <= TOL:
                break
            # 밑주름 높이가 움직이면 밑가슴 매듭도 따라감(엉덩이·허리 매듭은 붙박음: 따라가게 했더니 값이 튐)
            W.ky[3] = float(np.clip(W.ky[3] + .5 * (r['y']['imf'] - W.ky[3]), W.ky[2] + .15, W.nip[1] - .3))
            g = .7 if it < 10 else .35                    # 뒤로 갈수록 조심스럽게
            for k in ('hip', 'waist', 'under'):
                W.k[k] = float(np.clip(W.k[k] * (goal[k] / raw[k]) ** g, .85, 1.15))
            # 가슴 둘레에서 살이 차지하는 몫이 작아 b는 넉넉히 고침
            W.k['b'] = float(np.clip(W.k['b'] + 2.2 * g * ((goal['bust'] / raw['bust']) - 1), .7, 1.5))
        else:
            # 밑주름 높이는 2.5mm 칸으로 재서 밑가슴 값이 계단처럼 뜀 → 가장 가까운 값 둘레를 촘촘히 뒤져 봄
            E0, k0, ky0, _ = best
            for du in (-.006, -.004, -.002, .002, .004, .006):
                for db in (-.015, 0, .015):
                    if best[0] <= TOL: break
                    W.k = dict(k0); W.ky = list(ky0); W.k['under'] = k0['under'] + du; W.k['b'] = k0['b'] + db
                    trial('둘레')
            if best[0] > TOL:
                log('   ※ 못 맞춤 — 가장 가까운 값(최대 차이 %.2f인치)을 씀' % best[0])
        W.k, W.ky, r = best[1], best[2], best[3]
    finally:
        shutil.rmtree(tmp)
    if write and best and best[0] > .15:
        log('   ※ 차이가 0.15인치를 넘어 저장하지 않음'); return r
    if write:
        note = dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y-%m-%d %H:%M'),
                    goal=goal, k={a: round(v, 5) for a, v in W.k.items()})
        fs = custom[1] if custom else files_of(cid)
        for f in fs:
            apply_file(f, f, W, bn, note)
        log('   저장 %d개 파일' % len(fs))
    return r


def main(a):
    write = '--write' in a; a = [x for x in a if x != '--write']
    if '--model' in a:      # 표에 없는 모델(Room1009 케이 등): 몸이 온전한 모델 하나 + 함께 옮길 파일들
        import glob as G
        model = a[a.index('--model') + 1]
        fs = [f for f in sorted(G.glob(a[a.index('--files') + 1])) if isinstance(json.load(open(f)), dict) and 'meshes' in json.load(open(f))]
        t = {k: float(a[a.index('--' + k) + 1]) for k in ('height',) + KEYS if '--' + k in a}
        return fit(os.path.basename(model), t, write, custom=(model, fs))
    if '--all' in a:
        jobs = [(c, TARGET[c]) for c in TARGET]
    else:
        cid = a[0]; t = dict(TARGET.get(cid, {})) if len(a) == 1 else {}
        for k in ('height',) + KEYS:
            if '--' + k in a:
                t[k] = float(a[a.index('--' + k) + 1])
        jobs = [(cid, t)]
    for cid, t in jobs:
        fit(cid, t, write)


if __name__ == '__main__':
    main(sys.argv[1:])
