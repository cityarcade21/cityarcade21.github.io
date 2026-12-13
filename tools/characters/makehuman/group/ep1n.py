# 1화 새판 "깨어남" 영상 감독판(노출 가능, 서서 연기)(2026-12-13 감독11, 사용자: 1회부터 빠른 전개로 다시, 대본 ep1n_lines.json 17줄). 인스타 B안: 꼭지·아랫도리가 보이지 않게
# 셋이 쓰러져 자다 깸 → 앉아서 무릎을 끌어안음(무릎·정강이가 가림, 팔은 자유) → 전구에서 픽시 → 세리나 불(빗나가 벽이 먹음) → 픽시가 벽에 문을 그림 → 문틈·두 눈 → "Kay."
# python3 ep1n.py <out.json> <목소리 폴더> meta | all | t1,t2,..   (EXPO=1 노출 점검 공)
# → HELPX="$(cat wrist.js gest_hands.js fx_ep2.js fx_ep3.js wake.js haircol.js fx_ep1n.js)" python3 mk_ep1.py <makehuman> out.json spec.json → group.js(MODELS=nude.json x3)
import json, math, sys, glob, os
import numpy as np, soundfile as sf
FPS = 24; KK = sys.argv[2]
def sm(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def nv(v): v = np.array(v, float); return v / np.linalg.norm(v)
G = os.path.dirname(os.path.abspath(__file__))
src6 = open(G + '/anim6.py').read(); exec(src6[src6.index('# ---------- 팔 자세'):src6.index('# ---------- 목소리')])   # P['D'] 기본 팔·side()
src = open(G + '/ep1b.py').read(); exec(src[src.index('def sym('):src.index('# 1 넓게 위에서')].replace('CL = [', 'CL0 = ['))   # 자세(LIMP 등)·cover·PL0
# ---------- 목소리 ----------
L = json.load(open(KK + '/lines.json')); aud = {}; env = {}
WHO = {'kay': 0, 'bess': 1, 'se': 2, 'vo': -1}
for n in range(len(L)):
    f = sorted(glob.glob(f'{KK}/l{n:02d}_*.wav'))[0]; a, sr = sf.read(f); aud[n] = (a, sr)
    hop = sr // FPS; k = len(a) // hop; r = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2)) for i in range(k)]); env[n] = np.clip(r / (np.percentile(r, 90) + 1e-6), 0, 1.2)
dur = lambda n: len(aud[n][0]) / aud[n][1]
GAP = {4: 1.7, 8: 1.2, 11: 1.0, 14: 1.5}   # 4 앞: 픽시가 전구에서 떨어짐, 8 앞: 불, 11 앞: 문 그리기 시작, 14 앞: 문틈·두 눈
START = [3.6]
for n in range(1, len(L)): START.append(START[-1] + dur(n - 1) + GAP.get(n, 0.3))
def S(n): return START[n]
def E(n): return START[n] + dur(n)
lines = [(S(n), E(n), n) for n in range(len(L))]
DUR = round(E(len(L) - 1) + 1.8, 2)
WAKE = 1.7                       # 넓게 조는 컷 → 케이 얼굴(눈 뜸). 처음부터 앉은 채 졸다 깸(2026-12-13 사용자)
SITT = 2.9                       # 앉은 컷 시작
PX0 = E(3) + 0.25                # 픽시가 전구에서 떨어짐(킥킥)
FI0 = S(7) + 0.35; FI1 = 1.0     # 불(세리나 오른손), 길이
DR0 = E(10) + 0.25; DR1 = DR0 + 3.2   # 문 그리기
GP0 = E(13) + 0.25               # 문틈 열림
EY0 = GP0 + 0.8                  # 두 눈
# ---------- 자리 ----------
WALLZ = -2.27; BULB = np.array([0, 2.27, 0])
PLN = [[-0.72, -0.15, 162], [0.72, -0.15, -162], [0.0, 0.25, 180]]   # 앉은 자리: 셋 다 벽(-z) 쪽, 케이 왼쪽·베스 오른쪽·세리나 가운데 뒤
HEADH = 1.56
def fwd(i): a = math.radians(PLN[i][2]); return np.array([math.sin(a), 0, math.cos(a)])
def left(i): a = math.radians(PLN[i][2]); return np.array([math.cos(a), 0, -math.sin(a)])
MODE = ['stand']
def headp(i): return np.array([PLN[i][0], 0.98 if MODE[0] == 'sit' else HEADH, PLN[i][1]])
# 무릎 끌어안기(앉음): 허벅지를 가슴 쪽으로 세우고 상체를 숙임
HUG = dict(**sp([0, 0.9, 0.42], [0, 0.88, 0.45], [0, 0.92, 0.38], [0, 0.95, 0.3], [0, 1, 0.1]),
           thigh_l=[-0.04, 0.82, 0.57], calf_l=[-0.05, -0.93, 0.36], foot_l=[0, -0.35, 0.94],
           thigh_r=[0.04, 0.82, 0.57], calf_r=[0.05, -0.93, 0.36], foot_r=[0, -0.35, 0.94])
SITB = dict(**sp([0, 1, 0.05], [0, 1, 0.08], [0, 1, 0.08], [0, 0.98, 0.15], [0, 1, 0.1]),
            thigh_l=[-0.12, 0.45, 0.88], calf_l=[0.02, -0.85, 0.5], foot_l=[0, -0.4, 0.9],
            thigh_r=[0.12, 0.45, 0.88], calf_r=[-0.02, -0.85, 0.5], foot_r=[0, -0.4, 0.9])
X0, X1, Y0, Y1 = -0.45, 0.45, 0.02, 1.98
GW = 0.2; GAPC = np.array([X1 - GW / 2, 1.25, WALLZ]); EYEP = np.array([X1 - GW / 2, 1.45, WALLZ])
SEG = [((X0, Y0), (X0, Y1)), ((X0, Y1), (X1, Y1)), ((X1, Y1), (X1, Y0))]
SEGL = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in SEG]; TOT = sum(SEGL)
def door_pt(u):
    d = u * TOT
    for (a, b), l in zip(SEG, SEGL):
        if d <= l: k = d / l; return np.array([a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, WALLZ + 0.07])
        d -= l
    return np.array([X1, Y0, WALLZ + 0.07])
