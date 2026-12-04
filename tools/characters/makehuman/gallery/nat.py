# 움직임을 자연스럽게 하는 공통 부품 (2026-12-04, 사용자: 움직임 자연스럽게 개선 방법 10가지 중 3·4·5번)
# 3 곡선: minjerk(사람이 손을 뻗을 때의 속도 모양, 처음·끝 가속도 0), backout(끝에서 살짝 넘쳤다 돌아옴 = 오버슈트)
# 4 팔로우스루: 각 장면 스크립트가 관절마다 다른 시간만큼 늦게 따라오게 한다(손목 > 팔꿈치 > 어깨, 머리·손이 몸보다 늦게)
# 5 보조 움직임: breath(숨쉬기), sway(무게 중심 천천히 흔들림), headnoise(고개 미세 움직임), blink(눈 깜빡임)
import math, random


def minjerk(t):
    t = max(0.0, min(1.0, t)); return 10 * t ** 3 - 15 * t ** 4 + 6 * t ** 5


def backout(t, s=0.9):  # s가 클수록 더 넘쳤다 돌아온다(0.9면 약 3%)
    t = max(0.0, min(1.0, t)); u = t - 1; return 1 + (s + 1) * u ** 3 + s * u ** 2


def breath(sec, amp=1.0):  # 약 3.6초 주기, 값은 -1~1
    return amp * math.sin(2 * math.pi * sec / 3.6)


def sway(sec, amp=1.0):
    return amp * (0.6 * math.sin(2 * math.pi * sec / 5.3 + 1.0) + 0.4 * math.sin(2 * math.pi * sec / 8.1))


def headnoise(sec):  # (좌우 돌기, 숙임) 각도 -1~1
    return (0.6 * math.sin(2 * math.pi * sec / 4.1) + 0.4 * math.sin(2 * math.pi * sec / 2.3 + 2), 0.6 * math.sin(2 * math.pi * sec / 3.1 + 1) + 0.4 * math.sin(2 * math.pi * sec / 6.7))


def _blinks(total=60.0, seed=11):
    r = random.Random(seed); t = 1.2; out = []
    while t < total:
        out.append(t); t += r.uniform(2.4, 4.4)
    return out


BL = _blinks()


def blink(sec):  # 0(뜸)~1(감음). 감는 데 0.07초, 뜨는 데 0.12초
    for b in BL:
        d = sec - b
        if 0 <= d < 0.19: return math.sin(math.pi * d / 0.19) ** 0.7
    return 0.0


def face_blink(sec):
    v = round(blink(sec), 3); return {'eye-left-closure': v, 'eye-right-closure': v} if v > 0 else {}
