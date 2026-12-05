# 복싱 릴스 2판: 골반 이동·발 고정·주먹 목표 지점(fight.js)으로 이어지는 움직임 만들기 (2026-12-04, ACTION_PATTERNS.md 기준)
# python3 reel2_frames.py 출력폴더 [장면이름]  → 출력폴더/reel.json, 출력폴더/hits.txt(임팩트 장 번호, 소리 맞추기용)
# 찍기: VW=720 VH=1280 EXTRA=yoga.js,fight.js MHDIR=../game MODEL=hero_game.json python3 run.py 출력폴더/reel.json 출력폴더/f
# 엄지 끝(t3)은 동작마다: 가드 0.1(삐져나오지 않게), 잽 0.2·크로스와 훅 0.14(엄지가 보이되 주먹 아래로 나오지 않게). 30fps 기준. 부위마다 늦게 출발(골반 0, 허리 1, 팔·고개 2장)해서 힘이 발 → 골반 → 몸통 → 팔로 전달되게 한다.
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nat
NAT = os.environ.get('NAT') == '1'   # NAT=1: 자연스러움 개선판(곡선 min-jerk·오버슈트, 손·머리 팔로우스루, 숨쉬기·무게 흔들림·눈 깜빡임)

SUB = int(os.environ.get('SUB', '1'))   # SUB=2면 60fps(30fps 장면 사이에 실제 중간 자세를 한 장씩 더 찍는다, 2026-12-04 뚝뚝 끊김 해결)
OUT = sys.argv[1]; SCENE = sys.argv[2] if len(sys.argv) > 2 else 'test3'
os.makedirs(OUT, exist_ok=True)

# ---- 자세 정의 (모델 단위 약 10cm, 인물 기준 x=왼쪽 y=위 z=앞) ----
FL, FR = [0.75, -7.37, 1.75], [-0.95, -7.37, -1.75]   # 앞발(왼발), 뒷발 발목 위치: 어깨너비 약 1.3배
GUARD = dict(pp=[0, -1.05, 0], py=-32, tw=-4, ln=14, sd=0, hy=0, nd=10,
             fl=FL, fr=FR, yl=-22, yr=-50, el=0, er=0.25,
             L=dict(c=[1.85, 0.2, 2.0], d=[0, 0, 1], r=0.95, k=0, e=[0.25, -1, -0.1], u=[0, 0.2, 1], w=8),
             R=dict(c=[-0.68, 0.25, 1.9], d=[0, 0, 1], r=0.95, k=0, e=[-0.3, -1, -0.1], u=[0, 0.2, 1], w=8))


def P(**kw):
    o = json.loads(json.dumps(GUARD))
    for k, v in kw.items():
        if k in ('L', 'R'): o[k].update(v)
        else: o[k] = v
    return o


# 잽: 골반 조금, 앞발 쪽 체중, 왼팔 뻗기
JAB = P(pp=[0.05, -1.1, 0.45], py=-42, tw=-6, ln=16, L=dict(d=[-0.12, 0.12, 1], r=0.97, k=1, w=0, e=[1, -0.2, 0], u=[0, 1, 0], t3=0.2))
# 크로스: 골반·몸통이 돌고(앞 기준 -32 → +12), 뒷발 뒤꿈치 들림·회전, 체중 앞으로, 머리 살짝 낮게
CROSS = P(pp=[0.1, -1.25, 0.85], py=8, tw=6, ln=16, yr=-12, er=1.0, nd=12,
          L=dict(c=[2.1, 0.5, 1.5]),   # 가드 주먹을 바깥·위로 조금 빼서 뻗은 주먹과 화면에서 겹치지 않게(전에는 두 주먹이 한 덩어리로 보였다)
          R=dict(d=[0.2, 0.09, 1], r=0.98, k=1, w=0, e=[-1, -0.25, 0], u=[0, 1, 0], t3=0.14))
# 리드 훅 예비동작: 반대로 살짝 감기
HOOK_PRE = P(pp=[0.05, -1.15, 0.35], py=-18, tw=-2)
# 리드 훅: 팔꿈치 90도, 몸통이 뒤쪽으로 크게 돈다. 앞발 뒤꿈치가 바깥으로, 체중 뒤로
HOOK = P(pp=[-0.1, -1.2, -0.15], py=-62, tw=-10, ln=14, yl=-62, el=0.55, er=0, hy=6,
         L=dict(c=[-0.3, -0.3, 3.4], k=0, w=0, e=[1, 0.05, -0.3], u=[0, 1, 0.2], t3=0.14))

# ---- 새 동작 (2026-12-04, 사용자: 동작이 3개로만 보임 → 모양이 다른 펀치 추가. ACTION_PATTERNS 4장) ----
# 어퍼컷(뒷손): 무릎을 굽혀 내려갔다가 다리를 펴며 주먹이 몸 가까이 수직으로 올라간다
UPPER_PRE = P(pp=[0.0, -2.0, 0.2], py=14, tw=4, ln=10, nd=8, R=dict(c=[-0.5, -1.5, 1.6], k=0, e=[-0.3, -1, -0.2], u=[0, 0.2, 1], t3=0.1))
UPPER = P(pp=[0.1, -1.4, 0.6], py=-6, tw=-2, ln=4, nd=4, er=0.8, R=dict(c=[-0.9, 0.6, 2.3], k=0, e=[-0.5, -1, 0.2], u=[0, 0.3, 1], t3=0.14))   # 얼굴을 가리지 않게 바깥으로
# 바디샷(앞손 훅): 허리는 펴고 무릎으로 내려가 배 높이로 친다
BODY = P(pp=[0.0, -2.7, 0.5], py=-40, tw=-8, ln=12, nd=10, yl=-45, el=0.4,
         L=dict(c=[0.4, -2.3, 3.0], k=0, e=[1, -0.3, -0.2], u=[0, 1, 0.1], t3=0.14))
# 리어 훅(뒷손 훅): 리드 훅의 반대 방향
REAR_HOOK = P(pp=[0.1, -1.25, 0.3], py=22, tw=10, ln=14, yr=-10, er=0.8, hy=-4,
              R=dict(c=[0.3, -0.2, 3.3], k=0, e=[-1, 0.05, -0.3], u=[0, 1, 0.2], t3=0.14))
# 오버핸드(뒷손): 위에서 반원을 그리며 떨어진다, 무릎이 더 굽는다
OVER_PRE = P(pp=[0.0, -1.5, 0.2], py=-20, tw=-6, ln=8, R=dict(c=[-0.9, 1.6, 0.9], k=0, e=[-1, 0.8, -0.4], u=[0, 0.3, 1], t3=0.1))
OVER = P(pp=[0.1, -1.9, 0.9], py=14, tw=10, ln=22, nd=12, er=1.0, yr=-12,
         R=dict(c=[0.5, 0.4, 3.3], k=0, e=[-1, 0.6, -0.1], u=[0, 0.9, 0.5], t3=0.14))

CAM = dict(ty=1.02, cy=0.82, d=4.3, bx=-0.015)   # 화면 배치 B(2026-12-04 사용자 선택): 무릎 위~머리가 화면 높이 약 70%, 가슴 높이에서 살짝 올려다봄. 얼굴은 안전 영역 안, 훅 주먹이 왼쪽 끝에 잘리지 않게(크로스 때 가드 주먹은 오른쪽 버튼 밑을 잠깐 지나감)
MOOD = 'gym'
DQS_MIX = 0.45   # 피부 계산: 기존 방식 55% + 듀얼 쿼터니언 45%로 섞기(0.6·0.45·0.3 비교 후)(주먹 부피 살리고 엄지 사이 깨짐 줄이기, fight.js enableDQS)
YAW = 20   # 펀치가 카메라 쪽 사선(화면 왼쪽 앞)으로 나가게
DUO_SET = {}   # 둘이 나오는 장면이 채움: kinds(펀치 종류), yev(유키가 먼저 치는 장)
YAWK = []   # 몸 돌리기(위빙 뒤 측면에서 치기, 2026-12-04 사용자): [(30fps 장, 각도)] 장면이 채운다. 음수 = 화면 왼쪽을 보며 돌아섬(-70이면 옆모습)


def yaw_at(f):
    if not YAWK: return YAW
    for (fa, ya), (fb, yb) in zip(YAWK, YAWK[1:]):
        if fa <= f <= fb:
            t = (f - fa) / max(1e-6, fb - fa); return ya + (yb - ya) * t * t * (3 - 2 * t)
    return YAWK[0][1] if f < YAWK[0][0] else YAWK[-1][1]


def ease(name, t):
    if name == 'out': return 1 - (1 - t) ** 3
    if name == 'io': return nat.minjerk(t) if NAT else t * t * (3 - 2 * t)
    return t