HOV = np.array([0.05, 2.12, -0.85])     # 셋 앞 위에서 떠 있음
DODGE = np.array([0.55, 1.95, -1.4])    # 불을 피해 위로
def wob(c, t): return c + np.array([0.03 * math.sin(t * 3.1), 0.04 * math.sin(t * 2.3), 0.03 * math.sin(t * 1.7)])
def pix(t):
    if t < PX0: return None
    if t < PX0 + 1.1:   # 전구에서 툭 떨어져 통통
        u = (t - PX0) / 1.1; p = BULB * (1 - sm(u)) + HOV * sm(u); p = p + np.array([0, 0.12 * math.sin(u * math.pi * 3) * (1 - u), 0]); return p
    if t < FI0 + 0.1: return wob(HOV, t)
    if t < FI0 + 0.45: u = sm((t - FI0 - 0.1) / 0.35); return wob(HOV, t) * (1 - u) + wob(DODGE, t) * u
    if t < DR0 - 0.6: return wob(DODGE, t)
    if t < DR0: u = sm((t - DR0 + 0.6) / 0.6); return wob(DODGE, t) * (1 - u) + door_pt(0) * u
    if t < DR1: return door_pt((t - DR0) / (DR1 - DR0))
    if t < DR1 + 0.6: u = sm((t - DR1) / 0.6); return door_pt(1) * (1 - u) + wob(HOV + np.array([0.2, 0.1, -0.4]), t) * u
    return wob(HOV + np.array([0.2, 0.1, -0.4]), t)
def doorp(t): return 0.0 if t < DR0 else min(1.0, (t - DR0) / (DR1 - DR0))
def doorg(t): return 0.15 + 0.25 * sm((t - DR1) / 0.5) * (1 - 0.4 * sm((t - GP0) / 0.8))
def gapw(t): return 0.0 if t < GP0 else GW * sm((t - GP0) / 0.8)
def eyes(t):
    if t < EY0: return 0, 0
    k = sm((t - EY0) / 0.4); cl = 0
    for b in (EY0 + 0.9, S(16) + 0.3):
        if b <= t < b + 0.18: cl = math.sin(math.pi * (t - b) / 0.18)
    return k, cl
