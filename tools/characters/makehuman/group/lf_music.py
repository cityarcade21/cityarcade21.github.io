# 롱폼 모션 영상 반주(2026-12-13 단셀7, 사용자: "배경음향이 계속 같은 문제 개선")
# 예전: 분위기마다 화음 4개를 4초씩 같은 사인파로 되풀이하고, 장면마다 첫 화음부터 다시 시작 → 영상 내내 같은 소리.
# 지금: 분위기마다 진행 여러 개 중 장면마다 다른 것을 고르고(같은 분위기 장면이 이어지면 앞 장면 화음에서 이어 감),
#       화음 길이·조(키)·성부 배치를 장면마다 바꾸고, 악기 층(패드·베이스·피아노·종·선율)을 분위기별로 다르게 쌓고, 잔향을 줌.
# score(scenes, moods, title, n, SR) → 반주 배열(길이 n). scenes = [(제목, 시작 초, 길이 초), ...]
import numpy as np

NOTE = lambda s: 440.0 * 2 ** (s / 12)
CT = {'m': [0, 3, 7, 10], 'M': [0, 4, 7, 11], 'add9': [0, 4, 7, 14], 'sus': [0, 5, 7, 10], 'cl': [0, 1, 7, 12],
      'tt': [0, 6, 7, 13], 'eer': [0, 6, 10, 15], 'm9': [0, 3, 7, 14], 'six': [0, 4, 9, 14]}
# 분위기: 조 중심(A4=0 기준 반음), 진행 후보들, 화음 길이 범위, 패드 밝기(저역 k, 작을수록 밝음)
MOODS = {
    'night': dict(key=-12, minor=True, prog=[[(0, 'm'), (8, 'M'), (3, 'M'), (10, 'sus')], [(0, 'm9'), (5, 'm'), (8, 'M'), (7, 'sus')],
                                             [(0, 'm'), (10, 'M'), (8, 'M'), (7, 'm')], [(5, 'm9'), (0, 'm'), (3, 'M'), (8, 'six')]], cl=(5.0, 7.0), k=36),
    'tense': dict(key=-12, minor=True, prog=[[(0, 'cl'), (1, 'cl')], [(0, 'tt'), (6, 'tt'), (1, 'cl')], [(0, 'cl'), (-1, 'cl'), (3, 'tt')]], cl=(2.5, 3.5), k=28),
    'eerie': dict(key=-12, minor=True, prog=[[(0, 'eer'), (3, 'eer')], [(0, 'eer'), (-2, 'eer'), (1, 'eer')], [(6, 'eer'), (0, 'eer')]], cl=(5.0, 8.0), k=22),
    'light': dict(key=-9, minor=False, prog=[[(0, 'M'), (9, 'm'), (5, 'M'), (7, 'add9')], [(0, 'add9'), (7, 'sus'), (9, 'm'), (5, 'M')],
                                              [(5, 'M'), (7, 'add9'), (4, 'm'), (9, 'm')], [(0, 'six'), (2, 'm9'), (5, 'M'), (7, 'sus')]], cl=(2.5, 3.5), k=12),
    'soft': dict(key=-9, minor=False, prog=[[(5, 'M'), (0, 'add9'), (9, 'm'), (7, 'sus')], [(9, 'm9'), (5, 'M'), (0, 'M'), (7, 'add9')],
                                             [(2, 'm9'), (7, 'add9'), (0, 'M'), (5, 'M')], [(0, 'add9'), (4, 'm'), (5, 'six'), (5, 'm')]], cl=(4.0, 5.5), k=18),
    'warm': dict(key=-9, minor=False, prog=[[(0, 'M'), (4, 'm'), (5, 'M'), (7, 'sus')], [(5, 'M'), (4, 'm'), (2, 'm9'), (7, 'add9')],
                                             [(0, 'add9'), (5, 'add9'), (9, 'm'), (7, 'M')], [(5, 'six'), (7, 'add9'), (4, 'm9'), (9, 'm')]], cl=(3.5, 4.5), k=16),
}
KEYSHIFT = [0, 0, -2, 2, 3, -3]   # 장면마다 조를 조금 옮김(같은 진행도 다른 높이로)