def flat(Pz):  # 자세 → 숫자 목록 (섞기용)
    v = Pz['pp'] + [Pz[k] for k in ('py', 'tw', 'ln', 'sd', 'hy', 'nd', 'yl', 'yr', 'el', 'er')] + Pz['fl'] + Pz['fr']
    for s in 'LR':
        A = Pz[s]; v += A['c'] + list(np.array(A['d']) / np.linalg.norm(A['d'])) + [A['r'], A['k']] + list(np.array(A['e']) / np.linalg.norm(A['e'])) + list(np.array(A['u']) / np.linalg.norm(A['u'])) + [A.get('t3', 0.1), A.get('w', 0)]
    return np.array(v, float)


def unflat(v):
    v = list(v); o = {}
    o['pp'] = v[0:3]
    for i, k in enumerate(('py', 'tw', 'ln', 'sd', 'hy', 'nd', 'yl', 'yr', 'el', 'er')): o[k] = v[3 + i]
    o['fl'] = v[13:16]; o['fr'] = v[16:19]; i = 19
    for s in 'LR':
        o[s] = dict(c=v[i:i + 3], d=v[i + 3:i + 6], r=v[i + 6], k=v[i + 7], e=v[i + 8:i + 11], u=v[i + 11:i + 14], f={'t3': v[i + 14]}, w=v[i + 15]); i += 16
    def rnd(x):
        if isinstance(x, dict): return {k: rnd(v) for k, v in x.items()}
        if isinstance(x, (list, np.ndarray)): return np.round(np.array(x, float), 4).tolist()
        return round(float(x), 4)
    return rnd(o)


# 부위별 늦게 출발: 숫자 목록의 칸마다 몇 장 늦게 따라올지
N = len(flat(GUARD)); LAG = np.zeros(N)
LAG[4] = 1; LAG[5] = 1                        # 허리 비틀기, 앞숙임
LAG[7] = 2; LAG[8] = 2                        # 고개
LAG[19:51] = 2                                # 두 팔
if NAT:   # 팔로우스루: 손 방향(u)·손목(w)·엄지(t3)는 팔보다 더 늦게, 고개와 몸통은 단계별로
    for base in (19, 35):
        LAG[base + 11:base + 14] = 3.5; LAG[base + 14] = 3; LAG[base + 15] = 3.5
    LAG[5] = 1.5; LAG[6] = 1.5; LAG[7] = 2.5; LAG[8] = 3


def timeline(keys, n):
    # keys: [(장, 자세, 곡선)] 곡선은 그 장으로 들어오는 구간의 곡선
    K = [(f, flat(p), c) for f, p, c in keys]

    def at(t):
        t = max(0, min(t, K[-1][0]))
        for i in range(len(K) - 1):
            fa, va, _ = K[i]; fb, vb, c = K[i + 1]
            if fa <= t <= fb:
                u = (t - fa) / max(1e-6, fb - fa); v = va + (vb - va) * ease(c, u)
                if NAT and c == 'out':   # 오버슈트: 골반·몸통 돌기는 목표를 약간 넘었다 돌아온다
                    for j in (3, 4): v[j] = va[j] + (vb[j] - va[j]) * nat.backout(u)
                return v
        return K[-1][1]
    rows = []
    for f in range(n * SUB):
        v = np.array([at(f / SUB - LAG[j])[j] for j in range(N)])
        rows.append(v)
    return rows


def bounce(rows, quiet):
    # 가드 들썩임: 14장 주기, 골반 위아래 약 1.5cm. 펀치 중(quiet 구간)에는 약하게. 주먹은 따라 살짝
    for f0, v in enumerate(rows):
        f = f0 / SUB
        a = 0.3 if any(a0 <= f <= a1 for a0, a1 in quiet) else 1.0
        ph = 2 * math.pi * f / 14
        v[1] += -0.15 * a * (0.5 - 0.5 * math.cos(ph))
        v[0] += 0.04 * a * math.sin(ph / 2)
        v[20] += 0.06 * a * math.sin(ph - 0.8); v[36] += 0.06 * a * math.sin(ph - 1.0)
        if NAT:   # 보조 움직임: 숨쉬기(앞숙임 미세), 무게 중심 천천히 흔들림, 고개 미세 움직임(펀치 중에는 약하게)
            sec = f / 30; hn = nat.headnoise(sec)
            v[5] += 0.8 * nat.breath(sec); v[0] += 0.05 * a * nat.sway(sec); v[7] += 1.2 * a * hn[0]; v[8] += 0.8 * a * hn[1]
    return rows


def scene_test3():
    G = GUARD
    keys = [(0, G, 'io'), (12, G, 'io'),
            (15, JAB, 'out'), (16, JAB, 'lin'), (21, G, 'io'),
            (28, G, 'io'),
            (32, CROSS, 'out'), (33, CROSS, 'lin'), (39, G, 'io'),
            (44, G, 'io'), (47, HOOK_PRE, 'io'),
            (51, HOOK, 'out'), (53, HOOK, 'lin'), (60, G, 'io'),
            (89, G, 'io')]
    hits = [(17, 2), (34, 4), (53, 7)]   # (팔이 2장 늦으니 임팩트는 열쇠+2), 흔들림 크기(픽셀 비슷한 값)
    quiet = [(12, 24), (28, 42), (44, 62)]
    return keys, hits, quiet, 90


def scene_slow3():  # 3초, 천천히(2026-12-04 사용자: 천천히 움직여도 괜찮음): 잽 → 크로스 2번만, 뻗기 6장·돌아오기 12장
    G = GUARD
    keys = [(0, G, 'io'), (10, G, 'io'),
            (16, JAB, 'out'), (18, JAB, 'lin'), (30, G, 'io'),
            (37, G, 'io'),
            (44, CROSS, 'out'), (47, CROSS, 'lin'), (64, G, 'io'),
            (89, G, 'io')]
    hits = [(18, 2), (46, 5)]
    quiet = [(10, 32), (37, 66)]
    return keys, hits, quiet, 90


def scene_mid5():  # 5초, 중간 속도(2026-12-04 사용자: 너무 느리진 않게): 잽·크로스, 호흡, 훅, 잽·크로스. 뻗기 3~6장·복귀 9~15장
    G = GUARD
    keys = [(0, G, 'io'), (8, G, 'io'),
            (14, JAB, 'out'), (16, JAB, 'lin'), (26, G, 'io'), (30, G, 'io'),
            (35, CROSS, 'out'), (38, CROSS, 'lin'), (50, G, 'io'),
            (60, G, 'io'), (64, HOOK_PRE, 'io'),
            (70, HOOK, 'out'), (73, HOOK, 'lin'), (88, G, 'io'), (96, G, 'io'),
            (102, JAB, 'out'), (104, JAB, 'lin'), (113, G, 'io'), (117, G, 'io'),
            (122, CROSS, 'out'), (125, CROSS, 'lin'), (138, G, 'io'), (149, G, 'io')]
    hits = [(16, 2), (37, 4), (72, 7), (104, 2), (124, 5)]
    quiet = [(8, 28), (30, 52), (60, 90), (96, 115), (117, 140)]
    return keys, hits, quiet, 150


def STEP(p, dz=1.2):  # 스텝인: 두 발을 dz(모델 단위, 1.2 = 12cm) 앞으로, 골반도 절반쯤 따라간다
    o = json.loads(json.dumps(p)); o['fl'][2] += dz; o['fr'][2] += dz; o['pp'][2] += dz / 2; return o


def scene_def5():  # 5초, 방어 추가(2026-12-04 점검: 문서 6장 "콤보 2개마다 방어", 5장 스텝인·스텝백): 스텝인 잽·크로스 → 슬립 → 더킹 → 올라오며 훅 → 잽·크로스 → 스텝백
    G, SG = GUARD, STEP(GUARD)
    SLIP = STEP(P(pp=[-0.9, -1.2, 0], sd=-12, py=-20, nd=6))
    DUCK = STEP(P(pp=[-0.4, -2.5, 0.2], ln=22, nd=14, py=-26, sd=-6))
    keys = [(0, G, 'io'), (8, G, 'io'),
            (14, STEP(JAB), 'out'), (16, STEP(JAB), 'lin'), (26, SG, 'io'), (30, SG, 'io'),
            (35, STEP(CROSS), 'out'), (38, STEP(CROSS), 'lin'), (50, SG, 'io'),
            (56, SLIP, 'io'), (64, DUCK, 'io'), (70, DUCK, 'io'), (73, STEP(HOOK_PRE), 'io'),
            (77, STEP(HOOK), 'out'), (80, STEP(HOOK), 'lin'), (94, SG, 'io'), (100, SG, 'io'),
            (104, STEP(JAB), 'out'), (106, STEP(JAB), 'lin'), (114, SG, 'io'), (117, SG, 'io'),
            (122, STEP(CROSS), 'out'), (125, STEP(CROSS), 'lin'), (136, SG, 'io'), (146, G, 'io'), (149, G, 'io')]
    hits = [(16, 2), (37, 4), (79, 7), (106, 2), (124, 5)]
    quiet = [(8, 28), (30, 52), (52, 96), (100, 115), (117, 140)]
    return keys, hits, quiet, 150