def vo_env(t):
    for (t0, t1, n) in lines:
        if L[n][0] == 'vo' and t0 - 0.05 <= t < t1 + 0.1: k = int((t - t0) * FPS); e = env[n]; return float(e[min(max(k, 0), len(e) - 1)])
    return 0.0
# ---------- 표정·시선·팔 시간표 ----------
FACE = [[(0, {'neutral': 1}, 0.3)] for _ in range(3)]; LOOK = [[] for _ in range(3)]; ARMS = [[] for _ in range(3)]
def face(i, tk, f, tr=0.3): FACE[i].append((tk, f, tr))
def look(i, tk, tgt, tr=0.4): LOOK[i].append((tk, tgt, tr))
def arm(i, tk, kind, t1=None): ARMS[i].append((tk, t1 if t1 is not None else 1e9, kind))   # kind: ('pt',목표이름) 가리킴 | ('fire',) 불
for i in range(3): look(i, 0, 'C', 0.01)
face(0, SITT, {'wide': 0.8}); look(0, SITT, 'AROUND', 0.3)                       # 케이 "Where are we?" 두리번
face(1, S(1) - 0.2, {'wide': 0.6, 'frown': 0.3}); look(1, S(1) - 0.3, 'DOWN', 0.3); look(1, E(1) - 0.2, 'K', 0.3)   # 베스 "Where are our clothes?" 자기 몸을 내려다봄
face(2, S(2) - 0.2, {'glare': 1}); look(2, S(2) - 0.3, 'K', 0.3)               # 세리나 "Eyes up, Kay." 케이를 노려봄
face(0, S(3) - 0.1, {'aloof': 0.8}); look(0, S(3) - 0.2, 'UPL', 0.3)            # 케이 "They are up." 위를 봄
for i, k in ((2, 0.1), (0, 0.3), (1, 0.4)): look(i, PX0 + k, 'PX', 0.3); face(i, PX0 + k, {'wide': 0.7}, 0.25)
face(2, S(4), {'frown': 0.6, 'focus': 0.4}); arm(2, S(4) - 0.15, ('pt', 'PX'), E(4) + 0.3)    # 세리나 "Up there." 가리킴
face(1, S(5), {'aloof': 0.6, 'brow': 0.4}); face(0, S(6), {'annoy': 0.7})
face(2, S(7) - 0.2, {'glare': 1}); arm(2, S(7) - 0.25, ('fire',), FI0 + FI1 + 0.4)         # "Fire!"
for i in (0, 1): look(i, FI0 + 0.4, 'PX', 0.3)
face(0, S(8), {'brow': 0.5, 'aloof': 0.4}); look(0, S(8) - 0.2, 'S', 0.3)         # "You missed."
look(2, S(9) - 0.3, 'WALL', 0.3); face(2, S(9), {'wide': 0.5, 'frown': 0.4})       # "The wall ate it."
look(1, S(10) - 0.2, 'WALL', 0.3); face(1, S(10), {'aloof': 0.7})                  # "Walls don't eat."
for i, k in ((0, 0.2), (1, 0.35), (2, 0.5)): look(i, DR0 + k, 'PX', 0.35); face(i, DR0 + k, {'wide': 0.6, 'focus': 0.3})
arm(0, S(11) - 0.2, ('pt', 'DOOR'), E(11) + 0.4)                                    # 케이 "She's drawing a door." 가리킴
face(2, S(12), {'glare': 0.8}); face(1, S(13), {'aloof': 0.8, 'brow': 0.3})
for i, k in ((0, 0.1), (1, 0.25), (2, 0.3)): look(i, GP0 + k, 'GAP', 0.3); face(i, EY0 + k, {'wide': 1}, 0.2)
arm(0, S(14) - 0.2, ('pt', 'GAP'), E(14) + 0.3)                                     # "Something's in there."
face(0, S(16) - 0.2, {'wide': 0.9, 'frown': 0.3})
for i in (1, 2): look(i, S(16) - 0.2, 'K', 0.4)
for K in FACE + LOOK: K.sort(key=lambda k: k[0])
def tgt_of(i, v, t):
    if not isinstance(v, str): return np.array(v, float)
    h = headp(i)
    if v == 'C': return h + fwd(i) * 2 + np.array([0, -0.2, 0])
    if v == 'AROUND': a = math.sin((t - SITT) * 2.2) * 0.9; return h + fwd(i) * 1.5 + left(i) * a + np.array([0, 0.5, 0])
    if v == 'DOWN': return h + fwd(i) * 0.5 + np.array([0, -0.9, 0])
    if v == 'UPL': return h + fwd(i) * 1.5 - left(i) * 1.2 + np.array([0, 0.9, 0])
    if v == 'PX': p = pix(t); return p if p is not None else BULB
    if v == 'WALL': return np.array([0, 1.0, WALLZ])
    if v == 'DOOR': return np.array([0, 1.1, WALLZ])
    if v == 'GAP': return GAPC
    return headp({'K': 0, 'B': 1, 'S': 2}[v])
