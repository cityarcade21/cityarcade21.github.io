# 유키 K팝 춤 6초, 동작 작게(81차, 2026-12-06). python3 dance81.py 출력.json [FPS=15]
# 찍기: VW=720 VH=1280 EXTRA=../yuki/look.js,../yuki/skirtbones.js MHDIR=yuki/draft MODEL=p34a.json python3 gallery/run.py 출력.json 접두어
import json, sys, math
FPS = int(sys.argv[2]) if len(sys.argv) > 2 else 15; N = 6 * FPS
S = lambda f, p=0: math.sin(2 * math.pi * f + p)
sh = []
for i in range(N):
    t = i / FPS; b = S(t)                       # 1초에 한 번 좌우
    bounce = (1 - math.cos(4 * math.pi * t)) / 2   # 박자(0.5초)마다 무릎 굽힘
    up = 0 if t < 3 else min(1, (t - 3) / 0.5)     # 3초부터 팔을 조금 높게
    arm = lambda ph: {"raise": -32 + 22 * up * max(0, S(t, ph)) + 4 * bounce, "fwd": 2 + 9 * S(t, ph), "elbow": 10 + 18 * bounce + 25 * up * max(0, S(t, ph)), "twist": 25}
    P = {"hipRoll": 8 * b, "dx": 0.06 * b, "knee": 4 + 9 * bounce,
         "spine": [3 * bounce, 9 * b, -4 * b], "head": [-2 + 3 * S(2 * t), -7 * b, 4 * b],
         "arms": {"l": arm(0), "r": arm(math.pi)},
         "face": {"mouth-corner-puller": 0.5, "mouth-elevation": 0.1, "eye-left-slit": 0.3, "eye-right-slit": 0.3}}
    sh.append({"P": P, "mood": "night", "o": {"d": 4.2, "ty": 0.82, "hl": "open", "hr": "open"}})
json.dump(sh, open(sys.argv[1], 'w')); print(len(sh), 'frames @', FPS)