def scene_long20():  # 20초(2026-12-04 사용자: 20초 가능?): ACTION_PATTERNS 11장 콘티를 늘림. 콤보 2개마다 방어, 마지막 큰 한 방(훅, 확대·흔들림 최대), 끝은 처음과 같은 가드(반복 재생)
    G, SG = GUARD, STEP(GUARD)
    SLIP = STEP(P(pp=[-0.9, -1.2, 0], sd=-12, py=-20, nd=6))
    DUCK = STEP(P(pp=[-0.4, -2.5, 0.2], ln=22, nd=14, py=-26, sd=-6))
    FEINT = P(pp=[0.05, -1.1, 0.3], py=-40, ln=18, nd=6)   # 페인트: 어깨만 움찔
    J, C, HP, H = STEP(JAB), STEP(CROSS), STEP(HOOK_PRE), STEP(HOOK)
    k = [(0, G, 'io'), (30, G, 'io'),
         (38, J, 'out'), (40, J, 'lin'), (48, SG, 'io'), (52, SG, 'io'), (58, J, 'out'), (60, J, 'lin'), (68, SG, 'io'), (72, SG, 'io'),
         (77, C, 'out'), (80, C, 'lin'), (92, SG, 'io'),
         (98, SLIP, 'io'), (106, DUCK, 'io'), (112, DUCK, 'io'), (115, HP, 'io'), (119, H, 'out'), (122, H, 'lin'), (136, SG, 'io'), (168, SG, 'io'),
         (180, G, 'io'), (190, G, 'io'),
         (196, JAB, 'out'), (198, JAB, 'lin'), (206, G, 'io'), (210, G, 'io'), (216, CROSS, 'out'), (219, CROSS, 'lin'), (231, G, 'io'), (238, G, 'io'),
         (241, HOOK_PRE, 'io'), (245, HOOK, 'out'), (248, HOOK, 'lin'), (262, G, 'io'), (280, G, 'io'),
         (284, FEINT, 'out'), (286, FEINT, 'lin'), (290, G, 'io'), (294, CROSS, 'out'), (297, CROSS, 'lin'), (308, G, 'io'), (312, G, 'io'),
         (318, J, 'out'), (320, J, 'lin'), (328, SG, 'io'), (331, SG, 'io'), (336, J, 'out'), (338, J, 'lin'), (346, SG, 'io'), (349, SG, 'io'),
         (354, C, 'out'), (357, C, 'lin'), (368, SG, 'io'), (371, SG, 'io'),
         (384, DUCK, 'io'), (390, DUCK, 'io'), (393, HP, 'io'), (397, H, 'out'), (400, H, 'lin'), (414, SG, 'io'), (430, SG, 'io'),
         (442, G, 'io'), (456, G, 'io'),
         (462, HOOK_PRE, 'io'), (468, HOOK, 'out'), (472, HOOK, 'lin'), (476, HOOK, 'lin'), (500, G, 'io'), (540, G, 'io'), (599, G, 'io')]
    hits = [(40, 2), (60, 2), (79, 4), (121, 4), (198, 2), (218, 4), (247, 4), (296, 4), (320, 2), (338, 2), (356, 4), (399, 5), (470, 10)]
    quiet = [(30, 170), (196, 280), (284, 312), (318, 372), (376, 432), (462, 500)]
    return k, hits, quiet, 600


def scene_fast8():  # 8초 쉐도우복싱, 빠르게(2026-12-04 사용자: 속도가 너무 느림, 범죄도시·사냥개들 "느낌"): 복서형 리듬 70%(스텝인 연타, 슬립·더킹 직후 반격, 페인트) + 마지막 한 방만 묵직(멈춤→폭발). ACTION_PATTERNS 3장 박자: 뻗기 2~3장, 복귀 4~6장, 연타 사이 0~2장
    G, SG = GUARD, STEP(GUARD)
    SLIP = STEP(P(pp=[-0.9, -1.2, 0], sd=-12, py=-20, nd=6))
    DUCK = STEP(P(pp=[-0.4, -2.5, 0.2], ln=22, nd=14, py=-26, sd=-6))
    FEINT = STEP(P(pp=[0.05, -1.1, 0.3], py=-40, ln=18, nd=6))
    J, C, HP, H = STEP(JAB), STEP(CROSS), STEP(HOOK_PRE), STEP(HOOK)
    k = [(0, G, 'io'), (6, G, 'io'),
         (9, J, 'out'), (11, J, 'lin'), (15, SG, 'io'), (16, SG, 'io'),
         (18, J, 'out'), (20, J, 'lin'), (24, SG, 'io'), (26, SG, 'io'),
         (28, C, 'out'), (31, C, 'lin'), (36, SG, 'io'),
         (40, SLIP, 'io'), (45, DUCK, 'io'), (47, DUCK, 'io'), (49, HP, 'io'), (52, H, 'out'), (55, H, 'lin'), (62, SG, 'io'), (63, SG, 'io'),
         (65, J, 'out'), (67, J, 'lin'), (70, C, 'out'), (72, C, 'lin'), (76, HP, 'io'), (79, H, 'out'), (81, H, 'lin'), (90, SG, 'io'),
         (94, FEINT, 'out'), (96, FEINT, 'lin'), (100, SG, 'io'), (103, C, 'out'), (105, C, 'lin'), (112, SG, 'io'),
         (120, G, 'io'), (150, G, 'io'),
         (154, HOOK_PRE, 'io'), (158, HOOK, 'out'), (162, HOOK, 'lin'), (166, HOOK, 'lin'), (180, G, 'io'), (200, G, 'io'), (239, G, 'io')]
    hits = [(11, 2), (20, 2), (30, 4), (54, 5), (67, 2), (72, 4), (81, 5), (105, 4), (160, 10)]
    quiet = [(6, 40), (40, 62), (62, 92), (92, 114), (150, 180)]
    return k, hits, quiet, 240


def scene_base6():  # 6초(2026-12-05 사용자: ACTION_PATTERNS 기준): 11장 콘티를 압축. 잽 → 크로스(원투) → 슬립·더킹 → 올라오며 훅 → 바디 → 잽·크로스 → 슬립 → 오버핸드 한 방 → 가드(첫 장과 비슷, 반복 재생)
    G, SG = GUARD, STEP(GUARD)
    SLIP = STEP(P(pp=[-0.9, -1.2, 0], sd=-12, py=-20, nd=6))
    DUCK = STEP(P(pp=[-0.4, -2.5, 0.2], ln=22, nd=14, py=-26, sd=-6))
    J, C, HP, H = STEP(JAB), STEP(CROSS), STEP(HOOK_PRE), STEP(HOOK)
    BD, OP, OV = STEP(BODY), STEP(OVER_PRE), STEP(OVER)
    k = [(0, G, 'io'), (5, G, 'io'),
         (8, J, 'out'), (10, J, 'lin'), (14, SG, 'io'), (15, SG, 'io'),
         (17, C, 'out'), (20, C, 'lin'), (27, SG, 'io'), (28, SG, 'io'),
         (31, SLIP, 'io'), (37, DUCK, 'io'), (39, DUCK, 'io'), (42, HP, 'io'), (45, H, 'out'), (48, H, 'lin'), (56, SG, 'io'), (57, SG, 'io'),
         (60, BD, 'out'), (62, BD, 'lin'), (68, SG, 'io'), (69, SG, 'io'),
         (72, J, 'out'), (74, J, 'lin'), (78, C, 'out'), (81, C, 'lin'), (88, SG, 'io'), (90, SG, 'io'),
         (93, SLIP, 'io'), (99, OP, 'io'), (102, OP, 'io'), (106, OV, 'out'), (110, OV, 'lin'), (116, OV, 'lin'),
         (135, G, 'io'), (150, G, 'io'), (179, G, 'io')]
    hits = [(10, 2), (20, 4), (47, 5), (62, 5), (74, 2), (80, 4), (108, 10)]
    quiet = [(5, 30), (31, 58), (60, 70), (72, 90), (93, 120)]
    return k, hits, quiet, 180