def look_at(i, t):
    cur = tgt_of(i, 'C', t)
    for (k0, v, tr) in LOOK[i]:
        x = sm((t - k0) / tr)
        if x <= 0: break
        cur = cur * (1 - x) + tgt_of(i, v, t) * x
    return cur
def face_at(i, t):
    f = {'neutral': 1}
    for (k0, nf, tr) in FACE[i]:
        x = sm((t - k0) / tr)
        if x <= 0: break
        keys = set(f) | set(nf); f = {k: f.get(k, 0) * (1 - x) + nf.get(k, 0) * x for k in keys}
    return f
def mouth(i, t):
    m = 0
    for (t0, t1, n) in lines:
        if WHO[L[n][0]] == i and t0 <= t < t1: k = int((t - t0) * FPS); e = env[n]; m = max(m, e[min(k, len(e) - 1)])
    return m
def blink(i, t):   # 3~4초마다 깜빡임
    ph = (t + i * 1.3) % (3.1 + 0.4 * i)
    return math.sin(math.pi * ph / 0.16) if ph < 0.16 else 0
WK = [WAKE + 0.25, SITT + 0.15, SITT + 0.45]   # 깨는 시각(케이 먼저)
def droop(i, t): return 1 - sm((t - WK[i]) / 0.7)   # 1이면 졸며 고개를 떨굼
def headY(i, t):   # 시선 → 몸 기준 목·머리 방향(숙인 상체 위에서 고개를 듦)
    d = look_at(i, t) - headp(i); lx = float(np.dot(d, left(i))); lz = float(np.dot(d, fwd(i))); ly = float(d[1])
    yaw = max(-55, min(55, math.degrees(math.atan2(lx, max(lz, 0.05)))))
    pit = max(-35, min(40, math.degrees(math.atan2(ly, math.hypot(lx, lz)))))   # 위가 +
    dr = droop(i, t); pit = pit * (1 - dr) - 40 * dr; yaw = yaw * (1 - dr) + 12 * dr * (1 if i == 1 else -1)
    base = 0.1 + 0.04 * math.sin(t * 2.1 + i)
    hz = base - math.sin(math.radians(pit)) * 0.9
    Y = dict(SITB); Y['neck_01'] = [0, 0.95, 0.3 - math.sin(math.radians(pit)) * 0.4]; Y['head'] = [0, 1, hz]
    if dr > 0.01:   # 졸며 고개를 떨굼, 등도 조금 굽힘
        mix = lambda a, b: [a[k] * (1 - dr) + b[k] * dr for k in range(3)]
        Y['neck_01'] = mix(Y['neck_01'], [0, 0.6, 0.8]); Y['head'] = mix(Y['head'], [0, 0.25, 0.97]); Y['spine_03'] = mix(Y['spine_03'], [0, 0.9, 0.42])
    Y['rot'] = {'neck_01': [0, 1, 0, yaw * 0.4], 'head': [0, 1, 0, yaw * 0.6]}
    return Y