def _ma(x, k):
    c = np.cumsum(np.concatenate([[0.0], x])); y = (c[k:] - c[:-k]) / k; p = len(x) - len(y)
    return np.concatenate([np.full(p // 2, y[0]), y, np.full(p - p // 2, y[-1])])


def lpf(x, k):
    k = max(1, int(k)); return _ma(_ma(x, k), k)


def voicing(pcs, center, prev):
    # 화음 음들을 center 둘레에 놓되, 앞 화음과 가까운 자리로(성부 진행이 매끄럽게)
    out = []
    for i, p in enumerate(pcs):
        tgt = prev[i] if prev and i < len(prev) else center + i * 4
        c = p + 12 * round((tgt - p) / 12)
        out.append(c)
    return sorted(out)


class Synth:
    def __init__(s, n, SR, rng): s.n, s.SR, s.rng = n, SR, rng; s.pad = np.zeros(n); s.dry = np.zeros(n); s.bass = np.zeros(n); s.drum = np.zeros(n)

    def _put(s, buf, a, x):
        if a >= s.n or a + len(x) <= 0: return
        i0 = max(0, a); x = x[i0 - a:]; b = min(s.n, i0 + len(x)); buf[i0:b] += x[:b - i0]

    def padnote(s, t, d, f, g, bright=4):
        N = int((d + 1.6) * s.SR); x = np.arange(N) / s.SR; e = np.minimum(1, x / 1.4) * np.clip((d + 1.6 - x) / 1.6, 0, 1); y = np.zeros(N)
        for dt in (-0.18, 0.0, 0.21):   # 세 겹 살짝 어긋난 음(합창 느낌), 배음은 톱니파처럼 줄어듦
            ph = s.rng.uniform(0, 6.28); ff = f * (1 + dt / 100)
            for h in range(1, bright + 1): y += np.sin(2 * np.pi * ff * h * x + ph * h) / h
        s._put(s.pad, int(t * s.SR), g * e * y * (1 + 0.15 * np.sin(2 * np.pi * s.rng.uniform(0.1, 0.3) * x)))

    def bassnote(s, t, d, f, g):
        N = int((d + 0.6) * s.SR); x = np.arange(N) / s.SR; e = np.minimum(1, x / 0.25) * np.clip((d + 0.6 - x) / 0.6, 0, 1)
        s._put(s.bass, int(t * s.SR), g * e * (np.sin(2 * np.pi * f * x) + 0.25 * np.sin(4 * np.pi * f * x)))

    def pluck(s, t, f, g, dec=3.0, L=2.2):   # 피아노 비슷한 음(배음마다 빨리 사라짐, 약간 어긋난 배음)
        N = int(L * s.SR); x = np.arange(N) / s.SR; y = np.zeros(N)
        for h, a in ((1, 1.0), (2, 0.45), (3, 0.22), (4, 0.12), (5, 0.06)):
            y += a * np.sin(2 * np.pi * f * h * (1 + 0.0004 * h * h) * x) * np.exp(-x * dec * (1 + 0.6 * (h - 1)))
        y *= np.minimum(1, x / 0.004); s._put(s.dry, int(t * s.SR), g * y)

    def bell(s, t, f, g, L=4.0):
        N = int(L * s.SR); x = np.arange(N) / s.SR
        y = np.sin(2 * np.pi * f * x) * np.exp(-x * 0.9) + 0.4 * np.sin(2 * np.pi * f * 2.76 * x) * np.exp(-x * 2.2) + 0.2 * np.sin(2 * np.pi * f * 5.4 * x) * np.exp(-x * 4)
        s._put(s.dry, int(t * s.SR), g * y * np.minimum(1, x / 0.003))


def dance_part(sy, t0, t1, rng, bpm=112):
    # 신나는 춤 음악(2026-12-13 사용자: "배경음악 신나는 걸로"): 4박 킥, 2·4박 손뼉, 8분 하이햇, 뒷박 열린 햇, 당김음 베이스, 뒷박 화음 찌르기, 짧은 후크 선율
    SR = sy.SR; b = 60.0 / bpm; key = -9 + int(rng.choice([0, 2, -3]))
    prog = [(0, 'M'), (7, 'M'), (9, 'm'), (5, 'M')] if rng.random() < .5 else [(9, 'm'), (5, 'M'), (0, 'M'), (7, 'M')]
    def kick(t): N = int(.35 * SR); x = np.arange(N) / SR; f = 45 + 80 * np.exp(-x * 30); sy._put(sy.drum, int(t * SR), .55 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 9))
    def clap(t):
        N = int(.18 * SR); x = np.arange(N) / SR; nz = rng.standard_normal(N); nz = nz - lpf(nz, 6)
        e = np.exp(-x * 28) + .6 * np.exp(-np.maximum(0, x - .012) * 30) * (x > .012); sy._put(sy.drum, int(t * SR), .22 * nz * e)
    def hat(t, op=False):
        L = .22 if op else .05; N = int(L * SR); x = np.arange(N) / SR; nz = rng.standard_normal(N); nz = nz - lpf(nz, 3)
        sy._put(sy.drum, int(t * SR), (.07 if op else .05) * nz * np.exp(-x * (14 if op else 70)))
    bars = int((t1 - t0) / (4 * b)) + 1; hook = [int(rng.choice([0, 2, 4, 7, 9])) for _ in range(6)]
    for br in range(bars):
        tb = t0 + br * 4 * b
        if tb >= t1 - .2: break
        r, ty = prog[br % 4]; pcs = [(key + r + q) % 12 for q in CT[ty]]; v = voicing(pcs, key + 5, None); root = key + r - 24
        while root > key - 14: root -= 12
        for k in range(4):
            tt = tb + k * b
            if tt >= t1 - .05: break
            kick(tt)
            if k % 2 == 1: clap(tt)
            hat(tt); hat(tt + b / 2, op=True)
            for q in v[:3]: sy.pluck(tt + b / 2, NOTE(q + 12), .028, dec=7, L=.4)      # 뒷박 화음 찌르기
        for k, (off, oc) in enumerate(((0, 0), (.75, 0), (1.5, 12), (2, 0), (2.75, 0), (3.5, 7))):   # 당김음 베이스
            tt = tb + off * b
            if tt < t1 - .1: sy.bassnote(tt, b * .45, NOTE(root + oc), .09)
        if br % 2 == 1:   # 두 마디마다 짧은 후크
            for j, deg in enumerate(hook):
                tt = tb + (j * .5 + .5) * b
                if tt < t1 - .2: sy.pluck(tt, NOTE(key + 12 + deg), .06, dec=3.5)


def scene_part(sy, mood, t0, t1, st, rng):
    if mood is None: st['mood'] = None; return   # 반주 없음(2026-12-13 사용자: 중간에 안 나와도 됨)
    if mood == 'dance': dance_part(sy, t0, t1, rng); st['mood'] = 'dance'; return
    M = MOODS[mood]; minor = M['minor']
    # 같은 분위기가 이어지면 앞 진행·화음 자리·조를 이어 받고, 아니면 새로 고름(바로 앞에 쓴 진행은 피함)
    # 장면마다 진행을 새로 고름(바로 앞에 쓴 진행은 피함). 같은 분위기가 이어지면 화음 자리만 이어 받아 매끄럽게 넘어감
    cand = [i for i in range(len(M['prog'])) if i != st.get('last', {}).get(mood, -1)]
    st['pi'] = int(rng.choice(cand)); st['ci'] = 0; st.setdefault('last', {})[mood] = st['pi']
    if st.get('mood') != mood: st['ks'] = int(rng.choice(KEYSHIFT)); st['prev'] = None
    else: st['ks'] = int(rng.choice([k for k in KEYSHIFT if k != st['ks']]))
    # 연주 방식도 장면마다 바꿈: 0 선율, 1 분산화음+드문 종, 2 높은 현 길게+선율, 3 비움(패드·베이스만, 쉬어 가기)
    tx = [x for x in (0, 1, 2, 3) if x != st.get('tx', {}).get(mood, -1)]; tex = int(rng.choice(tx, p=None)); st.setdefault('tx', {})[mood] = tex
    prog = M['prog'][st['pi']]; key = M['key'] + st['ks']; t = t0
    while t < t1 - 0.3:
        cl = rng.uniform(*M['cl']); d = min(cl, t1 - t)
        r, ty = prog[st['ci'] % len(prog)]; pcs = [(key + r + q) % 12 for q in CT[ty]]
        v = voicing(pcs, key + 3, st['prev']); st['prev'] = v; root = key + r - 24
        while root > key - 14: root -= 12
        gp = {'night': .022, 'tense': .018, 'eerie': .016, 'light': .013, 'soft': .016, 'warm': .017}[mood]
        for q in v: sy.padnote(t, d, NOTE(q), gp * rng.uniform(.8, 1.1), bright=3 if mood in ('night', 'eerie', 'soft') else 5)
        if mood == 'tense' and tex != 3:   # 맥박처럼 뛰는 낮은 음 + 가끔 높은 긁힘
            step = rng.choice([0.5, 0.42, 0.6]); k = 0
            while k * step < d:
                sy.pluck(t + k * step, NOTE(root), (.09 if k % 2 == 0 else .05) * rng.uniform(.8, 1.1), dec=9, L=0.5); k += 1
            if rng.random() < .5: sy.bell(t + rng.uniform(0, d * .7), NOTE(v[-1] + 12 + rng.choice([1, 6])), .02)
        elif mood != 'tense':
            sy.bassnote(t, d, NOTE(root), {'night': .05, 'eerie': .03, 'light': .045, 'soft': .04, 'warm': .05}[mood])
        if mood == 'night':   # 드문드문 낮은 피아노 음
            for _ in range(rng.integers(1, 3)): sy.pluck(t + rng.uniform(0, d * .8), NOTE(rng.choice(v) - 12 * rng.integers(0, 2)), .05 * rng.uniform(.6, 1), dec=1.6, L=3.5)
        if mood == 'eerie':   # 먼 종소리(조성 밖 음 섞음)
            for _ in range(rng.integers(1, 3)): sy.bell(t + rng.uniform(0, d * .8), NOTE(rng.choice(v) + 12 + rng.choice([0, 0, 1, 6])), .025 * rng.uniform(.6, 1))
        if mood in ('light', 'warm', 'soft') and tex == 1:   # 분산화음(아래에서 위로, 가끔 내려옴)
            beat = {'light': .25, 'warm': .35, 'soft': .5}[mood]; arp = v + [v[1] + 12, v[2] + 12]; arp = arp if rng.random() < .6 else arp + arp[-2:0:-1]; k = 0
            while k * beat < d - .1:
                sy.pluck(t + k * beat, NOTE(arp[k % len(arp)]), .035 * rng.uniform(.8, 1.05), dec=2.5); k += 1
            if rng.random() < .5: sy.bell(t + rng.uniform(0, d * .6), NOTE(v[-1] + 12), .025)
        if mood in ('light', 'warm', 'soft', 'tense', 'night') and tex == 2:   # 높은 현을 길게(한 옥타브 위 두 음)
            for q in v[-2:]: sy.padnote(t, d, NOTE(q + 12), gp * .45, bright=2)
        if mood in ('light', 'warm', 'soft') and tex in (0, 2):   # 화음 음과 경과음으로 만든 짧은 선율, 리듬은 화음마다 새로 고름
            scale = [0, 2, 4, 5, 7, 9, 11]; hi = sorted(set([(q % 12) for q in v]))
            pat = {'light': [[.5, .25, .25, .5, .5, 1], [.75, .25, .5, .5, 1], [.25, .25, .5, .25, .25, .5, 1]],
                   'warm': [[1, .5, .5, 1, 1], [1.5, .5, 1, 1], [.5, .5, 1, 2]], 'soft': [[1, 1, 2], [2, 1, 1], [1.5, .5, 2]]}[mood]
            beat = {'light': .5, 'warm': .55, 'soft': .7}[mood]; rh = pat[rng.integers(len(pat))]; tt = t + rng.choice([0, beat * .5]); cur = st.get('mel', key + 15)
            for du in rh:
                if tt > t + d - .2: break
                if rng.random() < (.18 if mood != 'soft' else .3): tt += du * beat; continue   # 쉼표
                pcs_ = hi if rng.random() < .7 else [(key + x) % 12 for x in scale]   # 화음 음 70%, 음계 경과음 30%
                pool = [p + 12 * o for p in pcs_ for o in range(-2, 5) if key + 10 <= p + 12 * o <= key + 26]
                pool = [p for p in pool if abs(p - cur) <= 5] or pool; cur = int(rng.choice(pool)); st['mel'] = cur
                g = {'light': .07, 'warm': .06, 'soft': .05}[mood] * rng.uniform(.7, 1.05)
                if mood == 'warm' and rng.random() < .35: sy.bell(tt, NOTE(cur), g * .5, L=3)
                else: sy.pluck(tt + rng.normal(0, .008), NOTE(cur), g, dec={'light': 3.2, 'warm': 2.2, 'soft': 1.6}[mood])
                tt += du * beat
            if mood == 'light' and tex == 0:   # 가볍게 튀기는 화음 반주(뒤 박)
                k = 1
                while k * beat < d:
                    if k % 2: [sy.pluck(t + k * beat, NOTE(q), .02, dec=6, L=.6) for q in v[1:]]
                    k += 1
        st['ci'] += 1; t += cl
    st['mood'] = mood


def score(scenes, moods, title, n, SR, seed=13):
    rng = np.random.default_rng(seed); sy = Synth(n, SR, rng); st = {}
    scene_part(sy, 'soft', 0.0, title + 0.5, st, rng)
    for i, (ti, t0, d) in enumerate(scenes): scene_part(sy, moods[i], t0, t0 + d, st, rng)
    # 장면 분위기에 따라 패드 밝기(저역 거르기)를 천천히 바꿔 섞음
    kk = np.full(n, 30.0)
    for i, (ti, t0, d) in enumerate(scenes): kk[int(t0 * SR):int((t0 + d) * SR)] = MOODS.get(moods[i] or '', {'k': 12})['k']
    kk = _ma(kk, SR)
    darkp, brightp = lpf(sy.pad, 36), lpf(sy.pad, 12); w = np.clip((36 - kk) / 24, 0, 1)
    pad = darkp * (1 - w) + brightp * w
    bass = lpf(sy.bass, 20)
    wet_in = pad * .6 + sy.dry
    try:   # 잔향(지수로 사라지는 잡음 응답)
        from scipy.signal import fftconvolve
        L = int(2.6 * SR); x = np.arange(L) / SR; ir = rng.standard_normal(L) * np.exp(-x * 2.6); ir = lpf(ir, 6); ir /= np.sqrt((ir ** 2).sum())
        wet = fftconvolve(wet_in, ir)[:n] * .5
    except Exception:
        wet = np.zeros(n)
    out = pad + bass + sy.dry + wet + sy.drum
    act = np.abs(out) > 1e-4; r = np.sqrt(np.mean(out[act] ** 2)) + 1e-9 if act.any() else 1.0   # 반주 없는 곳은 빼고 크기 맞춤
    return out / r * 0.09   # 예전 반주와 비슷한 평균 크기