def scene_base6c():  # 6초(2026-12-05, 마지막 한 방을 스트레이트(크로스)로 바꾼 판): 11장 콘티를 압축. 잽 → 크로스(원투) → 슬립·더킹 → 올라오며 훅 → 바디 → 잽·크로스 → 슬립 → 오버핸드 한 방 → 가드(첫 장과 비슷, 반복 재생)
    G, SG = GUARD, STEP(GUARD)
    SLIP = STEP(P(pp=[-0.9, -1.2, 0], sd=-12, py=-20, nd=6))
    DUCK = STEP(P(pp=[-0.4, -2.5, 0.2], ln=22, nd=14, py=-26, sd=-6))
    J, C, HP, H = STEP(JAB), STEP(CROSS), STEP(HOOK_PRE), STEP(HOOK)
    BD, OP, OV = STEP(BODY), STEP(OVER_PRE), STEP(OVER)
    k = [(0, G, 'io'), (5, G, 'io'),
         (8, J, 'out'), (10, J, 'lin'), (14, SG, 'io'), (15, SG, 'io'),
         (17, C, 'out'), (20, C, 'lin'), (27, SG, 'io'), (28, SG, 'io'),
         (31, SLIP, 'io'), (37, DUCK, 'io'), (39, DUCK, 'io'), (42, HP, 'io'), (45, H, 'out'), (48, H, 'lin'), (56, SG, 'io'), (57, SG, 'io'),
         (60, BD, 'out'), (62, BD, 'lin'), (68, SG, 'io'), (69, SG, 'io'),
         (72, J, 'out'), (74, J, 'lin'), (78, C, 'out'), (81, C, 'lin'), (88, SG, 'io'), (90, SG, 'io'),
         (93, SLIP, 'io'), (99, SG, 'io'), (103, SG, 'io'), (106, C, 'out'), (110, C, 'lin'), (116, C, 'lin'),
         (135, G, 'io'), (150, G, 'io'), (179, G, 'io')]
    hits = [(10, 2), (20, 4), (47, 5), (62, 5), (74, 2), (80, 4), (108, 10)]
    quiet = [(5, 30), (31, 58), (60, 70), (72, 90), (93, 120)]
    return k, hits, quiet, 180


def scene_base10c():  # 10초(2026-12-05 사용자: 후드티 10초): base6c를 늘림. 원투 → 슬립·더킹 → 어퍼컷 → 바디 → 훅 → 위빙으로 측면 훅·크로스 → 페인트·원투 → 더블 잽 → 슬립 → 스트레이트 한 방 → 가드(반복 재생)
    G, SG = GUARD, STEP(GUARD)
    SLIP = STEP(P(pp=[-0.9, -1.2, 0], sd=-12, py=-20, nd=6))
    DUCK = STEP(P(pp=[-0.4, -2.5, 0.2], ln=22, nd=14, py=-26, sd=-6))
    FEINT = STEP(P(pp=[0.05, -1.1, 0.3], py=-40, ln=18, nd=6))
    WV1 = STEP(P(pp=[-0.9, -2.2, 0.1], ln=16, nd=10, py=-26, sd=-10))
    WV2 = STEP(P(pp=[0.0, -2.6, 0.2], ln=20, nd=12, py=-16, sd=0))
    WV3 = STEP(P(pp=[0.9, -2.0, 0.4], ln=12, nd=8, py=-30, sd=10))
    Q = DUO_SET.get('pose', {})   # 둘이 나오는 판: 훅·어퍼컷·바디를 상대에게 닿게 더 뻗는 자세로 바꿈
    J, C, HP, H = STEP(Q.get('JAB', JAB)), STEP(Q.get('CROSS', CROSS)), STEP(HOOK_PRE), STEP(Q.get('HOOK', HOOK))
    UP0, UP, BD = STEP(UPPER_PRE), STEP(Q.get('UPPER', UPPER)), STEP(Q.get('BODY', BODY))
    YAWK[:] = [(0, 20), (102, 20), (116, -70), (136, -70), (152, 20), (299, 20)]
    k = [(0, G, 'io'), (5, G, 'io'),
         (8, J, 'out'), (10, J, 'lin'), (14, SG, 'io'), (15, SG, 'io'), (17, C, 'out'), (20, C, 'lin'), (27, SG, 'io'), (30, SG, 'io'),
         (33, SLIP, 'io'), (39, DUCK, 'io'), (42, DUCK, 'io'), (45, UP0, 'io'), (49, UP, 'out'), (51, UP, 'lin'), (59, SG, 'io'), (63, SG, 'io'),
         (66, BD, 'out'), (68, BD, 'lin'), (75, SG, 'io'), (79, SG, 'io'),
         (82, HP, 'io'), (85, H, 'out'), (88, H, 'lin'), (96, SG, 'io'), (100, SG, 'io'),
         (103, WV1, 'io'), (109, WV2, 'io'), (115, WV3, 'io'), (116, HP, 'io'), (118, H, 'out'), (120, H, 'lin'), (123, C, 'out'), (125, C, 'lin'), (134, SG, 'io'), (152, SG, 'io'),
         (155, FEINT, 'out'), (157, FEINT, 'lin'), (161, SG, 'io'), (164, J, 'out'), (166, J, 'lin'), (170, C, 'out'), (173, C, 'lin'), (181, SG, 'io'), (186, SG, 'io'),
         (189, J, 'out'), (191, J, 'lin'), (194, SG, 'io'), (196, J, 'out'), (198, J, 'lin'), (203, SG, 'io'), (208, SG, 'io'),
         (211, SLIP, 'io'), (217, SG, 'io'), (221, SG, 'io'), (224, C, 'out'), (228, C, 'lin'), (234, C, 'lin'),
         (253, G, 'io'), (270, G, 'io'), (299, G, 'io')]
    hits = [(10, 2), (20, 4), (51, 5), (68, 5), (87, 5), (120, 5), (127, 4), (166, 2), (172, 4), (191, 2), (198, 2), (226, 10)]
    quiet = [(5, 30), (33, 63), (66, 79), (82, 100), (102, 140), (152, 186), (189, 208), (211, 238)]
    return k, hits, quiet, 300


def scene_duo10():  # 10초, 둘이 나오는 판(2026-12-05 사용자: 케이가 유키를 침): base10c에서 측면으로 돌기만 뺌(상대를 계속 마주 봄). 유키 동작은 아래 yuki_rows가 hits·KINDS에 맞춰 만든다
    k, hits, quiet, n = scene_base10c(); YAWK[:] = []
    return k, hits, quiet, n