# 서서 가리기(ep1b STC 값): 케이 왼팔 가슴·오른팔 아래, 베스·세리나 오른팔 가슴·왼팔 아래. 동작은 아래 가리던 팔로(그 컷은 가슴 위만 찍음)
CV = [('l', 'r'), ('r', 'l'), ('r', 'l')]
CHO = [{'dy': -0.1, 'dz': -0.03}, {'dy': -0.1, 'hand': 'coverflat'}, {'dy': -0.1}]
LEGS = ['r', 'l', 'l']   # 안쪽으로 굽히는 다리
CRO = [{'dy': 0.9, 'dz': -0.07, 'dx': -0.55}, {'dy': -0.06}, {'dy': -0.06}]
# ---------- 카메라 ----------
A = np.array
def AIMC(i, off, tdy=0.0, fov=34): return ('aim', i, off, tdy, fov)
# 샷 크기(2026-12-13 감독12, 사용자: 어깨에서 자르거나(얼굴) 배꼽에서 자르기(상체 전부), 애매하게 자르지 않기). 머리 뼈 기준 위·아래 끝
FR = {'xc': (0.21, -0.15), 'cu': (0.27, -0.42), 'md': (0.28, -0.55), 'ms': (0.27, -0.80)}   # xc 목(사용자 B+목 조금 더), cu 가슴 아래(C), md 가슴 더 아래(D), ms 배꼽
if os.environ.get('FRCU'): FR['cu'] = tuple(float(x) for x in os.environ['FRCU'].split(','))   # cu 어깨선, ms 배꼽
def _off(f, ang, d, cy):
    a = math.radians(ang); v = f * math.cos(a) + np.array([f[2], 0, -f[0]]) * math.sin(a); v = nv(v) * d
    return [round(float(v[0]), 3), round(float(cy), 3), round(float(v[2]), 3)]
def SH(i, kind, ang=0.0, d=None):   # 한 사람. ang +는 그 사람 왼쪽으로 돌아감(80쯤이면 옆모습)
    top, bot = FR[kind]; d = d or {'xc': 0.8, 'cu': 1.0, 'md': 1.15}.get(kind, 1.45); cy = (top + bot) / 2
    fov = math.degrees(2 * math.atan((top - bot) / 2 / d)); return ('aim', i, _off(fwd(i), ang, d, cy), cy, round(fov, 2))
def TW(i, j, kind, ang=0.0, d=None, k=1.0):   # 두 사람: i가 카메라 쪽 앞, j가 뒤로 겹쳐 보이게(세로 화면이라 옆으로 나란히는 안 들어감). 자리는 JS AIM2가 실제 머리로 계산
    top, bot = FR[kind]; d = d or (1.9 if kind == 'cu' else 2.4); cy = (top + bot) / 2; span = (top - bot) * 1.2
    return ('aim2', i, j, k, ang, d, cy, round(math.degrees(2 * math.atan(span / 2 / d)), 2))
CAMS = [   # 2026-12-13 감독12: 어깨(cu)·배꼽(ms)에서 자름, 2인샷·옆모습 섞음
    (0, WAKE, ('w', A([0.1, 1.5, -2.5]), A([0.0, 0.6, 0.0]), 48)),             # 셋이 앉은 채 졸고 있음(앞에서 넓게)
    (WAKE, SITT, ('aim', 0, [-0.25, -0.35, -0.8], -0.05, 32)),   # 아래에서(고개 숙인 얼굴이 보이게)                                              # 케이 얼굴: 눈을 뜨고 고개를 듦
    (SITT, S(1), SH(0, 'ms', 25)),                                              # 케이 "Where are we?"
    (S(1), S(2), SH(1, 'ms', -25)),                                             # 베스 "Where are our clothes?"
    (S(2), S(3), TW(0, 2, 'ms')),                                           # 세리나·케이 2인 "Eyes up, Kay."
    (S(3), PX0, SH(0, 'cu', -65)),                                               # 케이 옆모습 "They are up."
    (PX0, PX0 + 1.3, ('w', A([0.0, 0.55, 1.4]), A([0.0, 1.85, -0.9]), 58)),       # 뒤 아래에서 전구 → 픽시가 떨어짐
    (PX0 + 1.3, S(5), SH(2, 'ms', -20, 1.7)),                                   # 세리나 "Up there." 가리킴
    (S(5), S(6), TW(1, 2, 'ms', 15)),                                          # 베스·케이 2인 "A fairy."
    (S(6), S(7), SH(0, 'xc', 20)),                                              # 케이 "So she took our clothes."
    (S(7), FI0 + 0.2, SH(2, 'ms', 35)),                                         # 세리나 "Fire!"(손이 얼굴을 가리지 않는 왼쪽에서)
    (FI0 + 0.2, S(8), ('w', A([0.3, 1.0, -1.5]), A([0.0, 1.5, 0.25]), 56)),     # 벽 앞 아래에서 올려봄(팔이 얼굴 위로, 불이 머리 위로 지나감)
    (S(8), S(9), TW(0, 2, 'ms', -15)),                                           # 케이·세리나 2인 "You missed."
    (S(9), S(10), SH(2, 'md', 0)),                                              # 세리나 "The wall ate it." 벽을 봄
    (S(10), DR0, SH(1, 'ms', -80)),                                             # 베스 옆모습 "Walls don't eat."
    (DR0, S(12), ('w', A([0.1, 1.95, 1.7]), A([0.0, 1.05, -2.27]), 50)),           # 뒤에서 넓게: 픽시가 문을 그림
    (S(12), S(13), SH(2, 'cu', 20)),                                         # 세리나 "Or a trap."
    (S(13), GP0, SH(1, 'xc', -15)),                                             # 베스 "Both."
    (GP0, S(14), ('w', A([-0.35, 1.3, -0.9]), A([0.3, 1.25, -2.27]), 46)),        # 문틈이 열리고 두 눈
    (S(14), S(15), SH(0, 'ms', 25)),                                            # 케이 "Something's in there." 가리킴
    (S(15), S(16), ('w', A([-0.2, 1.45, -1.1]), A([0.35, 1.35, -2.27]), 40)),       # 틈 속 두 눈 가까이 "Kay."
    (S(16), DUR, SH(0, 'xc', 10)),                                              # 케이 "...It knows my name." 가까이
]
KWIDE = float(os.environ.get('KWIDE', 0.35))
SY = float(os.environ.get('SY', 0.12))   # 고개 돌릴 때 몸통 몫(scene.js 기본 0.35는 세리나 상체가 비틀림)
CAMX = os.environ.get('CAMX');
if CAMX: exec(CAMX)
def cam_at(t):
    c = [c for c in CAMS if c[0] <= t][-1]; u = (t - c[0]) / max(0.01, c[1] - c[0]); return c, u