def scene_duo17():  # 17초, 둘이 나오는 긴 판(2026-12-05 사용자: 더 길게 해도 됨, 길이는 알아서): duo10의 앞 7초 + 새 콤보(바디·훅, 크로스, 더킹 어퍼컷, 잽잽크로스, 뒷손 훅, 슬립 훅, 페인트 바디·크로스) + 슬립 뒤 스트레이트 한 방
    DUO_SET['pose'] = Q = dict(
        # 가슴 기준 좌표라서, 몸통이 돈 만큼 주먹을 가슴의 왼쪽(오른쪽) 앞에 둬야 상대 정면(가운데 선)에 닿는다
        HOOK=P(pp=[0.0, -1.2, 0.25], py=-50, tw=-8, ln=14, yl=-50, el=0.5, er=0, hy=4, L=dict(c=[3.9, -0.1, 2.5], k=0, w=0, e=[1, 0.25, -0.5], u=[0.3, 1, 0.2], t3=0.14)),
        UPPER=P(pp=[0.1, -1.4, 0.8], py=-2, tw=0, ln=6, nd=4, er=0.8, R=dict(c=[-0.4, 0.5, 4.0], k=0, e=[-0.5, -1, 0.2], u=[0, 0.3, 1], t3=0.14)),
        BODY=P(pp=[0.0, -2.7, 0.8], py=-34, tw=-6, ln=14, nd=10, yl=-40, el=0.4, L=dict(c=[2.95, -2.3, 3.5], k=0, e=[1, -0.2, -0.4], u=[0.3, 1, 0.1], t3=0.14)),
        RH=P(pp=[0.1, -1.25, 0.5], py=16, tw=8, ln=14, yr=-10, er=0.8, hy=-4, R=dict(c=[-1.8, -0.1, 4.2], k=0, e=[-1, 0.25, -0.5], u=[-0.3, 1, 0.2], t3=0.14)))
    if os.environ.get('DUO_TALL') == '1':   # 상대가 키 큰 남자일 때: 얼굴 높이가 달라 주먹을 위로 뻗는다(2026-12-05)
        Q['JAB'] = P(pp=[0.05, -1.0, 0.45], py=-42, tw=-6, ln=12, nd=4, L=dict(d=[-0.12, 0.8, 1], r=0.97, k=1, w=0, e=[1, -0.2, 0], u=[0, 1, 0], t3=0.2))
        Q['CROSS'] = P(pp=[0.1, -1.1, 0.85], py=8, tw=6, ln=12, yr=-12, er=1.0, nd=4, L=dict(c=[2.1, 0.5, 1.5]), R=dict(d=[0.2, 0.78, 1], r=0.98, k=1, w=0, e=[-1, -0.25, 0], u=[0, 1, 0], t3=0.14))
        Q['HOOK']['L']['c'][1] = 2.6; Q['RH']['R']['c'][1] = 2.6; Q['UPPER']['R']['c'][1] = 3.0; Q['HOOK']['nd'] = 2; Q['RH']['nd'] = 2
    k, hits, quiet, n = scene_base10c(); YAWK[:] = []
    k = [x for x in k if x[0] <= 208]; hits = [h for h in hits if h[0] <= 208]; quiet = [q for q in quiet if q[0] < 208]
    G, SG = GUARD, STEP(GUARD); T = 208
    SLIP = STEP(P(pp=[-0.9, -1.2, 0], sd=-12, py=-20, nd=6)); DUCK = STEP(P(pp=[-0.4, -2.5, 0.2], ln=22, nd=14, py=-26, sd=-6)); FEINT = STEP(P(pp=[0.05, -1.1, 0.3], py=-40, ln=18, nd=6))
    J, C, HP, H, UP0, UP, BD, RH = STEP(Q.get('JAB', JAB)), STEP(Q.get('CROSS', CROSS)), STEP(HOOK_PRE), STEP(Q['HOOK']), STEP(UPPER_PRE), STEP(Q['UPPER']), STEP(Q['BODY']), STEP(Q['RH'])
    b = [(4, SG, 'io'), (7, BD, 'out'), (9, BD, 'lin'), (15, SG, 'io'), (17, SG, 'io'), (20, HP, 'io'), (23, H, 'out'), (26, H, 'lin'), (33, SG, 'io'), (36, SG, 'io'),
         (39, C, 'out'), (42, C, 'lin'), (50, SG, 'io'), (56, SG, 'io'),
         (59, DUCK, 'io'), (63, DUCK, 'io'), (66, UP0, 'io'), (70, UP, 'out'), (72, UP, 'lin'), (80, SG, 'io'), (84, SG, 'io'),
         (87, J, 'out'), (89, J, 'lin'), (92, SG, 'io'), (94, J, 'out'), (96, J, 'lin'), (100, SG, 'io'), (102, C, 'out'), (105, C, 'lin'), (113, SG, 'io'), (118, SG, 'io'),
         (121, RH, 'out'), (124, RH, 'lin'), (132, SG, 'io'), (138, SG, 'io'),
         (141, SLIP, 'io'), (147, SG, 'io'), (150, HP, 'io'), (153, H, 'out'), (156, H, 'lin'), (164, SG, 'io'), (170, SG, 'io'),
         (173, FEINT, 'out'), (175, FEINT, 'lin'), (179, SG, 'io'), (182, BD, 'out'), (184, BD, 'lin'), (190, SG, 'io'), (192, SG, 'io'), (195, C, 'out'), (198, C, 'lin'), (206, SG, 'io'), (212, SG, 'io'),
         (215, SLIP, 'io'), (221, SG, 'io'), (225, SG, 'io'), (228, C, 'out'), (232, C, 'lin'), (238, C, 'lin')]
    k += [(T + f, p, c) for f, p, c in b] + [(470, G, 'io'), (509, G, 'io')]
    hits += [(217, 5), (233, 5), (250, 4), (280, 5), (297, 2), (304, 2), (313, 4), (332, 5), (363, 5), (392, 5), (406, 4), (438, 10)]
    quiet += [(212, 260), (265, 292), (295, 326), (329, 342), (349, 374), (381, 416), (423, 450)]
    DUO_SET['kinds'] = 'jab,cross,upper,body,hook,hook,cross,jab,cross,jab,jab,body,hook,cross,upper,jab,jab,cross,rhook,hook,body,cross,big'.split(',')
    DUO_SET['yev'] = [(29, 'j'), (104, 'h'), (262, 'h'), (345, 'j'), (419, 'j')]
    # 카메라 여러 대(2026-12-05 사용자: 두 사람 얼굴이 번갈아 보이게, 줌했다가 전체로): (시작 장, 카메라). 큰 타격 2~4장 앞에서 자른다
    DUO_SET['cuts'] = [(0, 'W'), (48, 'KY'), (100, 'W'), (186, 'MY'), (212, 'MK'), (292, 'KY'), (345, 'YK'), (430, 'KYC'), (476, 'W')]   # 15컷 → 9컷(사용자: 컷 줄이기)
    return k, hits, quiet, 510


def scene_newposes():  # 새 동작 확인용 정지 사진
    LAG[:] = 0
    ks = [GUARD, UPPER_PRE, UPPER, BODY, REAR_HOOK, OVER_PRE, OVER]
    return [(i, p, 'lin') for i, p in enumerate(ks)], [], [(0, 99)], len(ks)


def scene_var8():  # 8초, 모양이 다른 동작을 읽히는 속도로(2026-12-04 사용자: 동작이 3개로만 보임): 잽·크로스 → 슬립·더킹 → 어퍼컷 → 바디샷 → 훅 → 페인트·잽·크로스 → 슬립 → 오버핸드(마무리). 콤보 사이 6~12장 숨
    G, SG = GUARD, STEP(GUARD)
    SLIP = STEP(P(pp=[-0.9, -1.2, 0], sd=-12, py=-20, nd=6))
    DUCK = STEP(P(pp=[-0.4, -2.5, 0.2], ln=22, nd=14, py=-26, sd=-6))
    FEINT = STEP(P(pp=[0.05, -1.1, 0.3], py=-40, ln=18, nd=6))
    J, C, HP, H = STEP(JAB), STEP(CROSS), STEP(HOOK_PRE), STEP(HOOK)
    UP0, UP, BD, OP, OV = STEP(UPPER_PRE), STEP(UPPER), STEP(BODY), STEP(OVER_PRE), STEP(OVER)
    k = [(0, G, 'io'), (6, G, 'io'),
         (9, J, 'out'), (11, J, 'lin'), (16, SG, 'io'), (17, SG, 'io'), (19, C, 'out'), (22, C, 'lin'), (30, SG, 'io'), (36, SG, 'io'),
         (40, SLIP, 'io'), (47, DUCK, 'io'), (51, DUCK, 'io'), (54, UP0, 'io'), (58, UP, 'out'), (60, UP, 'lin'), (68, SG, 'io'), (76, SG, 'io'),
         (80, BD, 'out'), (82, BD, 'lin'), (90, SG, 'io'), (96, SG, 'io'),
         (99, HP, 'io'), (102, H, 'out'), (104, H, 'lin'), (114, SG, 'io'), (120, SG, 'io'),
         (123, FEINT, 'out'), (125, FEINT, 'lin'), (129, SG, 'io'), (132, J, 'out'), (134, J, 'lin'), (138, C, 'out'), (141, C, 'lin'), (150, SG, 'io'), (156, SG, 'io'),
         (160, SLIP, 'io'), (166, OP, 'io'), (170, OP, 'io'), (174, OV, 'out'), (178, OV, 'lin'), (184, OV, 'lin'), (200, G, 'io'), (239, G, 'io')]
    hits = [(11, 2), (21, 3), (60, 5), (82, 5), (104, 5), (134, 2), (140, 4), (176, 10)]
    quiet = [(6, 36), (40, 76), (80, 96), (99, 120), (123, 156), (160, 190)]
    return k, hits, quiet, 240


def scene_side8():  # 8초: 위빙(U자)으로 몸을 옆으로 돌려 측면에서 훅·크로스, 다시 돌아와 오버핸드 마무리(2026-12-04 사용자: 위빙으로 측면으로 돌아가서 치기)
    G, SG = GUARD, STEP(GUARD)
    SLIP = STEP(P(pp=[-0.9, -1.2, 0], sd=-12, py=-20, nd=6))
    DUCK = STEP(P(pp=[-0.4, -2.5, 0.2], ln=22, nd=14, py=-26, sd=-6))
    WV1 = STEP(P(pp=[-0.9, -2.2, 0.1], ln=16, nd=10, py=-26, sd=-10))   # 위빙: 한쪽으로 내려갔다가
    WV2 = STEP(P(pp=[0.0, -2.6, 0.2], ln=20, nd=12, py=-16, sd=0))      # U자 바닥
    WV3 = STEP(P(pp=[0.9, -2.0, 0.4], ln=12, nd=8, py=-30, sd=10))      # 반대쪽으로 올라옴
    J, C, HP, H = STEP(JAB), STEP(CROSS), STEP(HOOK_PRE), STEP(HOOK)
    UP0, UP, BD, OP, OV = STEP(UPPER_PRE), STEP(UPPER), STEP(BODY), STEP(OVER_PRE), STEP(OVER)
    YAWK[:] = [(0, 20), (98, 20), (112, -70), (131, -70), (147, 20), (239, 20)]
    k = [(0, G, 'io'), (6, G, 'io'),
         (9, J, 'out'), (11, J, 'lin'), (16, SG, 'io'), (17, SG, 'io'), (19, C, 'out'), (22, C, 'lin'), (30, SG, 'io'), (36, SG, 'io'),
         (40, SLIP, 'io'), (47, DUCK, 'io'), (51, DUCK, 'io'), (54, UP0, 'io'), (58, UP, 'out'), (60, UP, 'lin'), (68, SG, 'io'), (76, SG, 'io'),
         (80, BD, 'out'), (82, BD, 'lin'), (90, SG, 'io'), (95, SG, 'io'),
         (99, WV1, 'io'), (105, WV2, 'io'), (111, WV3, 'io'), (112, HP, 'io'), (114, H, 'out'), (116, H, 'lin'),
         (119, C, 'out'), (121, C, 'lin'), (130, SG, 'io'), (134, SG, 'io'),
         (147, SG, 'io'), (150, SLIP, 'io'), (156, OP, 'io'), (160, OP, 'io'), (164, OV, 'out'), (168, OV, 'lin'), (174, OV, 'lin'), (190, G, 'io'), (239, G, 'io')]
    hits = [(11, 2), (21, 3), (60, 5), (82, 5), (116, 5), (123, 4), (166, 10)]
    quiet = [(6, 36), (40, 76), (80, 96), (98, 135), (147, 180)]
    return k, hits, quiet, 240


def scene_keys():  # 열쇠 자세만 한 장씩 (확인용, 늦게 출발·들썩임 없음)
    LAG[:] = 0
    ks = [GUARD, JAB, CROSS, HOOK_PRE, HOOK]
    return [(i, p, 'lin') for i, p in enumerate(ks)], [], [(0, 99)], len(ks)


keys, hits, quiet, n = globals()['scene_' + SCENE]()
rows = bounce(timeline(keys, n), quiet)
DUO = os.environ.get('DUO') == '1'   # 둘째 인물(유키)이 맞는 동작을 같이 만든다(gallery/duo.js, run.py의 DUO와 함께 씀)
DUO_KINDS = DUO_SET.get('kinds') or os.environ.get('KINDS', 'jab,cross,upper,body,hook,hook,cross,jab,cross,jab,jab,big').split(',')
DUO_YAW = float(os.environ.get('DUO_YAW', '62'))   # 케이가 화면 오른쪽을 보는 각도


def yuki_rows(hits, kinds, n):
    # 유키(키 158cm, 케이 뼈대의 약 0.93배): 가드로 서 있다가 맞는 순간 종류별로 반응하고 돌아온다. 케이가 슬립·위빙할 때는 유키가 먼저 잽·훅을 낸다(피하는 동작에 이유가 생김)
    S = float(os.environ.get('DUO_S', '0.93')); FY = float(os.environ.get('DUO_FOOTY', '-7.07'))   # 둘째 인물 크기(케이 뼈대 대비)와 발목 높이. 유키 0.93·-7.07
    def Y(**kw):
        o = P(**kw); o['pp'] = [o['pp'][0] * S, o['pp'][1] * S + float(os.environ.get('DUO_CROUCH', '0')), o['pp'][2] * S]; base = dict(pp=[0, -0.95 * S + float(os.environ.get('DUO_CROUCH', '0')), 0], py=-28, ln=12, nd=8)
        for k2, v in base.items():
            if k2 not in kw: o[k2] = v
        o['fl'] = [FL[0] * S, FY, FL[2] * S + kw.get('dz', 0)]; o['fr'] = [FR[0] * S, FY, FR[2] * S + kw.get('dz', 0)]; o.pop('dz', None)
        for a in 'LR': o[a]['c'] = [c * S for c in o[a]['c']]
        if 'L' not in kw: o['L']['c'] = [1.75, -1.0, 1.7]; o['R']['c'] = [-0.75, -0.9, 1.6]   # 가드를 턱 아래로(케이 주먹이 얼굴에 닿는 것이 보이게)
        return o
    OFF = {int(k2): v for k2, v in json.load(open(os.environ['DUO_OFF'])).items()} if os.environ.get('DUO_OFF') else {}   # 맞는 순간 유키 자리 보정(장 번호 → 유키 기준 [왼쪽, 위, 앞], 모델 단위): duo_fit.py가 잰 값
    def at(pz, off):
        o = json.loads(json.dumps(pz)); o['pp'] = [o['pp'][0] + off[0], o['pp'][1] + off[1], o['pp'][2] + off[2]]
        for ft in ('fl', 'fr'): o[ft][0] += off[0]; o[ft][2] += off[2]
        return o
    DROP = dict(L=dict(c=[1.9, -1.6, 1.6]), R=dict(c=[-0.9, -1.4, 1.6]))
    YG = Y()
    R = {'jab': Y(pp=[0, -0.95, -0.35], ln=6, nd=-16, hy=-6),
         'cross': Y(pp=[0.1, -1.0, -0.7], ln=0, nd=-24, hy=-24, tw=-10, sd=4),
         'upper': Y(pp=[0, -0.7, -0.5], ln=-6, nd=-36, hy=6),
         'body': Y(pp=[0, -1.9, -0.6], ln=34, nd=20, sd=6, **DROP),
         'hook': Y(pp=[0.25, -1.1, -0.3], ln=8, nd=-6, hy=34, tw=14, sd=-10),
         'rhook': Y(pp=[-0.25, -1.1, -0.3], ln=8, nd=-6, hy=-34, tw=-14, sd=10),
         'big': Y(pp=[0.2, -1.2, -1.6], ln=-12, nd=-38, hy=-32, tw=-18, sd=6, **DROP)}
    STAG = Y(pp=[0.1, -1.9, -2.3], ln=26, nd=24, sd=-6, dz=-2.2, **DROP)
    if os.environ.get('STAG_SOFT') == '1': STAG = Y(pp=[0.1, -1.35, -2.3], ln=9, nd=8, sd=-6, dz=-2.2, **DROP)   # 마지막 한 방 뒤 덜 숙임(2026-12-05 사용자 선택: 10번 컷 끝)
    YJ = Y(pp=[0.05, -1.0, 0.45], py=-38, ln=14, L=dict(d=[-0.1, 0.1, 1], r=0.9, k=1, w=0, e=[1, -0.2, 0], u=[0, 1, 0]))
    YH = Y(pp=[-0.1, -1.1, 0.1], py=-58, tw=-10, ln=12, L=dict(c=[0.4, 0.7, 2.6], e=[1, 0.1, -0.3], u=[0, 1, 0.2]))
    ev = sorted([(hf, kd) for (hf, amp), kd in zip(hits, kinds)] + [(f, 'y' + t) for f, t in DUO_SET.get('yev', ((29, 'j'), (104, 'h'), (207, 'j')))])
    hl = [t for t, kd in ev if kd[0] != 'y']; o0 = OFF.get(hl[0], [0, 0, 0]); cur = [o0]
    K = [(0, at(YG, o0), 'io')]
    def put(t, pose, c):
        while K and K[-1][0] >= t: K.pop()
        K.append((t, pose, c))
    for t, kd in ev:
        nx = [h for h in hl if h >= t]; off = OFF.get(nx[0], [0, 0, 0]) if nx else cur[0]
        if off != cur[0] and t - 8 > K[-1][0]: put(t - 8, K[-1][1], 'io')   # 자리 옮기기는 8장에 빠르게(스텝)
        cur[0] = off
        if kd[0] == 'y': Pz = YJ if kd == 'yj' else YH; put(t, at(YG, off), 'io'); put(t + 3, at(Pz, off), 'out'); put(t + 5, at(Pz, off), 'lin'); put(t + 11, at(YG, off), 'io')
        elif kd == 'big': put(t, at(YG, off), 'io'); put(t + 2, at(R[kd], off), 'out'); put(t + 5, at(R[kd], off), 'lin'); put(t + 22, at(STAG, off), 'io'); put(n - 1, at(STAG, off), 'io')
        else: put(t, at(YG, off), 'io'); put(t + 2, at(R[kd], off), 'out'); put(t + 4, at(R[kd], off), 'lin'); put(t + 12, at(YG, off), 'io')
    if K[-1][0] < n - 1: K.append((n - 1, K[-1][1], 'io'))
    sv = LAG.copy(); LAG[:] = 0; LAG[7] = 0.5; LAG[19:51] = 1.5
    r2 = timeline(K, n); LAG[:] = sv
    for f0, v in enumerate(r2):
        f = f0 / SUB; v[1] += -0.1 * (0.5 - 0.5 * math.cos(2 * math.pi * (f + 5) / 17))
    faces = []
    for f0 in range(len(r2)):   # 맞은 직후 얼굴: 눈 감김·입 벌어짐·눈썹 안쪽 올라감, 0.3초쯤에 풀림
        f = f0 / SUB; h = max([math.exp(-(f - hf) / 7) * min(1, 0.45 + amp / 8) for hf, amp in hits if f >= hf] + [0])
        h = max(h, 0.75 if f > hits[-1][0] + 2 else 0)
        faces.append({k2: round(v * h, 3) for k2, v in (('eye-left-closure', 0.95), ('eye-right-closure', 0.95), ('mouth-open', 0.45), ('eyebrows-left-inner-up', 0.8), ('eyebrows-right-inner-up', 0.8), ('mouth-depression', 0.5))} if h > 0.02 else {})
    return r2, faces