# ---------- 프레임 ----------
J = lambda v: json.dumps([round(float(x), 4) for x in v])
def frame(t):
    STAND = [None] * 3
    c, u = cam_at(t); post = "window.__LOG='';EXPOCLR();CAMUP([0,1,0]);SHOWBULB(1);GLINT(1,0);window.PIXL=0.3;window.DOORL="+os.environ.get('DOORL','0.12')+";window.EYESC=3;"
    lying = False; sitting = t < PX0; MODE[0] = 'sit' if sitting else 'stand'
    place = PL0 if lying else [list(p) for p in PLN]
    for i in range(3):
        f = face_at(i, t)
        if lying:
            op = 0 if i else sm((t - WAKE - 0.2) / 0.8)   # 케이만 눈을 뜸
            fm = [['blink', round(1 - op * 0.6, 3)]] + ([['brow', 0.2 * op]] if i == 0 else [])
            post += "BODY(%d,%s);window.HAIRCOL&&HAIRCOL(%d);" % (i, json.dumps({'Y': LIMPM if i != 1 else LIMP, 'fm': fm}), i)
            continue
        if i == 0 and 'wide' in f: f['wide'] *= KWIDE   # 케이 눈 크게 뜨기 줄임(2026-12-13 사용자: 너무 크게 떠서 이상함)
        fm = [[k, round(v, 3)] for k, v in f.items() if v > 0.01] + [['talk', round(min(mouth(i, t), 1), 3)]]
        b = max(blink(i, t), droop(i, t))
        if b > 0: fm.append(['blink', round(b, 3)])
        if sitting:
            post += "BODY(%d,%s);REST(%d);" % (i, json.dumps({'Y': headY(i, t), 'fm': fm}), i); continue
        STAND[i] = {'look': [round(float(x), 4) for x in look_at(i, t)], 'fm': fm}
        free = None
        for (k0, k1, kind) in ARMS[i]:
            if k0 <= t < k1: free = kind
        ik = {sd: dict(P['D'][sd]) for sd in 'lr'}; hr = 'relax'
        if free:   # 오른팔: 어깨에서 목표 쪽(몸 기준), IKAPPLY가 쇄골도 올림
            p = tgt_of(i, free[1], t) if free[0] == 'pt' else pix(FI0)
            sh = np.array([PLN[i][0], 1.42, PLN[i][1]]) - left(i) * 0.17; v = p - sh
            d = nv([float(np.dot(v, left(i))), float(v[1]), float(np.dot(v, fwd(i)))])
            up = np.array([0, 1.0, 0])
            if free[0] == 'pt': ik['r'] = side(list(d * 0.93), [-0.3, -1, 0.1], list(nv(d + np.array([0, 0.12, 0])))); hr = 'point'
            else: ik['r'] = side(list(d * 0.9), [-1, -0.6, -0.2], list(0.55 * up + 0.6 * d), list(0.3 * up - d)); hr = 'open'
        STAND[i]['ik'] = {sd: {k: (None if v is None else ([round(float(x), 4) for x in v] if hasattr(v, '__len__') else round(float(v), 3))) for k, v in ik[sd].items()} for sd in 'lr'}; STAND[i]['hr'] = hr
    if os.environ.get('EXPO'): post += 'EXPO();'
    p = pix(t)
    if p is None: post += "PIXIE([0,0,0],0,[]);"
    else: post += "PIXIE(%s,1,%s);" % (J(p), json.dumps([[round(float(x), 4) for x in (pix(t - 0.035 * (j + 1)) if pix(t - 0.035 * (j + 1)) is not None else p)] for j in range(14)]))
    fp = pix(FI0); hs = headp(2); fd = nv(np.array([0.0, 0.9, WALLZ]) - hs)   # 불은 픽시 옆을 지나 벽 가운데로
    post += "window.FIREHAND='r';window.FIREDIR=%s;window.FIREEND=%.2f;window.SMOKEC=new __S.T.Vector3(0,1.0,%.3f);FIRE(2,%s);" % (J(fd), FI1, WALLZ + 0.05, 'null' if t < FI0 or t > FI0 + FI1 + 1.8 else '%.3f' % (t - FI0))
    post += "DOOR(%.4f,%.3f);GAP(%.4f,%.3f);EYES(%.3f,%.3f,%s);" % (doorp(t), doorg(t) if t >= DR0 else 0, gapw(t), float(os.environ.get('GAPB', 0.1)), *eyes(t), J(EYEP))
    if c[2][0] == 'aim': _, i, off, tdy, fov = c[2]; post += "AIM(%d,'head',%s,%s,%s);" % (i, json.dumps(off), tdy, fov); cam, tg, fov = [0, 1, 3], [0, 1, 0], fov
    elif c[2][0] == 'aim2': _, i, j, k, ang, d, cy, fov = c[2]; post += "AIM2(%d,%d,%s,%s,%s,%s,%s);" % (i, j, k, ang, d, cy, fov); cam, tg, fov = [0, 1, 3], [0, 1, 0], fov
    elif c[2][0] == 'ep1b': post += "AIML(0,'head',[-0.2,0.0,0.75],0,26);"; cam, tg, fov = [0, 1, 3], [0, 1, 0], 26
    else:
        _, cam, tg, fov = c[2]; dr = 0.04 * u; cam = cam + (tg - cam) * dr
    post += os.environ.get('POSTX', '')
    poses = [{"look": (STAND[i] or {}).get('look', [0, 1.5, 3]), "fm": (STAND[i] or {}).get('fm', [["neutral", 1]]), "lean": [0, 0, 0], "extra": [0, 0, 0], "hl": "relax", "hr": (STAND[i] or {}).get('hr', 'relax'), "ik": (STAND[i] or {}).get('ik'), "sy": SY, "arms": {"l": {}, "r": {}}} for i in range(3)]
    return {"place": place, "poses": poses, "post": post, "cam": [round(float(x), 4) for x in cam], "tgt": [round(float(x), 4) for x in tg], "fov": fov}
mode = sys.argv[3] if len(sys.argv) > 3 else 'all'
if mode == 'meta':
    json.dump({'cuts': [c[0] for c in CAMS], 'lines': lines, 'dur': DUR, 'ev': {'PX0': PX0, 'FI0': FI0, 'FI1': FI1, 'DR0': DR0, 'DR1': DR1, 'GP0': GP0, 'EY0': EY0, 'WAKE': WAKE, 'SITT': SITT}}, open(sys.argv[1], 'w')); print('dur', DUR, 'frames', int(DUR * FPS))
else:
    ts = [float(x) for x in mode.split(',')] if mode != 'all' else [f / FPS for f in range(int(FPS * DUR))]
    json.dump([frame(t) for t in ts], open(sys.argv[1], 'w')); print(len(ts))