def hide_rows(hits, n):
    # 유키가 케이 뒤에 숨는다(2026-12-05 사용자, 처음엔 남자 뒤였다가 바뀜): 몸을 웅크리고 두 손을 가슴 앞에 모은 채 옆으로 살짝 내다보다가, 맞는 소리마다 움찔한다. 마지막에는 뒤로 물러난다
    S, FY = 0.93, -7.07
    def Y(dx=0.0, dz=0.0, **kw):
        o = P(**kw); o['fl'] = [0.75 * S + dx, FY, 0.35 + dz]; o['fr'] = [-0.75 * S + dx, FY, -0.25 + dz]; o['yl'] = -8; o['yr'] = 12; o['el'] = 0; o['er'] = 0
        o['pp'] = [o['pp'][0] + dx, o['pp'][1], o['pp'][2] + dz]; return o
    HA = dict(L=dict(c=[1.0, -0.9, 1.5], k=0, e=[0.6, -1, -0.2], u=[0, 0.3, 1], w=0), R=dict(c=[-1.0, -0.8, 1.5], k=0, e=[-0.6, -1, -0.2], u=[0, 0.3, 1], w=0))
    HU = dict(L=dict(c=[0.9, 0.2, 1.4], k=0, e=[0.6, -1, -0.2], u=[0, 0.3, 1], w=0), R=dict(c=[-0.9, 0.3, 1.4], k=0, e=[-0.6, -1, -0.2], u=[0, 0.3, 1], w=0))
    PK1 = Y(pp=[0.7, -1.3, 0], py=6, tw=0, ln=18, sd=-8, hy=-6, nd=4, **HA)      # 왼쪽으로 내다보기
    PK2 = Y(pp=[0.3, -1.5, -0.1], py=0, tw=0, ln=20, sd=-3, hy=0, nd=8, **HA)    # 덜 내다보기
    FL_ = Y(pp=[0.1, -2.0, -0.3], py=-4, tw=0, ln=30, sd=2, hy=14, nd=20, **HU)  # 움찔: 더 웅크리고 손이 얼굴 쪽으로
    END = Y(pp=[0.8, -1.0, 0.1], py=6, ln=12, sd=-8, hy=-6, nd=2, **HA)   # 끝: 케이 뒤에서 몸을 펴고 내다봄(2026-12-05 사용자: 유키는 케이 뒤에 숨는다)
    K = [(0, PK1, 'io')]; alt = [PK1, PK2]
    for i, (hf, amp) in enumerate(hits):
        last = i == len(hits) - 1
        while K and K[-1][0] >= hf + 1: K.pop()
        K += [(hf + 1, K[-1][1], 'io'), (hf + 4, FL_, 'out'), (hf + 7, FL_, 'lin')]
        if last: K += [(hf + 30, END, 'io'), (n - 1, END, 'io')]
        else: K.append((hf + 16, alt[(i + 1) % 2], 'io'))
    sv = LAG.copy(); LAG[:] = 0; LAG[7] = 1; LAG[8] = 1; r3 = timeline(K, n); LAG[:] = sv
    faces = []
    for f0 in range(len(r3)):
        f = f0 / SUB; h = max([math.exp(-(f - hf - 2) / 8) for hf, amp in hits if f >= hf + 2] + [0])
        faces.append({'eyebrows-left-inner-up': 0.8, 'eyebrows-right-inner-up': 0.8, 'mouth-open': round(0.18 + 0.2 * h, 3), 'eye-left-closure': round(0.9 * h, 3), 'eye-right-closure': round(0.9 * h, 3), 'eye-left-opened-up': round(0.5 * (1 - h), 3), 'eye-right-opened-up': round(0.5 * (1 - h), 3)})
    return r3, faces


DUO_CAMS = dict(   # bx·bz: 케이 자리 기준 보는 곳(m), ca: 카메라 방위(도, +면 케이 얼굴 쪽·-면 유키 얼굴 쪽), d: 거리
    W=dict(ca=0, bx=0.46, bz=0.05, ty=0.98, cy=1.0, d=7.6),        # 전체(옆)
    KY=dict(ca=-50, bx=0.62, bz=0.08, ty=1.08, cy=1.3, d=4.5),     # 케이 어깨 너머 유키 얼굴
    KYC=dict(ca=-44, bx=1.0, bz=0.08, ty=1.1, cy=1.3, d=3.7),   # 유키 얼굴 더 가까이(마지막 한 방)
    YK=dict(ca=34, bx=0.34, bz=0.05, ty=1.12, cy=1.42, d=4.7),      # 유키 어깨 너머 케이 얼굴
    MK=dict(ca=-28, bx=0.46, bz=0.05, ty=1.1, cy=1.2, d=6.0),      # 중간 거리, 유키 얼굴 쪽
    MY=dict(ca=28, bx=0.46, bz=0.05, ty=1.1, cy=1.2, d=6.0))       # 중간 거리, 케이 얼굴 쪽


# 카메라 23대(2026-12-05 사용자: 카메라 수십 대로 다양한 각도, 줌도 많이). 세 사람 판(케이·남자·케이 뒤 유키)용. bx·bz: 보는 곳, ty: 보는 높이, cy: 카메라 높이, ca: 방위, d: 거리
_K, _M, _Y, _C, _A = dict(bx=0.05, bz=0.05, ty=1.36), dict(bx=0.9, bz=0.08, ty=1.5), dict(bx=-0.52, bz=0.4, ty=1.18), dict(bx=0.46, bz=0.05, ty=1.15), dict(bx=0.32, bz=0.05, ty=1.06)
MULTI_CAMS = dict(
    W=dict(_A, ca=0, cy=1.08, d=9.4), W_L=dict(_A, ca=-22, cy=1.35, d=9.6), W_R=dict(_A, ca=22, cy=1.35, d=9.6), HIGH=dict(_C, ca=-10, cy=3.3, d=7.2), HIGH_R=dict(_A, ca=30, cy=2.7, d=8.2),
    LOW=dict(_C, ca=8, cy=0.25, d=6.6), FEET=dict(_C, ty=0.3, ca=6, cy=0.4, d=4.6), M2=dict(_C, ca=-28, cy=1.28, d=6.6), M3=dict(_C, ca=28, cy=1.28, d=6.6),
    KY=dict(_M, ca=-50, cy=1.72, d=4.9), KYC=dict(_M, ca=-42, cy=1.66, d=3.5), M_PRO=dict(_M, ca=0, cy=1.55, d=3.2), M_LOW=dict(_M, ca=-30, cy=0.85, d=3.7), BODY=dict(bx=0.7, bz=0.08, ty=1.02, ca=-20, cy=1.05, d=4.3), FIN=dict(bx=1.0, bz=0.08, ty=1.45, ca=-38, cy=1.6, d=4.4),
    YK=dict(_K, ca=50, cy=1.44, d=4.5), K_CU=dict(_K, ca=34, cy=1.42, d=3.7), K_PRO=dict(_K, ca=0, cy=1.36, d=3.0), K_LOW=dict(_K, ca=28, cy=0.6, d=4.3),
    Y_CU=dict(_Y, ca=38, cy=1.24, d=2.5), Y_K=dict(_K, ca=-68, cy=1.4, d=4.2), FIST=dict(bx=0.72, bz=0.08, ty=1.46, ca=-8, cy=1.5, d=2.7),
    BACK_K=dict(_M, ca=-80, cy=2.1, d=5.8), BACK_M=dict(_K, ca=80, cy=1.72, d=5.3))
MULTI_CUTS = [(0, 'W', 'push'), (16, 'KYC', 'crash'), (30, 'Y_CU', 'push'), (46, 'M_LOW', 'push'), (62, 'BODY', 'crash'), (80, 'YK', 'push'), (98, 'HIGH', 'push'), (116, 'FIST', 'crash'), (138, 'W_L', 'pull'),
              (160, 'K_CU', 'push'), (182, 'M_PRO', 'crash'), (208, 'LOW', 'push'), (242, 'KY', 'crash'), (260, 'Y_K', 'push'), (274, 'M_LOW', 'crash'), (290, 'FIST', 'push'), (322, 'BACK_K', 'push'),
              (342, 'K_LOW', 'push'), (356, 'M3', 'crash'), (376, 'M2', 'push'), (386, 'BODY', 'crash'), (400, 'BACK_M', 'push'), (414, 'K_CU', 'push'), (430, 'FIN', 'crash'), (462, 'Y_CU', 'push'), (482, 'W_R', 'pull')]


# 12컷 판(2026-12-05 사용자 선택: 컷 수 줄이기 + 카메라 15대 이상 유지). 넷째 값이 있으면 컷 안에서 그 카메라 자리로 미끄러지듯 옮겨 간다. MULTI_SET=12로 켠다
MULTI_CUTS12 = [(0, 'W', 'push', 'W_L'), (30, 'K_PRO', 'push', 'YK'), (62, 'BODY', 'crash', 'LOW'), (116, 'FIST', 'crash', 'M3'), (182, 'M_PRO', 'crash', 'HIGH'), (242, 'KYC', 'crash', 'BACK_M'),
                (290, 'FIST', 'push', 'K_LOW'), (342, 'BACK_M', 'push', 'K_CU'), (386, 'M_LOW', 'crash', 'M3'), (430, 'FIN', 'crash'), (462, 'HIGH_R', 'push'), (482, 'W_R', 'pull')]
# 2차(2026-12-05 사용자): 유키 클로즈업 삭제, 유키는 전체 화면(W·W_L·W_R·HIGH·HIGH_R)에서만 보이게. 나머지 카메라는 유키가 안 잡히는 각도로 고름
if os.environ.get('MULTI_SET') == '12': MULTI_CUTS = MULTI_CUTS12
if os.environ.get('MULTI_CUTS_JSON'): MULTI_CUTS = [tuple(c) for c in json.loads(os.environ['MULTI_CUTS_JSON'])]   # 시험용: 컷 목록을 직접 넘김


def multi_cam(f):   # 줌: push = 컷 안에서 14% 밀기, crash = 1.7배 먼 데서 8장 만에 확 당기고 이어서 밀기, pull = 가까이서 뒤로 빠지기
    i = max(j for j, c in enumerate(MULTI_CUTS) if c[0] <= f); t0, nm, zm = MULTI_CUTS[i][:3]; t1 = MULTI_CUTS[i + 1][0] if i + 1 < len(MULTI_CUTS) else n
    c = dict(MULTI_CAMS[nm]); u = (f - t0) / max(1, t1 - t0); k = 1 - 0.14 * u
    if len(MULTI_CUTS[i]) > 3:   # 컷 안 카메라 이동: 처음 자리 → 끝 자리(부드럽게 출발·도착)
        c2 = MULTI_CAMS[MULTI_CUTS[i][3]]; w = nat.minjerk(u)
        for key in ('bx', 'bz', 'ty', 'cy', 'ca', 'd'): c[key] = c[key] + (c2[key] - c[key]) * w
    if zm == 'crash': k *= 1 + 0.7 * (1 - nat.minjerk(min(1, (f - t0) / 8)))
    if zm == 'pull': k = 0.82 + 0.22 * nat.minjerk(u)
    c['d'] *= k; return c


def duo_cam(f):   # 그 장의 카메라: 컷 안에서 천천히 6% 밀고 들어간다
    cuts = DUO_SET['cuts']; i = max(j for j, (t, _) in enumerate(cuts) if t <= f); t0 = cuts[i][0]; t1 = cuts[i + 1][0] if i + 1 < len(cuts) else n
    nm = cuts[i][1]; c = dict(DUO_CAMS[nm])
    if os.environ.get('DUO_TALL') == '1':   # 키 큰 상대: 전체 컷은 조금 멀리, 상대 얼굴 컷은 위로
        if nm == 'W': c.update(ty=1.06, cy=1.08, d=8.3)
        if nm == 'W' and os.environ.get('DUO_HIDE') == '1': c.update(bx=0.32, d=9.4)   # 케이 뒤에 숨은 사람까지 담기
        elif nm in ('KY', 'KYC'): c.update(ty=c['ty'] + 0.24, cy=c['cy'] + 0.3, d=c['d'] + 0.4)
        elif nm in ('MK', 'MY'): c.update(ty=1.18, cy=1.28, d=6.6)
    c['d'] = c['d'] * (1 - 0.06 * (f - t0) / max(1, t1 - t0)); return c


HIDE = DUO and os.environ.get('DUO_HIDE') == '1'   # 셋째 인물(유키)이 둘째 인물 뒤에 숨음(run.py DUO의 둘째 항목, 키 C)
if HIDE: rows3, faces3 = hide_rows(hits, n)
if DUO: rows2, faces2 = yuki_rows(hits, DUO_KINDS, n); YAW = DUO_YAW; CAM = dict(ty=0.98, cy=1.0, d=float(os.environ.get('DUO_D', '6.4')), bx=float(os.environ.get('DUO_BX', '0.36')))
CAMX = os.environ.get('CAMX') == '1'      # 카메라 움직임(2026-12-05): 큰 펀치 앞 천천히 밀고 들어가고 임팩트 뒤 풀리며, 손으로 든 듯한 미세 흔들림
RECOIL = os.environ.get('RECOIL') == '1'  # 반동(2026-12-05): 임팩트 뒤 몸통·고개가 한 번 출렁이다 가라앉음(감쇠 진동)


def punch_push(f):  # 큰 펀치(amp>=4) 앞 6장에 밀고, 뒤 18장에 풀기. 값 0~1
    best = 0.0
    for hf, amp in hits:
        if amp < 4: continue
        d = f - hf
        if -6 <= d < 0: x = nat.minjerk((d + 6) / 6)
        elif 0 <= d < 18: x = 1 - nat.minjerk(d / 18)
        else: continue
        best = max(best, x * min(1.0, amp / 5))
    return best


def recoil(f):  # (앞숙임 도, 고개 끄덕 도, 옆 기울기 도): 마지막 임팩트 이후 감쇠 진동
    lean = nod = sd = 0.0
    for hf, amp in hits:
        d = f - hf
        if 0 <= d < 24:
            e = math.exp(-d / 6.0) * min(1.5, amp / 4); w = 2 * math.pi * d / 10
            lean += -2.2 * e * math.sin(w); nod += 2.0 * e * math.sin(w - 0.9); sd += 0.8 * e * math.sin(w + 0.5) * (1 if hf % 2 else -1)
    return lean, nod, sd
shots = []
for f, v in enumerate(rows):
    if RECOIL:
        rl = recoil(f / SUB); v = v.copy(); v[5] += rl[0]; v[8] += rl[1]; v[6] += rl[2]
    F = unflat(v); cam = dict(CAM); f = f / SUB
    if DUO and DUO_SET.get('cuts') and os.environ.get('DUO_ONECAM') != '1': cam = duo_cam(f)
    if DUO and os.environ.get('DUO_MULTI') == '1': cam = multi_cam(f)
    if CAMX:
        cam['z'] = 1 + 0.05 * punch_push(f); sec = f / 30
        cam['sx'] = 0.006 * (math.sin(2 * math.pi * sec / 3.7) + 0.5 * math.sin(2 * math.pi * sec / 1.9 + 1)); cam['sy'] = 0.004 * math.sin(2 * math.pi * sec / 4.3 + 2)
    for hf, amp in hits:   # 임팩트: 1장 흔들고 2장에 돌아오기, 큰 한 방은 살짝 확대
        d = f - hf
        if 0 <= d < 3:
            k = [1, 0.5, 0.2][int(d)]; cam['sx'] = cam.get('sx', 0) + 0.004 * amp * k * (1 if hf % 2 else -1); cam['sy'] = cam.get('sy', 0) - 0.003 * amp * k
        if amp >= 6 and 0 <= d < 8: cam['z'] = cam.get('z', 1) + 0.04 * (1 - d / 8)
    F['cam'] = cam
    post = 'fight(' + json.dumps(F) + ',o)'
    if os.environ.get('SPRING') == '1': post += ';window.DUO_DT=%g;springStep(%g)' % (1 / 30 / SUB, 1 / 30 / SUB)   # 머리끝·옷 밑단 스프링(spring.js, springmorph.py로 모양을 넣은 모델)
    if DUO and os.environ.get('DUO_HANDS'): post += ';window.DUO_HAND=' + json.dumps({'B': os.environ['DUO_HANDS'], 'C': 'soft'})   # 둘째 인물 손 모양(hands.js HANDS2 이름, 예: fist)
    if DUO: post += ';duo(' + json.dumps(unflat(rows2[len(shots)])) + ',' + json.dumps(faces2[len(shots)]) + ')'
    if HIDE: post += ';duo(' + json.dumps(unflat(rows3[len(shots)])) + ',' + json.dumps(faces3[len(shots)]) + ',"C")'
    shots.append({'P': {'face': nat.face_blink(f / 30) if NAT else {}}, 'mood': MOOD, 'o': {'yaw': round(yaw_at(f), 2), 'hl': 'fist', 'hr': 'fist', 'fov': 24, 'pre': f'enableDQS({DQS_MIX})', 'post': post}})
json.dump(shots, open(os.path.join(OUT, 'reel.json'), 'w'))
open(os.path.join(OUT, 'hits.txt'), 'w').write('\n'.join(f'{hf}\t{hf / 30:.2f}s\t{amp}' for hf, amp in hits) + '\n')
print(len(shots), 'frames @%dfps' % (30 * SUB), SCENE)
